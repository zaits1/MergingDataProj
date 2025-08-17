import pandas as pd
import random
import json

# Load CSV
file_path = r"C:\Users\Oren\Documents\AI project Tomer\social-media-users-by-country-2025.csv"  # adjust path if needed
df = pd.read_csv(file_path)

# Build dictionary
country_dict = {
    row["country"]: ([row["SocialMediaUsers_PctOfPop"] * 100], random.randint(1, 100))
    for _, row in df.iterrows()
}
print(country_dict)