# Data Cleaning & Visualization Project

This project is part of my internship tasks. It demonstrates data preprocessing, cleaning, and visualization using Python.

## Project Overview

The goal of this project is to work on a raw dataset to extract insights through cleaning, processing, and visual storytelling.

### Key Features Implemented:
*   **Data Generation:** A python script generates a realistic raw dataset with common data issues (missing values, outliers, duplicates) to simulate a real-world scenario.
*   **Data Cleaning:** 
    *   Handled duplicate records.
    *   Imputed missing values using statistical methods (median for quantity, mean for age).
    *   Addressed extreme outliers using the Interquartile Range (IQR) method (clipping).
*   **Data Visualization:** Utilized Pandas, Matplotlib, and Seaborn to create visual reports (saved in the `output/` folder).
    *   Distribution histograms.
    *   Categorical bar charts for total sales.
    *   Scatter plots for variable relationships.
    *   Correlation heatmaps.

## Folder Structure
*   `main.py`: The main Python script that executes the entire pipeline (generation -> cleaning -> visualization).
*   `data/`: Contains the generated `raw_dataset.csv` and the processed `cleaned_dataset.csv`.
*   `output/`: Contains the generated visualization dashboards (PNG files).
*   `requirements.txt`: List of Python dependencies.

## How to Run

1. Clone this repository.
2. Install the required libraries:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the main script:
   ```bash
   python main.py
   ```
4. Check the `data/` and `output/` folders for the results.

## Expected Outcome Achieved
Through this code, we demonstrate practical learning of data preprocessing, visualization, and storytelling with data, fulfilling the core requirements of the task.
