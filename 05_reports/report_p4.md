# Practical 4 - Power BI Power Query Cleaning Pipeline

Student ID: 2026CE002
Name: Laiba_mulani
Dataset: dataset_raw.csv

## Problem Statement
The objective of this practical was to import a CSV dataset into Power BI, clean and transform the data using Power Query, create reusable transformations, and prepare the dataset for future analysis.

## Procedure
1. Imported dataset_raw.csv into Power BI Desktop.
2. Opened Power Query Editor and promoted the first row as headers.
3. Verified and corrected data types for important columns.
4. Created a conditional column named "Order Size" based on Sales values.
5. Extracted the Year column from Order Date.
6. Reviewed transformation steps in Power Query.
7. Copied the M code from Advanced Editor into p4_power_query_m_code.txt.
8. Saved the Power BI project as p4_power_query_pipeline.pbix.

## Outputs Created
- p4_power_query_pipeline.pbix
- p4_power_query_m_code.txt
- Cleaned Power Query dataset
- Order Size conditional column
- Year extracted date column

## Observations

### Q1. How is Power Query different from manual Excel cleaning?
Power Query automates data cleaning and records all transformation steps. These steps can be reused whenever new data is imported, making the process faster and more reliable than manual Excel cleaning.

### Q2. Which transformation would save time when new CSV data arrives?
Reusable transformations such as data type correction, conditional column creation, and Year extraction save time because they are automatically applied when the query is refreshed.

## Conclusion
Power Query provides an efficient and repeatable ETL process for cleaning and transforming data. It reduces manual effort and ensures consistency when working with updated datasets.