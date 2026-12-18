# DATA CLEANING AND VISUALIZATION

## 1. Project Introduction

Data Cleaning and Visualization is an important process in Data Science. It helps to identify errors, understand datasets, analyze information, and present results through graphs and charts.

In this project, we use the Student Performance Dataset to analyze students' marks in Mathematics, Reading, and Writing.

Python libraries such as Pandas, NumPy, Matplotlib, and Seaborn are useful for data analysis and visualization.

## 2. Project Objectives

- To load and understand the student performance dataset.
- To identify missing values and duplicate records.
- To perform statistical analysis.
- To detect outliers in student marks.
- To analyze student performance based on gender.
- To compare students who completed test preparation courses with those who did not.
- To create meaningful graphs and visualizations.
- To save the cleaned dataset for future analysis.

## 3. Tools and Technologies

- Programming Language: Python
- IDE: Visual Studio Code
- Libraries: Pandas, NumPy, Matplotlib, Seaborn
- Dataset: Student Performance Dataset
## 4. Dataset Description

The Student Performance Dataset contains information about 1000 students with 8 columns.

### Dataset Details

| Description | Details |
|---|---|
| Dataset Name | Student Performance Dataset |
| Total Records | 1000 |
| Total Columns | 8 |
| Numerical Columns | 3 |
| Categorical Columns | 5 |

### Dataset Attributes

1. Gender – Student's gender.
2. Race/Ethnicity – Student's group category.
3. Parental Level of Education – Parent's education qualification.
4. Lunch – Type of lunch received by the student.
5. Test Preparation Course – Course completion status.
6. Math Score – Mathematics examination marks.
7. Reading Score – Reading examination marks.
8. Writing Score – Writing examination marks.

### Dataset Information

The dataset contains five categorical columns and three numerical columns. The three numerical columns are used to analyze student academic performance.
## 5. Data Cleaning Process

Data cleaning is the process of identifying and handling incorrect, missing, or duplicate data.

The following steps were performed in this project.

### 5.1 Loading Dataset

The dataset was loaded using the Pandas library with the `read_csv()` function.

### 5.2 Checking Missing Values

The `isnull().sum()` function was used to identify missing values in each column.

Result: No missing values were found in the dataset.

### 5.3 Checking Duplicate Records

The `duplicated().sum()` function was used to identify duplicate rows.

Result: No duplicate records were found.

### 5.4 Outlier Detection

The Interquartile Range (IQR) method was used to identify outliers in numerical columns.

| Subject | Number of Outliers |
|---|---:|
| Mathematics | 8 |
| Reading | 6 |
| Writing | 5 |

Outliers were identified but not removed because they may represent genuine student scores.

### 5.5 Saving Cleaned Dataset

The cleaned dataset was saved as `cleaned_students_performance.csv` using the `to_csv()` function.

Final Dataset Shape: 1000 rows and 8 columns.
## 6. Statistical Analysis

Statistical analysis was performed to understand the overall performance of students in Mathematics, Reading, and Writing.

### 6.1 Average Scores

| Subject | Average Marks |
|---|---:|
| Mathematics | 66.09 |
| Reading | 69.17 |
| Writing | 68.05 |

### 6.2 Minimum and Maximum Scores

| Subject | Minimum | Maximum |
|---|---:|---:|
| Mathematics | 0 | 100 |
| Reading | 17 | 100 |
| Writing | 10 | 100 |

### 6.3 Analysis Observations

1. Reading has the highest average score of 69.17.
2. Mathematics has the lowest average score of 66.09.
3. All three subjects have a maximum score of 100.
4. The average scores show that students performed slightly better in Reading compared to the other subjects.

The `describe()` function from Pandas was used to calculate count, mean, standard deviation, minimum, maximum, and quartile values.
## 7. Data Visualization and Observations

Data visualization was performed using Matplotlib and Pandas to understand student performance through graphical representations.

### 7.1 Average Student Scores – Bar Chart

A bar chart was created to compare the average marks of Mathematics, Reading, and Writing.

**Observation:** Reading has the highest average score, followed by Writing and Mathematics.

### 7.2 Marks Distribution – Histogram

A histogram was created to understand how student marks are distributed across the three subjects.

**Observation:** The histogram helps identify the frequency of students across different mark ranges.

### 7.3 Gender-wise Student Performance

A bar chart was created to compare the average marks of male and female students.

**Observations:**
- Male students have a higher average in Mathematics.
- Female students have higher averages in Reading and Writing.

### 7.4 Test Preparation Analysis

A bar chart was created to compare students who completed the test preparation course with those who did not.

**Observation:** Students who completed the preparation course have higher average marks across the three subjects in this dataset.

### 7.5 Visualization Tools

- Matplotlib – Used to create graphs and charts.
- Pandas – Used to calculate average marks and group data for comparison.
## 8. Conclusion

The Data Cleaning and Visualization project was successfully completed using Python.

The Student Performance Dataset containing 1000 records and 8 columns was analyzed.

Missing values and duplicate records were checked. No missing values or duplicate records were found. Outliers were identified using the IQR method and retained for analysis.

Statistical analysis and different visualizations were performed to understand student performance in Mathematics, Reading, and Writing.

The project helped identify differences in average marks based on gender and test preparation course completion.

Through this project, practical knowledge of Python, Pandas, NumPy, Matplotlib, and data analysis techniques was gained.

## 9. Future Enhancement

- Develop an interactive student performance dashboard.
- Add more student performance datasets.
- Include additional data analysis techniques.
- Generate automated performance reports.

---

**Project Status: Successfully Completed**
## 10. Project Folder Structure

The project files are organized into different folders to maintain a clear and structured workflow.

```text
DATA-CLEANING-VISUALIZATION/
│
├── data/
│   └── StudentsPerformance.csv
│
├── notebooks/
│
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
│
├── main.py
│
└── requirements.txt
```

### Folder Description

- **data:** Contains the original student performance dataset.
- **notebooks:** Used for additional analysis and experimentation.
- **outputs:** Stores generated graphs and the cleaned dataset.
- **reports:** Contains the project documentation.
- **src:** Used to organize additional Python source files.
- **main.py:** Main Python program used to execute the project.
- **requirements.txt:** Contains the required Python libraries.

## 11. Project Output

The project generated the following output files.

| Output File | Description |
|---|---|
| average_scores.png | Displays average marks in three subjects. |
| marks_distribution.png | Displays the distribution of student marks. |
| gender_performance.png | Compares male and female student performance. |
| test_preparation.png | Compares test preparation groups. |
| cleaned_students_performance.csv | Stores the cleaned dataset. |

These outputs help understand the dataset and present the analysis results clearly.

## 12. Project Execution Steps

The project was developed and executed using Python in Visual Studio Code.

The following steps were used to run the project:

1. Install Python on the computer.
2. Open the project folder in Visual Studio Code.
3. Install the required libraries using the requirements.txt file.
4. Place the dataset inside the data folder.
5. Open the main.py file.
6. Execute the Python program using the terminal.

**Command to install libraries:**

```bash
pip install -r requirements.txt
```

**Command to execute the project:**

```bash
python main.py
```

After successful execution, the analysis results and visualization files are generated inside the outputs folder.

## 13. Python Libraries Used

The following Python libraries were used in this project.

### 13.1 Pandas

Pandas was used to load, inspect, clean, analyze, and export the student performance dataset.

### 13.2 NumPy

NumPy provides numerical computing functionality and supports mathematical operations used in data analysis.

### 13.3 Matplotlib

Matplotlib was used to create bar charts and histograms to visualize student performance.

### 13.4 Seaborn

Seaborn provides statistical data visualization functionality and can be used to create informative graphs.

## 14. References

The following resources were used to understand Python libraries and data analysis concepts.

1. Python Official Documentation – https://docs.python.org/3/
2. Pandas Documentation – https://pandas.pydata.org/docs/
3. NumPy Documentation – https://numpy.org/doc/
4. Matplotlib Documentation – https://matplotlib.org/stable/
5. Seaborn Documentation – https://seaborn.pydata.org/

---

## Final Project Status

**Project Title:** Data Cleaning and Visualization

**Programming Language:** Python

**Development Environment:** Visual Studio Code

**Dataset:** Student Performance Dataset

**Final Result:** Successfully completed data cleaning, statistical analysis, outlier detection, data visualization, and cleaned dataset export.