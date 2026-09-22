import pandas as pd

from config import CLEANED_FILE, AGE_BOUNDS, INCOME_BOUNDS

df = pd.read_csv(CLEANED_FILE)
print(f'rows: {len(df):,}')

for col, (lo, hi) in {'age': AGE_BOUNDS, 'income': INCOME_BOUNDS}.items():
    outside = ((df[col] < lo) | (df[col] > hi)).sum()
    print(f'{col}: min {df[col].min()}, max {df[col].max()}, {outside} outside {lo} to {hi}')