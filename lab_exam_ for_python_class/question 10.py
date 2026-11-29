import pandas as pd

df=pd.read_excel("employee_data.xlsx")
print("First five rows:")
print(df.head(5))

print("Missing vlaues:")
print(df.isna().sum())

df["Department"]=df["Department"].fillna("Unknown")

df["Age"]=df["Age"].fillna(df["Age"].mean())
df["Salary"]=df["Salary"].fillna(df["Salary"]. mean())
df["Experience"]= df["Experience"].fillna(df["Experience"].mean())

df["Salary_level"]= df["Salary"].apply(
    lambda Salary: "High" if Salary>60000
    else "Mediam" if Salary>40000
    else "low"
)
df=df.drop_duplicates()

df.to_excel("cleaned_employee_data.xlsx", index=False)

print("\nClened Data")
print(df)

print("\nData exported to cleaned_employee_data.xlsx")

