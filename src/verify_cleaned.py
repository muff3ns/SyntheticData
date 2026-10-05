import pandas as pd

from config import CLEANED_FILE, AGE_BOUNDS, INCOME_BOUNDS, EXPECTED_ADULTS

# load the cleaned dataset written by clean_data.py
df = pd.read_csv(CLEANED_FILE)

# --- row count ---
number_of_rows = len(df)
print(f'rows: {number_of_rows:,}')
if number_of_rows == EXPECTED_ADULTS:
    print('matches the adult count from verify_raw.py')
else:
    print(f'MISMATCH: verify_raw.py counted {EXPECTED_ADULTS:,} adults')

# --- binary columns ---
for column in ['sex', 'married']:
    values = sorted(df[column].unique().tolist())
    if values == [0, 1]:
        print(f'{column}: {values} ok')
    else:
        print(f'{column}: {values} UNEXPECTED, should be [0, 1]')

# --- education codes ---
educ_min = df['educ'].min()
educ_max = df['educ'].max()
if educ_min >= 1 and educ_max <= 24:
    print(f'educ: codes {educ_min} to {educ_max} ok')
else:
    print(f'educ: codes {educ_min} to {educ_max} UNEXPECTED, should be 1 to 24')

# --- age bounds ---
age_low, age_high = AGE_BOUNDS
age_min = df['age'].min()
age_max = df['age'].max()

below_age = df['age'] < age_low
above_age = df['age'] > age_high
age_outside = (below_age | above_age).sum()

print(f'age: min {age_min}, max {age_max}, {age_outside} outside {age_low} to {age_high}')

# --- income bounds ---
income_low, income_high = INCOME_BOUNDS
income_min = df['income'].min()
income_max = df['income'].max()

below_income = df['income'] < income_low
above_income = df['income'] > income_high
income_outside = (below_income | above_income).sum()

print(f'income: min {income_min}, max {income_max}, {income_outside} outside {income_low} to {income_high}')