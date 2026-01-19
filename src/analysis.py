import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# 4.2 Load the data
DATA_PATH = "../data/employees.csv"

df = pd.read_csv(DATA_PATH)
print(df.head())

# 4.3 Inspect the data
print(df.info())
print(df.describe())

#  4.4 Clean missing salary
df["salary"] = df["salary"].fillna(df["salary"].mean())

# 4.5 Analysis
avg_salary = df.groupby("department")["salary"].mean()
print("Average salary per department:")
print(avg_salary)

# 4.6 Create output directory
os.makedirs("../output/plots", exist_ok=True)

#4.7 Visualizations (SAVED TO FILE)
sns.boxplot(data=df, x="department", y="salary")
plt.title("Salary by Department")
plt.savefig("../output/plots/salary_by_department.png")
plt.close()

sns.scatterplot(data=df, x="experience", y="salary")
plt.title("Experience vs Salary")
plt.savefig("../output/plots/experience_vs_salary.png")
plt.close()
