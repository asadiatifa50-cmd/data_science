import pandas as pd 

data = {
    "Name": ["Amina", "Maya", "Lina", "Nora", "Sara"],
    "Quiz": [18, 12, 16, 9, 15],
    "Midterm": [25, 19, 28, 15, 22],
    "Final": [45, 31, 40, 25, 38]
}

df=pd.DataFrame(data)
print("Original Data frame:")
print(df)

df["total"]= df["Quiz"]+ df["Midterm"]+ df["Final"]

df["Average"]= df["total"]/ 3

df["Status"]= df["total"].apply(
    lambda total: "pass" if total>=50 else "Fail"
)
print("Student who passed:")
print (df[df["Status"]=="pass"])

df=df.sort_values("total", ascending=False)
print("Sorted Data Frame:")
print(df)

df.to_excel("student_results.xlsx", index= False)

print("\nData exported to student_results.xlsx")