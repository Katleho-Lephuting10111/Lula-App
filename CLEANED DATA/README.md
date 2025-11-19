# Data Cleaning Scripts

## Requirements

Install required Python packages:

```bash
pip install pandas numpy
```

## Running the Cleaning Script

Execute the data cleaning script:

```bash
python CLEANED DATA\file.ipynb
```

This will:
1. Load the raw CSV data from "C:\Users\User\OneDrive\Desktop\ebay_mens_perfume (1).csv"
2. Clean and standardize all fields
3. Remove duplicates
4. Generate analytics
5. Save cleaned data to "C:\Users\User\OneDrive\Desktop\ebay_mens_perfume_cleaned.csv"

## Cleaning Operations

The script performs:
- Brand name standardization
- Price normalization
- Type/category classification
- Availability and sold count extraction
- Location data cleaning and state extraction
- Date parsing
- Size extraction from titles
- Price per ounce calculation
- Duplicate removal
