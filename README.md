# Generating Synthetic Data based on PUMS metadata and Splitting PUMS data
Using python 3.12.0

## Data from PUMS
Public Use Microdata Sample (PUMS) is a open set of sensitive data from The United States Census Bureau. The dataset used in this repo was gathered from [American Community Survey 1-Year Public Use Microdata Sample (PUMS), 2024](https://www.census.gov/programs-surveys/acs/microdata/access.html). This is person-level records from the California person file (`csv_pca.zip`) on the Census Bureau FTP site: variables AGEP, SEX, SCHL, RAC1P, PINCP, MAR, unweighted and can be downloaded from [here](https://www2.census.gov/programs-surveys/acs/data/pums/2024/1-Year/)

### Data
The raw data is not included in this repository. It contains individual-level records, and the source may later withdraw or replace it for privacy reasons. Instead, the SHA-256 checksum of each file is listed below, so you can confirm that the file you download is identical to the one used here:

| File | SHA-256 |
| --- | --- |
| `csv_pca.zip` | `fa3e473e13b09bb6d9f915c7f5c58b8405a8e48d22c43f30d43055a8a6c52882` |
| `psam_p06.csv` | `d97eeafd012351d3b4b4c82f799a383e7dd08986504dcbde64aee741505cea43` |




## AI Declaration
AI (Claude, Anthropic) Opus 5 was used (september 20.2026) to find the Python library Faker. All code in `generate_data.py`, `extract_rows.py` were written by me, some code in `clean_data.py` was co written with AI Opus 5. 

## License
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgements
The dataset was generated using [Faker](https://github.com/joke2k/faker) by joke2k and contributors, licensed under the MIT License.