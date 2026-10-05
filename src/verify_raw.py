import pandas as pd

from config import (RAW_FILE, ACCESS_COLUMNS, CATEGORICAL_COLUMNS, EXPECTED_RECORDS, ADULT_AGE, AGE_BOUNDS, INCOME_BOUNDS)

# load only the columns that are used, the raw file is large
raw = pd.read_csv(RAW_FILE, usecols=ACCESS_COLUMNS)

# --- record count ---
print('--- record count ---')

number_of_records = len(raw)
print(f'records in file: {number_of_records:,}')

if EXPECTED_RECORDS is None:
    print('compare with the Census Record Counts file')
elif number_of_records == EXPECTED_RECORDS:
    print('matches the Census record count')
else:
    print(f'MISMATCH: Census reports {EXPECTED_RECORDS:,}')

# keep only adults, the same filter as in clean_data.py
is_adult = raw['AGEP'] >= ADULT_AGE
adults = raw[is_adult]

number_of_adults = len(adults)
print(f'adults aged {ADULT_AGE} and over: {number_of_adults:,}')

missing_income = adults['PINCP'].isna().sum()
print(f'adults with missing income: {missing_income}')

# --- codes present ---
print()
print('--- codes present (check each against the Data Dictionary) ---')

for column in CATEGORICAL_COLUMNS:
    codes = adults[column].unique().tolist()
    codes = sorted(codes)
    print(f'{column}: {codes}')

# --- ranges and clipping ---
print()
print('--- ranges and clipping ---')

# age
age_low, age_high = AGE_BOUNDS
age_min = adults['AGEP'].min()
age_max = adults['AGEP'].max()

age_below = (adults['AGEP'] < age_low).sum()
age_above = (adults['AGEP'] > age_high).sum()
age_share = (age_below + age_above) / number_of_adults

print(f'AGEP: min {age_min}, max {age_max}')
print(f'  {age_below:,} below {age_low}, {age_above:,} above {age_high}, '
      f'{age_share:.2%} of adults would be clipped')

# income
income_low, income_high = INCOME_BOUNDS
income_min = adults['PINCP'].min()
income_max = adults['PINCP'].max()

income_below = (adults['PINCP'] < income_low).sum()
income_above = (adults['PINCP'] > income_high).sum()
income_share = (income_below + income_above) / number_of_adults

print(f'PINCP: min {income_min}, max {income_max}')
print(f'  {income_below:,} below {income_low}, {income_above:,} above {income_high}, '
      f'{income_share:.2%} of adults would be clipped')

total_income = adults['PINCP'].clip(lower=0).sum()
clipped_income = adults['PINCP'].clip(lower=0, upper=income_high).sum()
print(f'income removed by clipping: {1 - clipped_income / total_income:.2%} of total income')