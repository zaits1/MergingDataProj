import pandas as pd
import random
import pycountry


#adjusting the names accordingly to their official ISO country codes

country_name_mapping = {
    "Russia": "Russian Federation",
    "Turkey": "Türkiye",
    "Ivory Coast": "Côte d'Ivoire",
    "DR Congo": "Congo, The Democratic Republic of the",
    "Democratic Republic of the Congo": "Congo, The Democratic Republic of the",
    "Palestine": "Palestine, State of",
    "Palestinian territories": "Palestine, State of",
    "Reunion": "Réunion",
    "Macau": "Macao",
    "Brunei": "Brunei Darussalam",
    "Cape Verde": "Cabo Verde",
    "Curacao": "Curaçao",
    "Micronesia": "Micronesia, Federated States of",
    "United States Virgin Islands": "Virgin Islands, U.S.",
    "U.S. Virgin Islands": "Virgin Islands, U.S.",
    "Sint Maarten": "Sint Maarten (Dutch part)",
    "Saint Martin": "Saint Martin (French part)",
    "Saint Barthelemy": "Saint Barthélemy",
    "Falkland Islands": "Falkland Islands (Malvinas)",
    "Vatican City": "Holy See",
    "Bosnia-Herzegovina": "Bosnia and Herzegovina",
    "St. Lucia": "Saint Lucia",
    "St. Vincent and the Grenadines": "Saint Vincent and the Grenadines",
    "Kosovo": "XK",  # ISO 3166-1 alpha-2 user-assigned code
    "Channel Islands": "GG",  # Guernsey as representative
}


#gets country name and converts into country code(ISO 2) or converts ISO 3 to ISO 2
def get_country_code(country_name):
    """Return alpha-2 ISO code, handling tricky names and alpha-3 codes."""
    # Map tricky names first
    mapped_name = country_name_mapping.get(country_name, country_name)

    # If mapped_name is already an alpha-2 code
    if len(mapped_name) == 2 and mapped_name.isalpha():
        return mapped_name.upper()

    # Try pycountry lookup
    try:
        return pycountry.countries.lookup(mapped_name).alpha_2
    except LookupError:
        # Check if it's alpha-3 code
        if len(mapped_name) == 3 and mapped_name.isalpha():
            try:
                return pycountry.countries.get(alpha_3=mapped_name.upper()).alpha_2
            except AttributeError:
                pass
        print(f"Country not found in ISO codes: {country_name}")
        return None


file_path = r"C:\Users\Oren\Documents\AI project Tomer\social-media-users-by-country-2025.csv"  # adjust path if needed
df = pd.read_csv(file_path)

# Build dictionary
social_media_users_by_country = {}
for _, row in df.iterrows():
    code = get_country_code(row["country"])
    if code:
        country_and_social_media_percentage = [
            f"SocialMediaUsers_Percentage: {row['SocialMediaUsers_PctOfPop'] * 100:.2f}"
        ]
        social_media_users_by_country[code] = (country_and_social_media_percentage, random.randint(1, 100))

print(social_media_users_by_country)

print("\n--------------------------------------------------------------------\n")

file_path = r"C:\Users\Oren\Documents\AI project Tomer\Religious Composition 2020 (percentages).csv"  # adjust path if needed
df = pd.read_csv(file_path)

# Build dictionary
religious_people_by_country = {}
for _, row in df.iterrows():
    code = get_country_code(row["Country"])
    if code:
        features = [row["Country"]] + row.drop("Country").tolist()
        religious_people_by_country[code] = ([features], random.randint(1, 100))

print(religious_people_by_country)


print("\n--------------------------------------------------------------------------------------------------\n")

# Merge dictionaries
def merge_country_dictionaries(social_dict, religious_dict):
    """
    Merge two dictionaries of country data by ISO alpha-2 code.
    - Combines feature lists for countries present in both dictionaries.
    - Keeps the random integer value from the social media dictionary.
    - Prints countries missing in either dataset with name and code.
    """
    merged_country_data = {}
    all_codes = set(social_dict.keys()) | set(religious_dict.keys())

    for code in all_codes:
        in_social = code in social_dict
        in_religious = code in religious_dict

        if in_social and in_religious:
            # Merge the lists of features
            features1, value1 = social_dict[code]
            features2, value2 = religious_dict[code]
            merged_features = features1 + features2[0]  # features2 is wrapped in a list
            merged_country_data[code] = (merged_features, value1)  # keep value from social_dict
        else:
            if not in_social:
                country_name = religious_dict[code][0][0]  # first element is country name
                print(f"Missing in social media dataset: {country_name} ({code})")
                #merged_country_data[code] = religious_dict[code]
            if not in_religious:
                country_name = social_dict[code][0][0]  # first element is country name
                print(f"Missing in religious dataset: {country_name} ({code})")
                #merged_country_data[code] = social_dict[code]

    return merged_country_data

# Example usage:
merged_country_data = merge_country_dictionaries(social_media_users_by_country,
                                                 religious_people_by_country)

print("\nMerged dictionary:")
print(merged_country_data)
