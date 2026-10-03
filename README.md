# Generating Synthetic Data based on PUMS metadata and Splitting PUMS data
This repository prepares datasets. It builds a cleaned
dataset from the U.S. Census Bureau's ACS Public Use Microdata Sample, draws
reproducible samples from it, and generates a synthetic dataset with the same
structure. The raw data is not included; the steps below describe how to obtain
and verify it.

This repository was built as part of a thesis.
## Setup
Using Python 3.12.

```bash
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Data from PUMS
Public Use Microdata Sample (PUMS) is public, person-level survey data from the United States Census Bureau, containing sensitive attributes such as income and race. The dataset used in this repo was gathered from [American Community Survey 1-Year Public Use Microdata Sample (PUMS), 2024](https://www.census.gov/programs-surveys/acs/microdata/access.html). It consists of records from the California person file (`csv_pca.zip`) on the Census Bureau FTP site, available [here](https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/), file date 2025-12-04. From this file the variables AGEP, SEX, SCHL, RAC1P, PINCP and MAR were extracted, unweighted.

### Checksum
The raw data is not included in this repository. It contains individual-level records, and the source may later withdraw or replace it for privacy reasons. Instead, the SHA-256 checksum of each file is listed below, so you can confirm that the file you download is identical to the one used here:

| File | SHA-256 |
| --- | --- |
| `csv_pca.zip` | `fa3e473e13b09bb6d9f915c7f5c58b8405a8e48d22c43f30d43055a8a6c52882` |
| `psam_p06.csv` | `d97eeafd012351d3b4b4c82f799a383e7dd08986504dcbde64aee741505cea43` |

### Documentation
All documentation is on the [PUMS documentation page (press here)](https://www.census.gov/programs-surveys/acs/microdata/documentation.html)

| Document | Used for |
| --- | --- |
| [Data Dictionary (PDF)](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/data_dict/PUMS_Data_Dictionary_2024.pdf) | What each variable is and how it is coded |
| [Variable Changes and Explanations](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/variable_changes/ACS2024_PUMS_Variable_Changes_and_Explanations.pdf) | Whether the variables used changed in 2024 |
| [Top & Bottom Coded Values (CSV)](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/top_coded_values/2024_pums_top_and_bottom_coded_values.csv) | Where income and age are capped, per state |
| [Record Counts (CSV)](https://www2.census.gov/programs-surveys/acs/tech_docs/pums/estimates/pums_record_count_24.csv) | How many records the California person file should contain |

## RUN
To run all
```bash
bash run.sh
```
 
## Output files

| File | Rows | Source | SHA-256 |
| --- | --- | --- | --- |
| `data/samples/PUMS_1000.csv` | 1 000 | ACS PUMS 2024, California | `ab4946b0a6cf10b9797e38267a9487ecab9c2a9a142a389b045d3f3c7083fa6e` |
| `data/samples/PUMS_5000.csv` | 5 000 | ACS PUMS 2024, California | `46aa450dc36af18991995a062df46855c4b88071034470a72423d12d0b822b3f` |
| `data/samples/PUMS_10000.csv` | 10 000 | ACS PUMS 2024, California | `4ed1a1c6c81f7874266eb0dea3939ab8cc2cb20d1b7e971edd6b4b7aad59278c` |
| `data/generated/data.csv` | 1 000 | synthetic, Faker, seed 42 | `5955d065d66a98932b803bb6839335285a072aea994f589183f040892717340a` |
 
These are the files used in the thesis. To check a file, run `shasum -a 256 <file>` and compare with the table.

## Code
All scripts are in `src/` and share their settings through `config.py`; `run.sh` runs them in order to verify the raw file, clean it, draw nested samples of 1000, 5000 and 10000 rows with a fixed seed, generate a uniform synthetic dataset with Faker, and compare the two.

## AI Declaration
AI (Claude, Anthropic) Opus 5 was used (20. September 2026) to find the Python library Faker. All code in `generate_synthetic.py`, `make_samples.py` and `compare_dataset.py` was written by me. Some code in `clean_data.py` and `config.py` was co-written with AI Opus 5.`verify_cleaned.py` and `verify_raw.py` were written by AI Opus 5. 

This README was co-written with AI Opus 5.

## License
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgements
The dataset was generated using [Faker](https://github.com/joke2k/faker) by joke2k and contributors, licensed under the MIT License.