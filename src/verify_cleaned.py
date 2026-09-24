import pandas as pd

from config import CLEANED_FILE, AGE_BOUNDS, INCOME_BOUNDS

# load the cleaned dataset written by clean_data.py
df = pd.read_csv(CLEANED_FILE)

# --- row count ---
number_of_rows = len(df)
print(f'rows: {number_of_rows:,}')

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
