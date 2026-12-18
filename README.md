# Data Cleaning and Visualization

## Project Overview

This project focuses on cleaning, analyzing, and visualizing the Student Performance Dataset using Python.

The main purpose is to understand student academic performance in Mathematics, Reading, and Writing.

## Objectives

- Load and understand the dataset.
- Identify missing values and duplicate records.
- Perform statistical analysis.
- Detect outliers using the IQR method.
- Analyze gender-wise student performance.
- Compare test preparation groups.
- Create graphs and visualizations.
- Export the cleaned dataset.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Visual Studio Code

## Dataset Information

- Dataset: Student Performance Dataset
- Total Records: 1000
- Total Columns: 8
- Numerical Columns: 3
- Categorical Columns: 5

## Project Structure

```text
DATA-CLEANING-VISUALIZATION/
│
├── data/
│   └── StudentsPerformance.csv
│
├── notebooks/
├── outputs/
│   ├── average_scores.png
│   ├── marks_distribution.png
│   ├── gender_performance.png
│   ├── test_preparation.png
│   └── cleaned_students_performance.csv
│
├── reports/
│   └── project_report.md
│
├── src/
├── main.py
├── README.md
└── requirements.txt
```

## Data Cleaning

- Checked missing values.
- Checked duplicate records.
- Detected outliers using the IQR method.
- Saved the cleaned dataset.

## Data Analysis

Analyzed average scores, minimum scores, maximum scores, gender-wise performance, and test preparation results.

## Visualizations

### 1. Average Student Scores
![Average Scores](outputs/average_scores.png)

### 2. Marks Distribution
![Marks Distribution](outputs/marks_distribution.png)

### 3. Gender-wise Student Performance
![Gender Performance](outputs/gender_performance.png)

### 4. Test Preparation Analysis
![Test Preparation](outputs/test_preparation.png)

## How to Run the Project

### 1. Install Required Libraries

```bash
pip install -r requirements.txt
```

### 2. Run the Python Program

```bash
python main.py
```

## Output

The project generates visualization images and a cleaned CSV dataset inside the outputs folder.

## Conclusion

This project provides practical experience in data cleaning, statistical analysis, outlier detection, and data visualization using Python.

**Project Status: Completed**