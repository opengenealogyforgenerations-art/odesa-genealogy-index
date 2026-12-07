import csv
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
SETTLEMENTS_CSV = ROOT / "data" / "gazetteer" / "settlements.csv"
DISTRICTS_CSV = ROOT / "data" / "gazetteer" / "districts.csv"
MENTIONS_DIR = ROOT / "data" / "mentions"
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
ADDITIONAL_DISTRICTS = {"Voznesensk": "Вознесенський повіт", "Pervomaisk": "Первомайський повіт",
                        "Kobeliaky": "Кобеляцький повіт", "Yelisavetgrad / Voznesensk": "Вознесенський повіт"}
UNCERTAIN_READING = re.compile(r"\?|\[illegible\]|чтение предварительное", re.IGNORECASE)


def clean_sort_key(text: str) -> str:
    s = re.sub(r"^(с\.|м\.|с-ще|сел\.|кол\.|вол\.|г\.|сл\.|х\.)\s+", "", str(text).strip(), flags=re.IGNORECASE)
    return s.lower()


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


def build():
    with SETTLEMENTS_CSV.open(encoding="utf-8-sig", newline="") as stream:
        settlements = {row["place_id"]: row for row in csv.DictReader(stream)}

    with DISTRICTS_CSV.open(encoding="utf-8-sig", newline="") as stream:
        district_names = {row["district_en"]: row["district_historical"] for row in csv.DictReader(stream)}
    district_names.update(ADDITIONAL_DISTRICTS)

    mentions_by_place = defaultdict(list)
    for path in sorted(MENTIONS_DIR.glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for mention in csv.DictReader(stream):
                place_id = mention["place_id"]
                if place_id not in settlements:
                    raise ValueError(f"{path}: unknown place_id {place_id}")
                mentions_by_place[place_id].append(mention)

    by_letter = defaultdict(list)
    administrative = []
    uncertain = []
    for place_id, mentions in mentions_by_place.items():
        row = settlements[place_id]
        kind = row["settlement_type"].strip()
        locality_kinds = re.sub(r"\([^)]*\)", "", kind).lower().split("/")
        if kind not in ADMIN_TYPES and not any(value.strip() in LOCALITY_TYPES for value in locality_kinds):
            continue
        name_uk = row["name_uk"].strip()
        name_hist = row["name_historical"].strip()
        display = f"**{name_uk}** (іст. {name_hist})" if name_uk and name_hist else f"**{name_uk or name_hist}**"
        sort_key = clean_sort_key(name_uk or name_hist)
        district = row["district_ri"].strip()
        geography = ", ".join(dict.fromkeys(filter(None, (
            row.get("volost_historical", "").strip(), district_names.get(district, district),
            row["governorate_ri"].strip(), row["modern_region"].strip(),
        )))) or "—"
        refs = []
        for m in mentions:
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
        if not refs:
            continue
        item = (sort_key, display, geography, "; ".join(refs))
        if kind in ADMIN_TYPES:
            administrative.append(item)
        else:
            by_letter[sort_key[:1].upper() or "#"].append(item)

    letters = sorted(by_letter, key=lambda c: (UKR_ALPHABET.find(c) if c in UKR_ALPHABET else 999, c))
    nav = " · ".join(f"[{ch}](#{ch.lower()})" for ch in letters) or "—"
    lines = [START_MARKER, f"Швидкий перехід / Quick jump: {nav}", ""]
    headings = {
        "locality": "| Населений пункт (суч. / іст.) | Волость / Повіт / Регіон | Згадки у справах (Mentions) |",
        "admin": "| Адміністративна одиниця | Волость / Повіт / Регіон | Згадки у справах |",
        "uncertain": "| Локація | Непевне читання назви | Згадки у справах |",
    }

    def add_table(title, heading, entries):
        lines.extend([f"### {title}", "", headings[heading], "| :--- | :--- | :--- |"])
        for _, name, context, references in sorted(entries):
            cells = (value.replace("|", "&#124;") for value in (name, context, references))
            lines.append("| " + " | ".join(cells) + " |")
        lines.append("")

    for letter in letters:
        add_table(letter, "locality", by_letter[letter])
    if administrative:
        add_table("Адміністративні одиниці без вказівки поселення (волості та повіти)", "admin", administrative)
    if uncertain:
        add_table("Непевні читання", "uncertain", uncertain)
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
