# Data Cleaning and Preprocessing Summary

## 1. Project Overview

The objective of this project is to clean and preprocess the Netflix Movies and TV Shows dataset using Python and Pandas.

The cleaning process focuses on handling missing values, correcting inconsistent data, removing duplicates, and standardizing formats.

## 2. Dataset Information

- Dataset: Netflix Movies and TV Shows
- Original records: 8,807
- Number of columns: 12
- Tools used: Python, Pandas

## 3. Data Cleaning Steps

1. **Handled missing values:** Replaced missing values in director, cast, country, rating, and duration columns with "Unknown".
2. **Corrected misplaced values:** Moved three duration values incorrectly stored in the rating column to the duration column.
3. **Standardized dates:** Converted the date_added column into datetime format.
4. **Standardized text:** Removed unnecessary spaces and standardized the type column.
5. **Cleaned column names:** Standardized column headers.
6. **Removed duplicates:** Checked for and removed duplicate records.

## 4. Final Results

- Original dataset: 8,807 rows and 12 columns.
- Cleaned dataset: 8,807 rows and 12 columns.
- Duplicate records remaining: 0.
- Missing values remaining: 10, all in date_added.
- Incorrect duration values remaining in rating: 0.

The 10 missing dates were retained because their actual values were unavailable.

## 5. Output

The cleaned dataset was saved as:

`dataset/cleaned/netflix_cleaned.csv`

## 6. Conclusion

The Netflix dataset was successfully cleaned using Python and Pandas. Missing values were handled, misplaced values were corrected, text formats were standardized, and duplicate records were removed. The cleaned dataset is now ready for further analysis.
