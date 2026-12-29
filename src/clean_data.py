
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# 1. Define file paths
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_FILE = BASE_DIR / "dataset" / "raw" / "netflix_titles.csv"
OUTPUT_FILE = BASE_DIR / "dataset" / "cleaned" / "netflix_cleaned.csv"


# --------------------------------------------------
# 2. Load the original dataset
# --------------------------------------------------

df = pd.read_csv(INPUT_FILE)

print("========== ORIGINAL DATASET ==========")
print("Dataset shape:", df.shape)

print("\nColumn names:")
print(df.columns.tolist())

print("\nData types:")
print(df.dtypes)

print("\nMissing values:")
print(df.isnull().sum())

print("\nTotal missing values:", df.isnull().sum().sum())

print("\nDuplicate rows:", df.duplicated().sum())


# --------------------------------------------------
# 3. Create a copy for cleaning
# --------------------------------------------------

cleaned_df = df.copy()


# --------------------------------------------------
# 4. Clean column headers
# --------------------------------------------------

cleaned_df.columns = (
    cleaned_df.columns
    .str.strip()
    .str.lower()
    .str.replace(" ", "_")
)


# --------------------------------------------------
# 5. Correct misplaced duration values
# --------------------------------------------------

# Some duration values are incorrectly stored in rating.
# Example: 74 min, 84 min, 66 min.

duration_mask = cleaned_df["rating"].astype("string").str.contains(
    r"\bmin\b",
    case=False,
    na=False
)

cleaned_df.loc[duration_mask, "duration"] = (
    cleaned_df.loc[duration_mask, "rating"]
)

cleaned_df.loc[duration_mask, "rating"] = pd.NA


# --------------------------------------------------
# 6. Handle missing values
# --------------------------------------------------

text_columns = [
    "director",
    "cast",
    "country",
    "rating",
    "duration"
]

for column in text_columns:
    cleaned_df[column] = cleaned_df[column].fillna("Unknown")


# --------------------------------------------------
# 7. Convert date_added into datetime format
# --------------------------------------------------

# Use original date values to avoid accidentally
# converting already modified values.

cleaned_df["date_added"] = pd.to_datetime(
    df["date_added"].astype("string").str.strip(),
    format="%B %d, %Y",
    errors="coerce"
)


# --------------------------------------------------
# 8. Remove extra spaces from text columns
# --------------------------------------------------

text_columns = [
    "type",
    "title",
    "director",
    "cast",
    "country",
    "rating",
    "duration",
    "listed_in",
    "description"
]

for column in text_columns:
    cleaned_df[column] = (
        cleaned_df[column]
        .astype("string")
        .str.strip()
    )


# --------------------------------------------------
# 9. Standardize text formats
# --------------------------------------------------

cleaned_df["type"] = cleaned_df["type"].str.title()


# --------------------------------------------------
# 10. Remove duplicate records
# --------------------------------------------------

cleaned_df = cleaned_df.drop_duplicates()


# --------------------------------------------------
# 11. Validate the cleaned dataset
# --------------------------------------------------

print("\n========== CLEANING RESULTS ==========")

print("\nOriginal dataset shape:", df.shape)
print("Cleaned dataset shape:", cleaned_df.shape)

print("\nMissing values after cleaning:")
print(cleaned_df.isnull().sum())

print("\nTotal missing values after cleaning:")
print(cleaned_df.isnull().sum().sum())

print("\nDuplicate rows after cleaning:")
print(cleaned_df.duplicated().sum())

print("\nDate conversion check:")
print("Original missing dates:", df["date_added"].isnull().sum())
print("Cleaned missing dates:", cleaned_df["date_added"].isnull().sum())

print("\nDuration-like values remaining in rating:")
print(
    cleaned_df["rating"]
    .astype("string")
    .str.contains(r"\bmin\b", case=False, na=False)
    .sum()
)


# --------------------------------------------------
# 12. Save the cleaned dataset
# --------------------------------------------------

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

cleaned_df.to_csv(OUTPUT_FILE, index=False)

print("\n========== FILE SAVED ==========")
print("Cleaned dataset saved successfully!")
print("Location:", OUTPUT_FILE)
