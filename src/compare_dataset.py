import pandas as pd
from config import CLEANED_FILE, GENERATED_FILE

real = pd.read_csv(CLEANED_FILE)
fake = pd.read_csv(GENERATED_FILE)

print('--- educ: share of rows per code ---')
print('real (PUMS, cleaned):')
print(real['educ'].value_counts(normalize=True).sort_index().round(3).to_string())
print('synthetic:')
print(fake['educ'].value_counts(normalize=True).sort_index().round(3).to_string())

print()
print('--- income ---')
print('real (PUMS, cleaned):')
print(real['income'].describe().round(0).to_string())
print('synthetic:')
print(fake['income'].describe().round(0).to_string())