
import pandas as pd
import matplotlib.pyplot as plt

# STEP 1: Load Dataset
data = pd.read_csv("data/StudentsPerformance.csv")

# STEP 2: Display First 5 Rows
print("First 5 Rows:")
print(data.head())

# STEP 3: Display Column Names
print("\nColumn Names:")
print(data.columns)

# STEP 4: Display Dataset Shape
print("\nDataset Shape:")
print(data.shape)

# STEP 5: Display Dataset Information
print("\nDataset Information:")
data.info()

# STEP 6: Check Missing Values
print("\nMissing Values:")
print(data.isnull().sum())

# STEP 7: Check Duplicate Rows
print("\nDuplicate Rows:")
print(data.duplicated().sum())

# STEP 8: Statistical Analysis
print("\nStatistical Analysis:")
print(data.describe())

# STEP 9: Calculate Average Marks
average_marks = data[
    ["math score", "reading score", "writing score"]
].mean()

# STEP 10: Create Bar Chart
average_marks.plot(
    kind="bar",
    title="Average Marks by Subject"
)

plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)

# STEP 11: Save Chart
plt.savefig("outputs/average_marks.png")

# STEP 12: Display Chart
plt.show()
# STEP 13: Math Marks Distribution

plt.figure(figsize=(8, 5))

plt.hist(data["math score"], bins=10)

plt.title("Math Marks Distribution")
plt.xlabel("Math Marks")
plt.ylabel("Number of Students")

plt.savefig("outputs/math_marks_distribution.png")

plt.show()
# STEP 14: Reading Marks Distribution

plt.figure(figsize=(8, 5))

plt.hist(data["reading score"], bins=10)

plt.title("Reading Marks Distribution")
plt.xlabel("Reading Marks")
plt.ylabel("Number of Students")

plt.savefig("outputs/reading_marks_distribution.png")

plt.show()
# Outlier Detection using IQR

print("\nOutlier Detection:")

score_columns = [
    "math score",
    "reading score",
    "writing score"
]

for column in score_columns:

    Q1 = data[column].quantile(0.25)
    Q3 = data[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = data[
        (data[column] < lower_limit) |
        (data[column] > upper_limit)
    ]

    print(f"\n{column}")
    print("Lower Limit:", lower_limit)
    print("Upper Limit:", upper_limit)
    print("Number of Outliers:", len(outliers))
    import matplotlib.pyplot as plt

# Calculate average marks
average_marks = data[
    ["math score", "reading score", "writing score"]
].mean()

# Create bar chart
average_marks.plot(kind="bar", color=["skyblue", "orange", "green"])

plt.title("Average Student Scores")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)

plt.tight_layout()
plt.savefig("outputs/average_scores.png")
plt.show()\
# Subject-wise Marks Distribution

plt.figure(figsize=(10, 5))

plt.hist(data["math score"], bins=10, alpha=0.5, label="Math")
plt.hist(data["reading score"], bins=10, alpha=0.5, label="Reading")
plt.hist(data["writing score"], bins=10, alpha=0.5, label="Writing")

plt.title("Marks Distribution of Students")
plt.xlabel("Marks")
plt.ylabel("Number of Students")

plt.legend()
plt.tight_layout()

plt.savefig("outputs/marks_distribution.png")
plt.show()
# Gender-wise Performance Analysis

gender_scores = data.groupby("gender")[
    ["math score", "reading score", "writing score"]
].mean()

print("\nGender-wise Average Scores:")
print(gender_scores)

# Create bar chart
gender_scores.plot(kind="bar", figsize=(9, 5))

plt.title("Gender-wise Student Performance")
plt.xlabel("Gender")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)
plt.legend(title="Subjects")

plt.tight_layout()
plt.savefig("outputs/gender_performance.png")
plt.show()
# Test Preparation Analysis

preparation_scores = data.groupby("test preparation course")[
    ["math score", "reading score", "writing score"]
].mean()

print("\nTest Preparation Course Analysis:")
print(preparation_scores)

# Create chart
preparation_scores.plot(kind="bar", figsize=(9, 5))

plt.title("Test Preparation vs Student Performance")
plt.xlabel("Test Preparation Course")
plt.ylabel("Average Marks")
plt.xticks(rotation=0)
plt.legend(title="Subjects")

plt.tight_layout()
plt.savefig("outputs/test_preparation.png")
plt.show()
# Save Cleaned Dataset

cleaned_data = data.dropna()

cleaned_data.to_csv(
    "outputs/cleaned_students_performance.csv",
    index=False
)

print("\nCleaned Dataset Saved Successfully!")
print("Final Dataset Shape:", cleaned_data.shape)