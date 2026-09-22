from faker import Faker
import pandas as pd

from config import GENERATED_FILE, SEED

Faker.seed(SEED)
data = Faker()


sex = ['0', '1']
education_lvl = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17', '18', '19', '20', '21', '22', '23', '24']
race = ['1', '2', '3', '4', '5', '6', '7', '8', '9']
married = ['0', '1']

num_rows = 1000
rows = []

for _ in range(num_rows):
    person = {
        'age': data.random_int(min=18, max=100),
        'sex': data.random_element(elements=sex),
        'educ': data.random_element(elements=education_lvl),
        'race': data.random_element(elements=race),
        'income': data.random_int(min=0, max=500000),
        'married': data.random_element(elements=married)
    }
    rows.append(person)

df = pd.DataFrame(rows)
df.to_csv(GENERATED_FILE, index=False)