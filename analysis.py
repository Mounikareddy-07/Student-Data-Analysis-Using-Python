import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("student.csv")
print(df.head())
print(df.shape)
print(df.columns)
print(df.dtypes)
print(df.isnull().sum())
 # find average marks
print(df["Maths"].mean())
print(df["Science"].mean())
print(df["English"].mean())

# find total marks of each student
df["Total"] = df["Maths"] + df["Science"] + df["English"]
print(df.head())

#  find the topper
print(df.sort_values("Total",ascending = False).head(1))

# graph 1 - Marks distribution  (histogram)
plt.hist(df["Maths"])
plt.title("Maths Marks distribution")
plt.xlabel("Marks")
plt.ylabel("Number of students")
plt.show()

# Compare subjects 
avg_marks = [
    df["Maths"].mean(),
    df["Science"].mean(),
    df["English"].mean()
]
subjects = ["Maths", "Science", "English"]
plt.bar(subjects, avg_marks)
plt.title("Average marks per subject")
plt.ylabel("Average marks")
plt.show()

# insights from data (useful conclusions you got after analysing the data)
print("\n--- Insights from data ---")
print("1.Average Maths Marks:",df["Maths"].mean())
print("2.Average Science Marks:",df["Science"].mean())
print("3.Average English Marks:",df["English"].mean())
print("4.Topper of the class is:")
print(df.sort_values("Total", ascending = False).head(1)["Name"])