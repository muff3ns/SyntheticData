# Generating Synthetic Data based on PUMS metadata and Splitting PUMS data
Using python 3.12.0

## Data from PUMS
Public Use Microdata Sample (PUMS) is a open set of sensitive data from The United States Census Bureau. The dataset used in this repo was gathered from [American Community Survey 1-Year Public Use Microdata Sample (PUMS), 2022](https://www.census.gov/programs-surveys/acs/microdata/access.html). This is person-level records from the California person file (`csv_pca.zip`) on the Census Bureau FTP site: variables AGEP, SEX, SCHL, RAC1P, PINCP, MAR, unweighted and can be downloaded from [here](https://www2.census.gov/programs-surveys/acs/data/pums/2022/1-Year/)

### Data
The raw data is not included in this repository. It contains individual-level records, and the source may later withdraw or replace it for privacy reasons. Instead, the SHA-256 checksum of each file is listed below, so you can confirm that the file you download is identical to the one used here:

| File | SHA-256 |
| --- | --- |
| `csv_pca.zip` | `d0dbb64b69c778af0ee9e24eec259c1609f923a747b3bddc7d64c40a104c7f90` |
| `psam_p06.csv` | `79e1693986ea578c79403a0849b2e5e13fdb0ceb210d6312fefd970bd01f32e6` |




## AI Declaration
AI (Claude, Anthropic) Opus 5 was used (september 20.2026) to find the Python library Faker. All code in `generate_data.py`, `extract_rows.py` was written by me, some code in `clean_data.py` was co written with AI Opus 5. 

## License
This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Acknowledgements
The dataset was generated using [Faker](https://github.com/joke2k/faker) by joke2k and contributors, licensed under the MIT License.