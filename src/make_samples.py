import pandas as pd

from config import CLEANED_FILE, SAMPLES_DIR, SAMPLE_SIZES, SEED

df = pd.read_csv(CLEANED_FILE)

shuffled = df.sample(frac=1, random_state=SEED).reset_index(drop=True)
for n in SAMPLE_SIZES:
    shuffled.head(n).to_csv(SAMPLES_DIR / f'PUMS_{n}.csv', index=False)
