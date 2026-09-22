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
Public Use Microdata Sample (PUMS) is an open set of sensitive data from The United States Census Bureau. The dataset used in this repo was gathered from [American Community Survey 1-Year Public Use Microdata Sample (PUMS), 2024](https://www.census.gov/programs-surveys/acs/microdata/access.html). This is person-level records from the California person file (`csv_pca.zip`) on the Census Bureau FTP site: variables AGEP, SEX, SCHL, RAC1P, PINCP, MAR, unweighted and can be downloaded from [here](https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/) file date: 2025-12-04 07:00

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

## Code
All scripts are in `src/` and read their paths and settings from `config.py`.

| File | What it does |
| --- | --- |
| `config.py` | Holds the shared settings: data folder paths, the PUMS columns used, the adult age cutoff, age and income bounds, sample sizes and the random seed. |
| `verify_raw.py` | Checks the raw PUMS file against the Census record count, prints the codes present in each categorical column, and reports how many values would be clipped. |
| `verify_cleaned.py` | Checks the cleaned file: counts the rows and confirms that no age or income value lies outside the bounds after clipping. |
| `clean_data.py` | Filters the raw PUMS file to adults, recodes the columns to `age`, `sex`, `educ`, `race`, `income` and `married`, clips age and income to the bounds, and writes `data/processed/PUMS.csv`. |
| `make_samples.py` | Shuffles the cleaned dataset with a fixed seed and writes samples of 1000, 5000 and 10000 rows to `data/samples/`, so each smaller sample is contained in each larger one. |
| `generate_synthetic.py` | Generates a fully synthetic dataset of 1000 rows with Faker, using the same columns, codes and bounds as the cleaned PUMS data, and writes `data/generated/data.csv`. Values are drawn uniformly, so the distribution differs from the real data. |
| `compare_dataset.py` | Compares the cleaned and the synthetic data: the share of each education code, and summary statistics for income. |

## AI Declaration
AI (Claude, Anthropic) Opus 5 was used (20. September 2026) to find the Python library Faker. All code in `generate_synthetic.py`, `make_samples.py` and `compare_dataset.py` was written by me. Some code in `clean_data.py` and `config.py` was co-written with AI Opus 5.`verify_cleaned.py` and `verify_raw.py` were written by AI Opus 5. 

This README was co-written with AI Opus 5.

## License
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgements
The dataset was generated using [Faker](https://github.com/joke2k/faker) by joke2k and contributors, licensed under the MIT License.