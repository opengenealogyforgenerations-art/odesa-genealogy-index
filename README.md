# odesa-genealogy-index

Historical gazetteer and cross-reference index of settlements, parishes, and cemeteries in the Odesa region (Russian Empire & USSR) linked to archival records of the State Archives of Odesa Oblast (DAOO).

Історико-географічний довідник та зведений покажчик населених пунктів, парафій і кладовищ Одеського регіону (Російська імперія та СРСР) із посиланнями на архівні справи ДАОО.

---

## Repository Structure / Структура репозиторію

```text
odesa-genealogy-index/
├── README.md                     # Auto-generated alphabetical index of mentioned places
├── data/
│   ├── gazetteer/                # Reference tables (Russian Empire -> USSR)
│   │   ├── districts.csv         # Governorates & uyezds (1784–1920) -> USSR raions
│   │   ├── settlements.csv       # 560+ villages, townships, suburbs & colonies
│   │   ├── parishes.csv          # Orthodox, Catholic, Lutheran, Jewish & other congregations
│   │   └── cemeteries.csv        # Historical & Soviet cemeteries with founding dates
│   └── mentions/                 # Archival cross-references linked via place_id
│       └── r8085_06_mentions.csv # Mentions from Fond R-8085, Op. 6 (Civil Registry / ZAGS)
├── schemas/
│   └── gazetteer-schema.md       # Column definitions & ID conventions
└── scripts/
    └── build_readme.py           # Regenerates the alphabetical index below
```

## How to Add New Records / Як додавати нові справи

1. Add new rows to `data/mentions/<fond>_mentions.csv` referencing `place_id` from `data/gazetteer/settlements.csv`. Use the GitHub URL of the transcription for `repo_link`.
2. Run `python scripts/build_readme.py` to update the alphabetical index below.

---

## Alphabetical Index of Linked Records / Алфавітний покажчик згаданих локацій

Знайдіть населений пункт за сучасною або історичною назвою. У кожному посиланні вказано архівну справу, тип актів, рік, кількість записів і аркуші, якщо вони відомі. Відкрийте справу в архівному репозиторії та шукайте прізвище в CSV з розшифровкою.

<!-- AUTO_INDEX_START -->
Швидкий перехід / Quick jump: [А](#а) · [Б](#б) · [В](#в) · [К](#к) · [М](#м) · [П](#п) · [Т](#т) · [Щ](#щ)

### А

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **с-ще Арбузинка** *(іст. с. Арбузинка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 16 зап., лл. 45–46 об.) |
| **Арбузинська волость** *(іст. Арбузинская волость)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 409 зап., лл. 15 об.–58 об.) |

### Б

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **с. Білоусівка** *(іст. с. Белоусовка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 31 зап., лл. 1 об.–4 об.) |

### В

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **с-ще Веселинове** *(іст. м. Веселиново)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 16 зап., лл. 14–15 об.) |

### К

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **с-ще Костянтинівка** *(іст. м. Константиновка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 178 зап., лл. 79 об.–97) |

### М

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **с. Мар’янівка** *(іст. с. Марьяновка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 1 зап., лл. 45); [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 1 зап., лл. 45) |
| **с. Михайлівка** *(іст. с. Михайловка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 5 зап., лл. 12 об.–12 об.) |

### П

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Покровська волость** *(іст. Покровская волость)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 114 зап., лл. 68–79 об.) |
| **с. Прибужани** *(іст. м. Ново-Кантакузенка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 97 зап., лл. 58 об.–68) |

### Т

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **с. Троїцьке** *(іст. с. Троицкое)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 7 зап., лл. 1–1 об., прив’язка потребує перевірки) |

### Щ

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **с. Щербані** *(іст. с. Щербанка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 90 зап., лл. 4 об.–14) |

<!-- AUTO_INDEX_END -->
