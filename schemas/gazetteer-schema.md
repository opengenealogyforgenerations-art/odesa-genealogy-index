# Gazetteer & Mentions Data Schema

All file names and column headers are in **English** (`UTF-8 with BOM`). Place names inside tables preserve both **historical Russian** (`name_historical`, matching original archival records) and **modern Ukrainian** (`name_uk`, matching Soviet/modern registries).

## 1. `data/gazetteer/districts.csv`
Administrative units of the Russian Empire (Kherson, Bessarabia, Podolia governorates) mapped to USSR districts (`1920–1991`).
- `district_id`: Stable identifier (`UA-DIST-ODESA`).
- `governorate_ri` / `governorate_historical`: Governorate in English and Russian.
- `district_en` / `district_historical`: Uyezd / gradonachalstvo name.
- `years_ri`: Years of existence within the Russian Empire.
- `modern_territory`: Contemporary raions/hromadas.
- `district_ussr` / `notes_ussr`: Fields to populate with USSR administrative reforms and renamings.

## 2. `data/gazetteer/settlements.csv`
Master list of villages, townships (*містечка*), suburbs (*слободи*), hamlets (*хутори*), and German/Bulgarian/Gagauz colonies.
- `place_id`: Unique stable key (`UA-MK-PRYBUZHANY`, `UA-OD-BELIAIVKA`).
- `name_historical`: Exact historical name used in Russian Empire / early 1920s records.
- `name_uk`: Modern Ukrainian official name.
- `name_alt`: Alternative, colonist (German/Bulgarian/Albanian), or intermediate names.
- `name_en`: Latin transliteration.
- `settlement_type`: Use a locality type such as `village`, `township`, `city`, `colony`, `suburb`, or `hamlet`. Use `locality` when the type is unresolved. Use `volost` or `uyezd` for administrative units cited without a locality.
- `governorate_ri`, `district_ri`: Historical governorate and uyezd. For civil registration linkage in 1920, use the historical jurisdiction applicable to the source date.
- `volost_historical`: Historical volost when independently identified for a locality.
- `district_ussr`, `renamed_ussr`, `modern_region`: Soviet and modern administrative fields.

## 3. `data/gazetteer/parishes.csv`
Orthodox, Old Believer, Roman Catholic, Lutheran, Reformed, Armenian, Karaite, and Jewish congregations.
- `parish_id`: Unique key (`PAR-OD-001`).
- `locality_historical`, `governorate_ri`, `district_ri`: Geographic location.
- `parish_name_historical`: Dedication / name of the church, chapel, synagogue, or prayer house.
- `confession`: Religious denomination.
- `archival_fund`: Archival holding in DAOO / RSHA / SAVO (e.g., `ДАОО, ф. 37`).
- `status_ussr`: Closing, demolition, or repurposing notes during the Soviet period.

## 4. `data/gazetteer/cemeteries.csv`
Historical and Soviet-era cemeteries of Odesa and district centers.
- `cemetery_id`: Unique key (`CEM-OD-001`).
- `cemetery_name_historical`, `locality`: Name and location.
- `founded_date`, `status_history`: Founding date and closing/demolition timeline.
- `confession`, `archival_notes`: Associated parishes and archival references.
- `status_ussr`: Soviet municipal decisions and status.

## 5. `data/mentions/*.csv`
Cross-reference tables linking `place_id` from `settlements.csv` to archival repositories (e.g., `ua-daoo-r8085-0006`).
- `place_id`: Foreign key to `settlements.csv`.
- `source_id`: Archival file identifier (`UA-DAOO-R8085-0006-0001`).
- `record_type`: `death`, `birth`, `marriage`, `metric`, `confession_list`.
- `year`: Year(s) covered.
- `as_written`: Locality or administrative-unit spelling in the source. Keep street-level details in the case transcription. When an address is grouped under a city, use the city as the mention label.
- `uncertain_name`: Optional uncertain locality or administrative name for the separate readings table. Address and folio uncertainty stays with the relevant address or citation.
- `frames`, `leaves`, `records_count`: Source citation metrics.
- `repo_link`: Absolute GitHub URL to the transcription in its archival repository.
- `verification_status`: `verified` for confirmed matches or `needs_review` for provisional matches.
