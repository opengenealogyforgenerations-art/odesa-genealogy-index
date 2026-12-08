import csv
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
SETTLEMENTS_CSV = ROOT / "data" / "gazetteer" / "settlements.csv"
DISTRICTS_CSV = ROOT / "data" / "gazetteer" / "districts.csv"
MENTIONS_DIR = ROOT / "data" / "mentions"
CATALOG_CSV = ROOT / "data" / "catalog-references.csv"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- AUTO_INDEX_START -->"
END_MARKER = "<!-- AUTO_INDEX_END -->"

RECORD_TYPES = {
    "birth": "народження",
    "marriage": "шлюби",
    "death": "смерті",
    "metric": "метричні записи",
    "confession_list": "сповідні розписи",
}

UKR_ALPHABET = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"
ADMIN_TYPES = {"volost", "uyezd", "повіт"}
LOCALITY_TYPES = {"locality", "village", "township", "town", "city", "colony", "suburb", "hamlet", "posad",
                  "село", "місто", "хутір"}
DISTRICT_TITLES = {
    "Akkerman": "Аккерманський повіт",
    "Ananyiv": "Ананьївський повіт",
    "Balta": "Балтський повіт",
    "Bender": "Бендерський повіт",
    "Bobrynets": "Бобринецький повіт",
    "Izmail": "Ізмаїльський повіт",
    "Kherson": "Херсонський повіт",
    "Kobeliaky": "Кобеляцький повіт",
    "Novomyrhorod": "Новомиргородський повіт",
    "Odesa": "Одеський повіт",
    "Odesa City Governorate": "Одеське градоначальство",
    "Oleksandriia": "Олександрійський повіт",
    "Olhopol": "Ольгопільський повіт",
    "Olviopol": "Ольвіопольський повіт",
    "Pervomaisk": "Первомайський повіт",
    "Tiraspol": "Тираспольський повіт",
    "Voznesensk": "Вознесенський повіт",
    "Yelisavetgrad": "Єлисаветградський повіт",
}
UNKNOWN_DISTRICT = "Повіт не уточнено / Військові поселення"
UNCERTAIN_READING = re.compile(r"\?|\[illegible\]|чтение предварительное", re.IGNORECASE)
PLACE_PREFIX = re.compile(
    r"^(?:\d+-й\s+волости\s+|(?:г|с|м|сел|кол|сл|х|вол)\.\s*|с-ще\s+|"
    r"(?:город|село|села|селение|посад|местечко)\s+)+",
    re.IGNORECASE,
)
DISTRICT_CONTEXT = re.compile(r"(\d+-(?:го|й) (?:округа?|волости))\b", re.IGNORECASE)
ALPHABET_ORDER = {char: index for index, char in enumerate("АБВГҐДЕЁЄЖЗИЫІЇЙКЛМНОПРСТУФХЦЧШЩЪЬЭЮЯ")}
# The combined spelling Вершац(Нестеровка) is explicit in the finding aid for case 70.
CATALOG_ALIASES = {
    ("Єлисаветградський повіт", "вершац(нестеровка)"): "вершац",
    ("Єлисаветградський повіт", "нестеровка"): "вершац",
}


def name_key(text):
    return re.sub(r"\s*([()])\s*", r"\1", PLACE_PREFIX.sub("", text.strip())).casefold()


def alphabetical_key(text):
    return tuple((ALPHABET_ORDER.get(char, len(ALPHABET_ORDER)), char) for char in text.upper())


def district_aliases():
    aliases = {key.casefold(): title for key, title in DISTRICT_TITLES.items()}
    aliases.update({title.casefold(): title for title in DISTRICT_TITLES.values()})
    with DISTRICTS_CSV.open(encoding="utf-8-sig", newline="") as stream:
        for row in csv.DictReader(stream):
            title = DISTRICT_TITLES.get(row["district_en"], row["district_historical"])
            aliases[row["district_en"].casefold()] = title
            aliases[row["district_historical"].casefold()] = title
    aliases.update({
        "александрийский уезд": DISTRICT_TITLES["Oleksandriia"],
        "бобринецкий уезд": DISTRICT_TITLES["Bobrynets"],
        "новомиргородский уезд": DISTRICT_TITLES["Novomyrhorod"],
        "yelisavetgrad / voznesensk": DISTRICT_TITLES["Voznesensk"],
    })
    return aliases


def district_and_context(value, aliases):
    parts = [part.strip() for part in value.split(",") if part.strip()]
    titles = {aliases[part.casefold()] for part in parts if part.casefold() in aliases}
    remainder = [part for part in parts if part.casefold() not in aliases]
    return next(iter(titles)) if len(titles) == 1 else "", remainder


def github_anchor(title):
    return re.sub(r"[^\w -]", "", title.casefold()).replace(" ", "-")


def format_leaves(leaves: str) -> str:
    parts = []
    for span in leaves.split(","):
        span = span.strip()
        start, separator, end = span.partition("–")
        if span:
            parts.append(start.strip() if separator and start.strip() == end.strip() else span)
    if not parts:
        return ""
    label = "л." if len(parts) == 1 and "–" not in parts[0] else "лл."
    return f", {label} {', '.join(parts)}"


def catalog_citation(row):
    citation = f"фонд {row['fond']}, опис {row['opis']}, справа {row['case']}"
    if row["year"]:
        citation += f", {row['year']}"
    if row["church"]:
        citation += f", церква: {row['church']}"
    if row["note"]:
        citation += f" ({row['note']})"
    if row["locator"]:
        citation += f", {row['locator']}"
    return citation


def new_entry():
    return {"modern": "", "historical": [], "context": [], "references": []}


def add_catalog_references(entries, known_places, place_details, aliases):
    notes = defaultdict(list)
    with CATALOG_CSV.open(encoding="utf-8", newline="") as stream:
        for row in csv.DictReader(stream):
            district, remainder = district_and_context(row["district"], aliases)
            place = row["place"].strip()
            citation = catalog_citation(row)
            if not place or re.match(r"^Кирасирского .*полк", place, re.IGNORECASE):
                if place:
                    citation += f" ({place})"
                notes[district or row["district"]].append(citation)
                continue

            context = [part for part in remainder if re.search(r"волость|округ", part, re.IGNORECASE)]
            context.extend(DISTRICT_CONTEXT.findall(f"{place} {row['church']} {row['note']}"))
            if not district and row["district"]:
                context.append(row["district"])
            key = name_key(place)
            matches = known_places.get((district, key), set()) if district else set()
            place_id = row.get("place_id", "").strip()
            if place_id and place_id not in place_details:
                raise ValueError(f"Unknown catalog place_id: {place_id}")
            if not place_id and len(matches) == 1:
                candidate = next(iter(matches))
                _, _, _, volost = place_details[candidate]
                if not context or all(part.casefold() == volost.casefold() for part in context):
                    place_id = candidate
            catalog_key = CATALOG_ALIASES.get((district, key), key)
            # Preserve distinct named volosts and military districts for unlinked places.
            identity = place_id or (catalog_key, tuple(dict.fromkeys(part.casefold() for part in context)))
            if place_id:
                known_district, modern, historical, volost = place_details[place_id]
                if district and known_district and district != known_district:
                    raise ValueError(f"Conflicting catalog district for {place_id}: {district}")
                district = district or known_district
            entry = entries[district, identity]
            if place_id:
                entry["modern"] = modern
                entry["historical"].extend(filter(None, (historical,)))
                entry["context"].extend(filter(None, (volost,)))
            entry["historical"].append(place)
            entry["context"].extend(context)
            entry["references"].append(citation)
    return notes


def locality_rows(entries):
    districts = defaultdict(list)
    for (district, _), entry in entries.items():
        historical = list(dict.fromkeys(entry["historical"]))
        modern = entry["modern"]
        if modern:
            name = modern
        else:
            name = min(historical, key=lambda value: (
                bool(PLACE_PREFIX.match(value)), bool(re.match(r"^\w\.\S", value)), len(value), value.casefold(),
            ))
        variants = [value for value in historical if value != name]
        display = f"**{name}**"
        if variants:
            display += f" (іст. {', '.join(variants)})"
        context = ", ".join(dict.fromkeys(entry["context"])) or "—"
        references = "<br>".join(dict.fromkeys(entry["references"]))
        districts[district].append((alphabetical_key(name_key(name)), display, context, references))
    return districts


def build():
    with SETTLEMENTS_CSV.open(encoding="utf-8-sig", newline="") as stream:
        settlements = {row["place_id"]: row for row in csv.DictReader(stream)}
    aliases = district_aliases()

    mentions_by_place = defaultdict(list)
    for path in sorted(MENTIONS_DIR.glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for mention in csv.DictReader(stream):
                place_id = mention["place_id"]
                if place_id not in settlements:
                    raise ValueError(f"{path}: unknown place_id {place_id}")
                mentions_by_place[place_id].append(mention)

    entries = defaultdict(new_entry)
    known_places = defaultdict(set)
    place_details = {}
    administrative = []
    uncertain = []
    for place_id, row in settlements.items():
        kind = row["settlement_type"].strip()
        locality_kinds = re.sub(r"\([^)]*\)", "", kind).lower().split("/")
        if kind not in ADMIN_TYPES and not any(value.strip() in LOCALITY_TYPES for value in locality_kinds):
            continue
        name_uk = row["name_uk"].strip()
        name_hist = row["name_historical"].strip()
        name = name_uk or name_hist
        display = f"**{name}**" + (f" (іст. {name_hist})" if name_uk and name_hist else "")
        sort_key = alphabetical_key(name_key(name))
        district, remainder = district_and_context(row["district_ri"], aliases)
        volost = row.get("volost_historical", "").strip()
        refs = []
        for m in mentions_by_place.get(place_id, ()):
            record_type = RECORD_TYPES.get(m["record_type"], m["record_type"])
            coverage = ", ".join(filter(None, (record_type, m["year"])))
            status = ", прив’язка потребує перевірки" if m["verification_status"] == "needs_review" else ""
            leaves = format_leaves(m["leaves"])
            reference = f"[`{m['source_id']}`]({m['repo_link']}) ({coverage}, {m['records_count']} зап.{leaves}{status})"
            reading = m.get("uncertain_name", "").strip()
            if reading or UNCERTAIN_READING.search(name_hist):
                uncertain.append((sort_key, display, reading or name_hist, reference))
            else:
                refs.append(reference)
        if kind in ADMIN_TYPES:
            if refs:
                geography = ", ".join(filter(None, (volost, district, *remainder))) or "—"
                administrative.append((sort_key, display, geography, "<br>".join(refs)))
            continue
        if not UNCERTAIN_READING.search(name_hist):
            for variant in (name_uk, name_hist, row["name_alt"]):
                if variant.strip():
                    known_places[district, name_key(variant)].add(place_id)
        place_details[place_id] = (district, name_uk, name_hist, volost)
        if refs:
            entry = entries[district, place_id]
            entry["modern"] = name_uk
            if name_hist:
                entry["historical"].append(name_hist)
            entry["context"].extend(filter(None, (volost, *remainder)))
            entry["references"].extend(refs)

    catalog_notes = add_catalog_references(entries, known_places, place_details, aliases)
    by_district = locality_rows(entries)
    district_list = sorted(by_district, key=lambda name: (not name, alphabetical_key(name)))
    titles = {name: name or UNKNOWN_DISTRICT for name in district_list}
    nav = " · ".join(f"[{title}](#{github_anchor(title)})" for title in titles.values()) or "—"
    lines = [START_MARKER, f"Швидкий перехід / Quick jump: {nav}", ""]
    headings = {
        "locality": "| Населений пункт (суч. / іст.) | Волость / Округ | Згадки у справах |",
        "admin": "| Адміністративна одиниця | Волость / Повіт | Згадки у справах |",
        "uncertain": "| Локація | Непевне читання назви | Згадки у справах |",
        "catalog": "| Повіт / Територія | Справи та примітки з покажчика |",
    }

    def add_table(title, heading, entries):
        columns = headings[heading].count("|") - 1
        lines.extend([f"### {title}", "", headings[heading], "| " + " | ".join([":---"] * columns) + " |"])
        for row in entries:
            cells = (value.replace("|", "&#124;") for value in row)
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")

    for district in district_list:
        add_table(titles[district], "locality", [row[1:] for row in sorted(by_district[district])])
    if administrative:
        add_table("Адміністративні одиниці без вказівки поселення (волості та повіти)", "admin",
                  [row[1:] for row in sorted(administrative)])
    if uncertain:
        add_table("Непевні читання", "uncertain", [row[1:] for row in sorted(uncertain)])
    if catalog_notes:
        add_table("Описи й примітки до справ", "catalog", [
            (district or "—", "<br>".join(dict.fromkeys(catalog_notes[district])))
            for district in sorted(catalog_notes, key=lambda name: (not name, alphabetical_key(name)))
        ])
    lines.append(END_MARKER)

    readme = README_PATH.read_text(encoding="utf-8")
    new_readme, replacements = re.subn(
        f"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        lambda _: "\n".join(lines),
        readme,
        flags=re.DOTALL,
    )
    if replacements != 1:
        raise ValueError("README must contain one generated index block")
    if new_readme != readme:
        README_PATH.write_text(new_readme, encoding="utf-8")


if __name__ == "__main__":
    build()
