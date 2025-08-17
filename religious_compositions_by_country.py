import pandas as pd
import random

# Load CSV
file_path = r"C:\Users\Oren\Documents\AI project Tomer\Religious Composition 2020 (percentages).csv"  # adjust path if needed
df = pd.read_csv(file_path)

# Build dictionary
country_dict = {
    row["Country"]: (row.drop("Country").tolist(), random.randint(1, 100))
    for _, row in df.iterrows()
}
print(country_dict)