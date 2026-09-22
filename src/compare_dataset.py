import pandas as pd
from config import CLEANED_FILE, GENERATED_FILE

real = pd.read_csv(CLEANED_FILE)
fake = pd.read_csv(GENERATED_FILE)

print(real['educ'].value_counts(normalize=True).sort_index())
print(fake['educ'].value_counts(normalize=True).sort_index())

print(real['income'].describe())
print(fake['income'].describe())