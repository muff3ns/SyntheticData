import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

data = ROOT / 'data' / 'PUMS.csv'

for n in [1000, 5000, 10000]:
    df = pd.read_csv(data, nrows=n)
    df.to_csv(ROOT / 'data' / f'PUMS_{n}.csv', index=False)