import re
from pathlib import Path
from collections import defaultdict
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SETTLEMENTS_CSV = ROOT / "data" / "gazetteer" / "settlements.csv"
MENTIONS_DIR = ROOT / "data" / "mentions"
README_PATH = ROOT / "README.md"

START_MARKER = "<!-- AUTO_INDEX_START -->"
END_MARKER = "<!-- AUTO_INDEX_END -->"

UKR_ALPHABET = "АБВГҐДЕЄЖЗИІЇЙКЛМНОПРСТУФХЦЧШЩЬЮЯ"


def clean_sort_key(text: str) -> str:
    s = re.sub(r"^(с\.|м\.|с-ще|сел\.|кол\.|вол\.|г\.|сл\.|х\.)\s+", "", str(text).strip(), flags=re.IGNORECASE)
    return s.lower()


def build():
    settl = pd.read_csv(SETTLEMENTS_CSV)
    mention_frames = [pd.read_csv(p) for p in sorted(MENTIONS_DIR.glob("*.csv"))]
    mentions = pd.concat(mention_frames, ignore_index=True) if mention_frames else pd.DataFrame()

    mentions_by_place = defaultdict(list)
    if not mentions.empty:
        for _, m in mentions.iterrows():
            mentions_by_place[str(m["place_id"])].append(m)

    # Index all settlements that either have mentions OR are listed in gazetteer
    # Here we build the active index of mentioned places first, plus full gazetteer summary
    entries = []
    for _, row in settl.iterrows():
        pid = str(row["place_id"])
        m_list = mentions_by_place.get(pid, [])
        if not m_list:
            continue
        name_uk = str(row["name_uk"]).strip() if pd.notna(row["name_uk"]) and str(row["name_uk"]).strip() else ""
        name_hist = str(row["name_historical"]).strip()
        display = f"**{name_uk}** *(іст. {name_hist})*" if name_uk and name_uk != name_hist else f"**{name_hist}**"
        sort_base = clean_sort_key(name_uk or name_hist)

        refs = []
        for m in m_list:
            src = m["source_id"]
            link = m["repo_link"]
            cnt = m["records_count"]
            leaves = f", лл. {m['leaves']}" if pd.notna(m["leaves"]) and str(m["leaves"]).strip() else ""
            refs.append(f"[`{src}`]({link}) ({cnt} зап.{leaves})")

        entries.append({
            "letter": sort_base[0].upper() if sort_base else "#",
            "sort_key": sort_base,
            "display": display,
            "district": f"{row['district_ri']} ({row['modern_region']})",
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
