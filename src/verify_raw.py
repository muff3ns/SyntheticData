import pandas as pd

from config import (RAW_FILE, ACCESS_COLUMNS, CATEGORICAL_COLUMNS, EXPECTED_RECORDS, ADULT_AGE, AGE_BOUNDS, INCOME_BOUNDS)

raw = pd.read_csv(RAW_FILE, usecols=ACCESS_COLUMNS)

# --- record count ---
print('--- record count ---')
print(f'records in file: {len(raw):,}')

if EXPECTED_RECORDS is None:
    print('compare with the Census Record Counts file')
elif len(raw) == EXPECTED_RECORDS:
    print('matches the Census record count')
else:
    print(f'MISMATCH: Census reports {EXPECTED_RECORDS:,}')

adults = raw[raw['AGEP'] >= ADULT_AGE]
print(f'adults aged {ADULT_AGE} and over: {len(adults):,}')

print(f'adults with missing income: {adults["PINCP"].isna().sum()}')

print()
print('--- codes present (check each against the Data Dictionary) ---')
for col in CATEGORICAL_COLUMNS:
    print(f'{col}: {sorted(adults[col].unique().tolist())}')

print()
print('--- ranges and clipping ---')
for col, (lo, hi) in {'AGEP': AGE_BOUNDS, 'PINCP': INCOME_BOUNDS}.items():
    below = (adults[col] < lo).sum()
    above = (adults[col] > hi).sum()
    share = (below + above) / len(adults)
    print(f'{col}: min {adults[col].min()}, max {adults[col].max()}')
    print(f'  {below:,} below {lo}, {above:,} above {hi}, '
          f'{share:.2%} of adults would be clipped')
