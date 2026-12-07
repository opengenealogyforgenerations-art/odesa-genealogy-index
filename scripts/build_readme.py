import csv
import re
from pathlib import Path
from collections import defaultdict

ROOT = Path(__file__).resolve().parent.parent
SETTLEMENTS_CSV = ROOT / "data" / "gazetteer" / "settlements.csv"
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
UNCERTAIN_READING = re.compile(r"\?|\[illegible\]|чтение предварительное", re.IGNORECASE)


def clean_sort_key(text: str) -> str:
    s = re.sub(r"^(с\.|м\.|с-ще|сел\.|кол\.|вол\.|г\.|сл\.|х\.)\s+", "", str(text).strip(), flags=re.IGNORECASE)
    return s.lower()


def build():
    with SETTLEMENTS_CSV.open(encoding="utf-8-sig", newline="") as stream:
        settlements = list(csv.DictReader(stream))

    mentions_by_place = defaultdict(list)
    for path in sorted(MENTIONS_DIR.glob("*.csv")):
        with path.open(encoding="utf-8-sig", newline="") as stream:
            for mention in csv.DictReader(stream):
                mentions_by_place[mention["place_id"]].append(mention)

    entries = []
    uncertain_entries = []
    for row in settlements:
        pid = str(row["place_id"])
        m_list = mentions_by_place.get(pid, [])
        if not m_list:
            continue
        name_uk = row["name_uk"].strip()
        name_hist = row["name_historical"].strip()
        display = f"**{name_uk}** *(іст. {name_hist})*" if name_uk and name_uk != name_hist else f"**{name_hist}**"
        sort_base = clean_sort_key(name_uk or name_hist)

        refs = []
        for m in m_list:
            src = m["source_id"]
            link = m["repo_link"]
            cnt = m["records_count"]
            leaves = f", лл. {m['leaves']}" if m["leaves"].strip() else ""
            status = ", прив’язка потребує перевірки" if m.get("verification_status") == "needs_review" else ""
            record_type = RECORD_TYPES.get(m["record_type"], m["record_type"])
            coverage = ", ".join(value for value in (record_type, m["year"]) if value)
            reference = f"[`{src}`]({link}) ({coverage}, {cnt} зап.{leaves}{status})"
            if any(UNCERTAIN_READING.search(value) for value in (display, m["as_written"], m["leaves"])):
                uncertain_entries.append((sort_base, display, m["as_written"], reference))
            else:
                refs.append(reference)

        if not refs:
            continue
        district, region = row["district_ri"].strip(), row["modern_region"].strip()
        geography = f"{district} ({region})" if district and region else district or region or "—"
        entries.append({
            "letter": sort_base[0].upper() if sort_base else "#",
            "sort_key": sort_base,
            "display": display,
            "district": geography,
            "refs": "; ".join(refs)
        })

    by_letter = defaultdict(list)
    for e in sorted(entries, key=lambda x: x["sort_key"]):
        by_letter[e["letter"]].append(e)

    letters = sorted(by_letter.keys(), key=lambda c: UKR_ALPHABET.find(c) if c in UKR_ALPHABET else 999)
    nav = " · ".join(f"[{ch}](#{ch.lower()})" for ch in letters) if letters else "—"

    lines = [
        START_MARKER,
        f"Швидкий перехід / Quick jump: {nav}\n",
    ]
    for ch in letters:
        lines.append(f"### {ch}\n")
        lines.append("| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |")
        lines.append("| :--- | :--- | :--- |")
        for item in by_letter[ch]:
            lines.append(f"| {item['display']} | {item['district']} | {item['refs']} |")
        lines.append("")
    if uncertain_entries:
        lines.extend([
            "### Непевні читання",
            "",
            "Тут наведено згадки з позначками непевного читання назви, адреси або номера аркуша.",
            "",
            "| Локація | Написання в джерелі | Згадки у справах |",
            "| :--- | :--- | :--- |",
        ])
        for _, display, as_written, reference in sorted(uncertain_entries):
            lines.append(f"| {display} | {as_written} | {reference} |")
        lines.append("")
    lines.append(END_MARKER)

    block = "\n".join(lines)
    readme = README_PATH.read_text(encoding="utf-8")
    new_readme = re.sub(
        f"{re.escape(START_MARKER)}.*?{re.escape(END_MARKER)}",
        block,
        readme,
        flags=re.DOTALL,
    )
    README_PATH.write_text(new_readme, encoding="utf-8")


if __name__ == "__main__":
    build()
