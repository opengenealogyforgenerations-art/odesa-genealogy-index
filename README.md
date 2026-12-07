# odesa-genealogy-index

[Alphabetical Index of Linked Records / Алфавітний покажчик згаданих локацій](https://github.com/opengenealogyforgenerations-art/odesa-genealogy-index/blob/main/README.md)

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

### Географічне охоплення за справами

| Справа | Що відображено в покажчику |
| :--- | :--- |
| [Р-8085/6/1](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) | Місця смерті з усіх 965 актів, зокрема волості, де назву поселення не зазначено. |
| [Р-8085/6/2](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) | Місця смерті з усіх 974 актів. |
| [Р-8085/6/3](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) | Місця смерті з усіх 1 000 актів, зокрема згадки про Антоно-Кодинцевську, Курисово-Покровську та Ландауську волості. |
| [Р-8085/6/4](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) | Для кожної локації вказано кількість актів, у яких її згадано. Один акт може містити кілька локацій. Позначка «0 зап.» вказує на згадку в заголовку серії. |
| [Р-8085/6/7](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) | Індексовано 524 з 839 актів за названими місцями смерті. Адреси заявників і чотири записи, де вказано лише вулицю або провулок, залишено в розшифровці. |

<!-- AUTO_INDEX_START -->
Швидкий перехід / Quick jump: [А](#а) · [Б](#б) · [В](#в) · [Г](#г) · [Д](#д) · [Е](#е) · [З](#з) · [К](#к) · [Л](#л) · [М](#м) · [Н](#н) · [О](#о) · [П](#п) · [Р](#р) · [С](#с) · [Т](#т) · [У](#у) · [Ш](#ш) · [Щ](#щ)

### А

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Александровка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 10 зап., лл. 44–45) |
| **Александровка** | Voznesensk | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 4 зап., лл. 93 об.–95, прив’язка потребує перевірки) |
| **Анатольевка** | — | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 36 зап., лл. 61–63 об., 64 об.–65, прив’язка потребує перевірки) |
| **Андреевка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 15 зап., лл. 51 об.–72 об., прив’язка потребує перевірки) |
| **Анетова** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 46) |
| **Анетовка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 35 зап., лл. 45 об.–49 об., прив’язка потребує перевірки) |
| **Антоно-Кодинцевская волость** | — | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 1 зап., лл. 10, прив’язка потребує перевірки) |
| **с-ще Арбузинка** *(іст. с. Арбузинка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 16 зап., лл. 45–46 об.); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 50 зап., лл. 1–10, 11–12 об., 77 об., прив’язка потребує перевірки) |
| **Арбузинська волость** *(іст. Арбузинская волость)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 409 зап., лл. 15 об.–58 об.) |

### Б

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Беляевка** | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 94 зап., лл. 10–19) |
| **Березовка** | Odesa | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 34 зап., лл. 83–86 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 46 об., прив’язка потребує перевірки) |
| **Благодатное** | Tiraspol (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 76 об., прив’язка потребує перевірки) |
| **Богдановка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 60 об., прив’язка потребує перевірки) |
| **Бондаренко** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 32 об., прив’язка потребує перевірки) |
| **с. Білоусівка** *(іст. с. Белоусовка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 31 зап., лл. 1 об.–4 об.); [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 55 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 5 зап., лл. 29 об., 32, 51 об., 87, 91 об., прив’язка потребує перевірки) |

### В

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Великодолинское** *(іст. Гросс-Либенталь)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 32 зап., лл. 38, 39–40 об., 41 об.–43, 44) |
| **с-ще Веселинове** *(іст. м. Веселиново)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 16 зап., лл. 14–15 об.); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 95, прив’язка потребує перевірки) |
| **Викторовка** | Ananyiv (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 55, прив’язка потребує перевірки) |
| **Владимировка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 19 зап., лл. 32–43 об., прив’язка потребує перевірки) |
| **Вознесенск** | Voznesensk | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 51); [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 137 зап., лл. 51 об.–89 об., 90 об.–92, 97, прив’язка потребує перевірки) |

### Г

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Граденицы** | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 59 зап., лл. 1 об.–7) |
| **Григорьевка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 53 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 7 зап., лл. 72–72 об., 73 об., 77 об., 80–80 об., прив’язка потребує перевірки) |

### Д

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Дальник** | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 39 зап., лл. 94 об.–98, прив’язка потребує перевірки) |
| **Димитровка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 15 зап., лл. 39–44 об., прив’язка потребує перевірки) |
| **Дмитриевка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 42 об., прив’язка потребує перевірки) |
| **Доброалександровка** *(іст. Александергильф)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 7 зап., лл. 35 об., 38 об., 44) |
| **Дружелюбовка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 33 об.); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 6 зап., лл. 56 об.–57 об., 61, 62–62 об., прив’язка потребує перевірки) |
| **Дубассар** | Tiraspol | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 19 зап., лл. 25 об.–26, 27–27 об., 28 об., 29 об.–30, 32–34, прив’язка потребує перевірки) |

### Е

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Екатериновка** | Ananyiv (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 89, прив’язка потребує перевірки) |

### З

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Зульц** | — | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 5 зап., лл. 89, прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 98 об., прив’язка потребує перевірки) |

### К

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Калаглия** | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 162 зап., лл. 45 об.–61, 89 об.) |
| **Каменка** *(іст. Мангейм)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 20 зап., лл. 78 об.–98 об., прив’язка потребує перевірки) |
| **Капитанка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 10 зап., лл. 35 об.–36, прив’язка потребує перевірки) |
| **Карманово** *(іст. Нейдорф)* | Tiraspol (Odesa Oblast) | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 6 зап., лл. 22, 23, прив’язка потребує перевірки) |
| **Катериновка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 10 зап., лл. 61–77 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 12 зап., лл. 72–72 об., 73 об., 74 об., 75 об., 76 об.–77, 82, прив’язка потребує перевірки) |
| **Кобеляки** | — | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 72 об., прив’язка потребує перевірки) |
| **Коротное** | — | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 0 зап., лл. 19, прив’язка потребує перевірки) |
| **Коротное** | — | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 42, прив’язка потребує перевірки) |
| **с-ще Костянтинівка** *(іст. м. Константиновка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 178 зап., лл. 79 об.–97); [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 11 зап., лл. 1–2); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 14, прив’язка потребує перевірки) |
| **Красное** *(іст. Красна)* | Akkerman (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 54 об., прив’язка потребує перевірки) |
| **Курисово-Покровская волость** | — | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 96 зап., лл. 91–100 об., прив’язка потребує перевірки) |

### Л

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Ландауская волость** | — | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 99 зап., лл. 79–88 об., прив’язка потребує перевірки) |
| **Любополь** | Odesa | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 21 зап., лл. 7–8, 9–9 об.) |

### М

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Малаешты** | — | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 14 об., прив’язка потребує перевірки) |
| **Малодолинское** *(іст. Клейн-Либенталь)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 59 зап., лл. 35 об.–38 об., 39 об.–41, 43–43 об., 44 об.–45) |
| **Мангеймовка** | Odesa | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 2 зап., лл. 79, прив’язка потребує перевірки) |
| **Мариново** *(іст. Ней-Фрейденталь)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 95, прив’язка потребує перевірки) |
| **Марьяновка** *(іст. Мариенталь)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 2 зап., лл. 39 об.) |
| **Марьяновка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 41 об.) |
| **Марьяновка** | — | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 44, прив’язка потребує перевірки) |
| **с. Мар’янівка** *(іст. с. Марьяновка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 2 зап., лл. 45) |
| **Маяки** | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 138 зап., лл. 65–79) |
| **Михайловка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 64 зап., лл. 2–61 об., прив’язка потребує перевірки) |
| **с. Михайлівка** *(іст. с. Михайловка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 5 зап., лл. 12 об.–12 об.) |

### Н

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Незавертайловка** | — | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 40, прив’язка потребує перевірки) |
| **Николаевка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 20 зап., лл. 33–40, прив’язка потребує перевірки) |
| **Новая-Слободка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 40 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 2 зап., лл. 56–56 об., прив’язка потребує перевірки) |
| **Ново-Владимировка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 38 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 2 зап., лл. 60 об.–61, прив’язка потребує перевірки) |
| **Ново-Ивановка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1918, 1919, 1920, 20 зап., лл. 56–73, прив’язка потребує перевірки) |
| **Ново-Красное** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 183 зап., лл. 50–78 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 30 зап., лл. 3, 72–72 об., 73 об.–74, 75, 76–79 об., 80 об.–81, 82, прив’язка потребує перевірки) |
| **Ново-Павловка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 37, прив’язка потребує перевірки) |
| **Новоградковка** *(іст. Нейбург)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 1 зап., лл. 35) |
| **Новогригорьевка** | Voznesensk | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 96, прив’язка потребує перевірки) |
| **Новоселовка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 36 об., прив’язка потребує перевірки) |
| **Новослободка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 43, прив’язка потребує перевірки) |

### О

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Овидиополь** | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 159 зап., лл. 19 об.–35) |
| **Очаков** | — | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 14 зап., лл. 90–91) |

### П

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Парканы** | Tiraspol (Odesa Oblast) | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 16 зап., лл. 13–15 об., 17–18, прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 30, прив’язка потребує перевірки) |
| **Песчаное** *(іст. Шпейер)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 95 об., прив’язка потребує перевірки) |
| **Плоское** | Tiraspol (Odesa Oblast) | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 8 зап., лл. 46 об.–48, прив’язка потребує перевірки) |
| **Покровська волость** *(іст. Покровская волость)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 114 зап., лл. 68–79 об.) |
| **с. Прибужани** *(іст. м. Ново-Кантакузенка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 97 зап., лл. 58 об.–68) |

### Р

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Раково** | Voznesensk | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 13 зап., лл. 92 об.–93, 95 об.–96 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 7 зап., лл. 24, 30, 34, 41 об., 45, 47, прив’язка потребує перевірки) |
| **Раштадт** | Voznesensk | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 109 зап., лл. 21–31 об., прив’язка потребує перевірки) |
| **Романовка** | Ananyiv (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 7 зап., лл. 1–1 об., 9, 12, 63, 69 об., прив’язка потребує перевірки) |
| **Рыбалка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 10 зап., лл. 54 об.–55, прив’язка потребує перевірки) |

### С

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Секретарка** | Odesa | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 2 зап., лл. 98 об., прив’язка потребує перевірки) |
| **Семеновка** | Balta (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 2, прив’язка потребує перевірки) |
| **Сербуловка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 86 зап., лл. 2 об.–21); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 27 зап., лл. 13 об.–20 об., 30, прив’язка потребує перевірки) |
| **Славяно-Сербка** | — | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 47 об., прив’язка потребує перевірки) |
| **Слободзея** | — | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 2 зап., лл. 51, 53 об., прив’язка потребує перевірки) |
| **Солонное** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 60 зап., лл. 6 об.–15 об.); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 3 зап., лл. 46, 49, 51, прив’язка потребує перевірки) |
| **Софиевка** | Ananyiv (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 82, прив’язка потребує перевірки) |
| **Средние Лагери** | — | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 2 зап., лл. 59 об.–60, прив’язка потребує перевірки) |

### Т

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Ташлык** | Tiraspol | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 23 зап., лл. 1–3, прив’язка потребує перевірки) |
| **Терновка** | — | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 5 зап., лл. 13 об.–14, прив’язка потребує перевірки) |
| **Терновка** | — | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 29 зап., лл. 84–86 об., прив’язка потребує перевірки) |
| **Тимофеевка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 57 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 2 зап., лл. 78, 79 об., прив’язка потребує перевірки) |
| **Тираспольский уезд** | — | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 2 зап., лл. 28–28 об., прив’язка потребує перевірки) |
| **Троицкое** | Voznesensk | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 3 зап., лл. 99 об.–100 об., прив’язка потребує перевірки) |
| **с. Троїцьке** *(іст. с. Троицкое)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 7 зап., лл. 1–1 об., прив’язка потребує перевірки); [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 78 зап., лл. 86 об.–94, прив’язка потребує перевірки) |

### У

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Ульяновка** | — | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 34 об.) |

### Ш

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Широколановка** *(іст. Ландау)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. 94 об., прив’язка потребує перевірки) |

### Щ

| Населений пункт (суч. / іст.) | Повіт / Регіон | Згадки у справах (Mentions) |
| :--- | :--- | :--- |
| **Щербанка** *(іст. Эльзас)* | Odesa (Odesa Oblast) | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 26 зап., лл. 80 об.–83) |
| **с. Щербані** *(іст. с. Щербанка)* | Yelisavetgrad / Voznesensk (Mykolaiv Oblast) | [`UA-DAOO-R8085-0006-0001`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0001) (смерті, 1920, 90 зап., лл. 4 об.–14) |

### Непевні читання

Тут наведено згадки з позначками непевного читання назви, адреси або номера аркуша.

| Локація | Написання в джерелі | Згадки у справах |
| :--- | :--- | :--- |
| **Белоусские Могилы (?)** | [Белоуские?] Могилы | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 55, прив’язка потребує перевірки) |
| **Болгарка** | Болгарка / с. Болгарка | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 19 зап., лл. 23 об., 25–26, 30 об., 31 об., 32 об.–33, 35 об., 36 об., 37 об., 39, 43–43 об., 45, 65 об., 67, [42?], прив’язка потребує перевірки) |
| **Васводское (?)** | [Васводское?] | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1919, 1920, 5 зап., лл. 56 об., прив’язка потребує перевірки) |
| **Великокомаровка** *(іст. Кассель)* | с. [Кассель?] | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 18, прив’язка потребує перевірки) |
| **Вознесенск** | Вознесенск | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 5 зап., лл. 7 об., 40, 44 об., 62, [42?] об., прив’язка потребує перевірки) |
| **Ганинка (?)** | д. [Ганинка?] | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 48, прив’язка потребує перевірки) |
| **Глинной?** | хутор. [Глинной?] | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 60, прив’язка потребує перевірки) |
| **Глиное** *(іст. Глюксталь)* | с. [Глинное?] / с. [Глиное?] / с. Глиное | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 17 зап., лл. 22 об.–25 об., прив’язка потребує перевірки) |
| **Гоюксталь?** | село [Гоюксталь?] | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 5 зап., лл. 64, прив’язка потребує перевірки) |
| **Григориополь** | [г.?] Григориополь / [с.?] Григориополь / Григориополь / г. Григориополь / с. Григориополь | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 32 зап., лл. 4–5, 6–7 об., 8 об., 9 об.–13, прив’язка потребує перевірки) |
| **Делакеу** | с. [Делакеу?] | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 10 зап., лл. 4 об.–6 об., 12 об., прив’язка потребує перевірки) |
| **Зеленый Дубинок (?)** | [Зеленый Дубинок?] | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 41, прив’язка потребує перевірки) |
| **Карагашская балка?** | В [Карагашской?] балке, по дор. в Тирасполь | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 50 об., прив’язка потребує перевірки) |
| **Кемпера (?)** | х. [Кемпера?] | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 5 зап., лл. 34, прив’язка потребує перевірки) |
| **Колосово** *(іст. Бергдорф)* | с. [Калосово?] | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 10 зап., лл. 18 об.–19, 23 об.–24, прив’язка потребує перевірки) |
| **Круглино?** | село [Круглино?] | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 53 об., прив’язка потребує перевірки) |
| **Мангеймовка** | с. Мангеймовка [?], Мангеймская волость [?] | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 5 зап., лл. 1, прив’язка потребує перевірки) |
| **Радекова (?)** | дер. [Радекова?] | [`UA-DAOO-R8085-0006-0002`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0002) (смерті, 1920, 1 зап., лл. 43 об., прив’язка потребує перевірки) |
| **Розалевка** | Село [Розалевское?]. тир. уез. | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 0 зап., лл. 41, прив’язка потребує перевірки) |
| **Роково?** | село [Роково?], Антоно-Кодинцевская волость | [`UA-DAOO-R8085-0006-0003`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0003) (смерті, 1920, 5 зап., лл. 8 об., прив’язка потребує перевірки) |
| **Сарабуз?** | село [Сарабуз?], Одесск. уез. | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 46 об., прив’язка потребує перевірки) |
| **Ташлык?** | [Ташлык?] | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 1 зап., лл. 50 об., прив’язка потребує перевірки) |
| **Тирасполь** | Тир. Конверная № 40 [чтение предварительное] / Тирасп. Торговая 11 / Тирасполь | [`UA-DAOO-R8085-0006-0007`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0007) (смерті, 1920, 483 зап., лл. 28, 29–32, 33–77 об., 79–83 об., [78?], [78?] об., прив’язка потребує перевірки) |
| **Ульяновка** | д. Ульяновка | [`UA-DAOO-R8085-0006-0006`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0006) (шлюби, 1920, 1 зап., лл. [59?] об., прив’язка потребує перевірки) |
| **хут. [Канай?]** | хут. [Канай?] | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 18 об., прив’язка потребує перевірки) |
| **хутор [Гуртоп?]** | хутор [Гуртоп?] | [`UA-DAOO-R8085-0006-0004`](https://github.com/opengenealogyforgenerations-art/ua-daoo-r8085-0006/tree/main/records/r8085_06_0004) (смерті, 1920, 1 зап., лл. 12 об., прив’язка потребує перевірки) |

<!-- AUTO_INDEX_END -->
