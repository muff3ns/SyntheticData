import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

raw_file = ROOT / 'data' / 'psam_p06.csv'
age_bounds = (0, 100)
income_bounds = (0, 500_000)

access_columns = ['AGEP', 'SEX', 'SCHL', 'RAC1P', 'PINCP', 'MAR']

reader = pd.read_csv(raw_file, usecols=access_columns)


is_adults = reader['AGEP'] >= 18 #the age needs to start from 18
adults = reader.loc[is_adults].copy()

df = pd.DataFrame()

df['age'] = adults['AGEP'].clip(*age_bounds).astype(int)
df['sex'] = (adults['SEX'] == 2).astype(int)
df['educ'] = adults['SCHL'].astype(int)
df['race'] = adults['RAC1P'].astype(int)
df['income'] = adults['PINCP'].clip(*income_bounds).astype(int)
df['married'] = (adults['MAR'] == 1).astype(int)

df.to_csv(ROOT / 'data' / 'PUMS.csv', index=False)
