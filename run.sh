#!/usr/bin/env bash

set -e  # stop at the first failure, so a broken step does not cascade

rm -rf data/processed data/samples data/generated data/verification.txt
mkdir -p data/processed data/samples data/generated

python src/verify_raw.py | tee data/verification_raw.txt
python src/clean_data.py
python src/verify_cleaned.py | tee data/verification_cleaned.txt
python src/make_samples.py
python src/generate_synthetic.py
python src/compare_dataset.py

echo "done"