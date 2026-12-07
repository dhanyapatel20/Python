import pandas as pd

print("="*55)
print("Student Report")
print("="*55)

data = {

"Name": [

"Aarav", "Priya", "Rohan", "Sneha", "Kiran",

"Meera", "Arjun", "Divya", "Rahul", "Ananya",

"Vikram", "Pooja", "Siddharth", "Riya", "Aditya",

"Nisha", "Kabir", "Tanya", "Ishaan", "Simran"

],

"Math": [87, 45, 72, 91, 38, 65, 88, 54, 76, 93,

42, 79, 85, 61, 70, 55, 88, 47, 82, 95],

"Science": [78, 52, 68, 88, 41, 71, 82, 49, 80, 89,

39, 74, 90, 58, 65, 60, 85, 50, 77, 91],

"English": [82, 61, 74, 85, 55, 68, 79, 62, 71, 87,

48, 80, 83, 70, 73, 63, 76, 58, 69, 92],

"History": [75, 58, 65, 80, 42, 72, 77, 55, 68, 84,

44, 76, 88, 63, 67, 59, 80, 52, 72, 88],

"CS": [91, 48, 80, 94, 35, 63, 95, 57, 85, 96,

40, 82, 92, 67, 78, 61, 90, 44, 88, 97],

}

df = pd.DataFrame(data)

print("calculating total and average scores for each student...")
df["Total"] = df[["Math", "Science", "English", "History", "CS"]].sum(axis=1)
df["Average"] = df["Total"] / 5

def assign_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

df["Grade"] = df["Average"].apply(assign_grade)

subjects = ["Math", "Science", "English", "History", "CS"]
df["passed_subjects"] =df[subjects].min(axis=1) >= 40
df["status"] = df["passed_subjects"].map({True: "Pass", False: "Fail"})

print("\nfull class  Report:")
print("-"*55)
display_columns = ["Name", "Math", "Science", "English", "History", "CS",  "Average", "Grade", "status"]
pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 10)
print(df[display_columns].to_string(index=False))

passed_df = df[df["status"] == "Pass"].copy()
print("student who passed all the subjects:", len(passed_df)/len(df))

top5=passed_df.sort_values(by="Average", ascending=False).head(5)
print("\nTop 5 Students:")
print(top5[["Name", "Average", "Grade","status"]].to_string(index=False))

print("\nsubject-wise analysis:")
print("-"*55)
for subject in subjects:
    col=df[subject]
    passed_count = (col >= 40).sum()
    print(f"{subject}: Passed: {passed_count}, Failed: {len(col) - passed_count}, Average: {col.mean():.2f}, Highest: {col.max()}, Lowest: {col.min()}")

print("\nOverall grade distribution:")
print("-"*55)
grade_counts = df["Grade"].value_counts().sort_index()
for grade, count in grade_counts.items():
    bar="█" * count
    print(f"Grade {grade}: {count} students | {bar}")

failed_df = df[df["passed_subjects"] == False]
print("\nStudents who failed in one or more subjects:", len(failed_df))
print("-"*55)
for _,row in failed_df.iterrows():
    failed_subjects = [subject for subject in subjects if row[subject] < 40]
    print(f"{row['Name']} failed in: {', '.join(failed_subjects)}")

print("="*55)
print(f"Class Average Score: {df['Average'].mean():.2f}")
print(f"highest Average Score: {df['Average'].max():.2f} (Student: {df.loc[df['Average'].idxmax(), 'Name']})")
print(f"lowest Average Score: {df['Average'].min():.2f} (Student: {df.loc[df['Average'].idxmin(), 'Name']})")
print(f"passed rate: {len(passed_df)/len(df)*100:.2f}%")
print("="*55)