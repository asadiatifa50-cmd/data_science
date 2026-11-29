def analyse_marks(marks):
    highest= max(marks)
    lowest= min(marks)
    average= sum(marks)/len(marks)

    passed=0
    failed=0

    for mark in marks:
        if mark>=50:
            passed+=1
        else:
            failed+=1

    return highest, lowest, average, passed, failed

student_marks = [78, 45, 82, 39, 67, 50, 91] 
highest, lowest, average, passed, failed= analyse_marks (student_marks)

print(f"Highest mark: {highest}")
print(f"Lowest:{lowest}")
print("Average:", average)
print("number of passed", passed)
print("number of failed", failed)