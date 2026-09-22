import pandas as pd

from config import RAW_FILE, CLEANED_FILE, ACCESS_COLUMNS, ADULT_AGE, AGE_BOUNDS, INCOME_BOUNDS

reader = pd.read_csv(RAW_FILE, usecols=ACCESS_COLUMNS)


is_adults = reader['AGEP'] >= ADULT_AGE
adults = reader.loc[is_adults].copy()

df = pd.DataFrame()

df['age'] = adults['AGEP'].clip(*AGE_BOUNDS).astype(int)
df['sex'] = (adults['SEX'] == 2).astype(int)
df['educ'] = adults['SCHL'].astype(int)
df['race'] = adults['RAC1P'].astype(int)
df['income'] = adults['PINCP'].clip(*INCOME_BOUNDS).astype(int)
df['married'] = (adults['MAR'] == 1).astype(int)

df.to_csv(CLEANED_FILE, index=False)