from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'data'

RAW_DIR = DATA_DIR / 'raw'              # original PUMS files
GENERATED_DIR = DATA_DIR / 'generated'  # output from generate_synthetic.py
PROCESSED_DIR = DATA_DIR / 'processed'  # output from clean_data.py
SAMPLES_DIR = DATA_DIR / 'samples'      # output from make_samples.py

RAW_FILE = RAW_DIR / 'psam_p06.csv'
CLEANED_FILE = PROCESSED_DIR / 'PUMS.csv'
GENERATED_FILE = GENERATED_DIR / 'data.csv'

# from the Census Record Counts CSV, California person file
EXPECTED_RECORDS = 393725
EXPECTED_ADULTS = 322055 

ACCESS_COLUMNS = ['AGEP', 'SEX', 'SCHL', 'RAC1P', 'PINCP', 'MAR']
CATEGORICAL_COLUMNS = ['SEX', 'SCHL', 'RAC1P', 'MAR']

ADULT_AGE = 18  # the age needs to start from 18
AGE_BOUNDS = (0, 100)
INCOME_BOUNDS = (0, 500000)

SAMPLE_SIZES = [1000, 5000, 10000]

SEED = 42