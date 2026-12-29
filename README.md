# Netflix Data Cleaning and Preprocessing

## Project Overview

This project focuses on cleaning and preprocessing the Netflix Movies and TV Shows dataset using Python and Pandas.

The main goal is to improve data quality by handling missing values, correcting inconsistent data, removing duplicates, and standardizing formats.

## Tools and Technologies

- Python
- Pandas
- NumPy
- Visual Studio Code
- Git and GitHub

## Dataset

Netflix Movies and TV Shows dataset.

The dataset contains 8,807 records and 12 columns, including movie titles, directors, cast, country, release year, ratings, and duration.

## Project Structure

```text
data-cleaning-preprocessing/
│
├── dataset/
│   ├── raw/
│   │   └── netflix_titles.csv
│   └── cleaned/
│       └── netflix_cleaned.csv
│
├── notebooks/
│
├── src/
│   └── clean_data.py
│
├── reports/
│   └── cleaning_summary.md
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Data Cleaning Steps

1. Loaded the raw Netflix dataset using Pandas.
2. Checked missing values and duplicate records.
3. Replaced missing text values with "Unknown".
4. Corrected three misplaced duration values in the rating column.
5. Converted the date_added column into datetime format.
6. Removed unnecessary spaces from text columns.
7. Standardized text formats and column names.
8. Removed duplicate records.
9. Validated the cleaned dataset.
10. Exported the cleaned dataset as a CSV file.

## Final Results

| Description | Result |
|---|---:|
| Original records | 8,807 |
| Cleaned records | 8,807 |
| Columns | 12 |
| Duplicate records | 0 |
| Remaining missing values | 10 |

The remaining 10 missing values are in the date_added column because the original dates were unavailable.

## How to Run the Project

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd data-cleaning-preprocessing
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the cleaning script

```bash
python src/clean_data.py
```

## Conclusion

The Netflix dataset was successfully cleaned and preprocessed using Python and Pandas. The cleaned dataset is ready for further data analysis and visualization.
