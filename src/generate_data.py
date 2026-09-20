from faker import Faker
import pandas as pd

data = Faker()


sex = ['0', '1']
education_lvl = ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16']
race = ['1', '2', '3', '4', '5', '6']
married = ['0', '1']

person = {
    'age': data.random_int(min=18, max=93),
    'sex': data.random_element(elements=sex),
    'educ': data.random_element(elements=education_lvl),
    'race': data.random_element(elements=race),
    'income': data.random_int(min=0, max=420500),
    'married': data.random_element(elements=married)
}

num_rows = 1000
rows = []

for _ in range(num_rows):
    person = {
        'age': data.random_int(min=18, max=93),
        'sex': data.random_element(elements=sex),
        'educ': data.random_element(elements=education_lvl),
        'race': data.random_element(elements=race),
        'income': data.random_int(min=0, max=420500),
        'married': data.random_element(elements=married)
    }
    rows.append(person)

df = pd.DataFrame(rows)
df.to_csv('data.csv', index=False)