import numpy as np
marks = np.array([72, 85, 49, 90, 67, 55, 38, 76, 81, 60, 45, 88])

print("Number of dimintion", marks.ndim)
print("Shape:", marks.shape)
print("Data Type:", marks.dtype)

print("Maximum:", np.max(marks))
print("Minimun:", np.min(marks))
print("Mean:", np.mean(marks))
print("Standard division:", np.std(marks))

passed= marks[marks>=60]
print("Passed:", passed)

count= np.sum(marks<50)
print("Below 50:", count)

metrix= marks.reshape(3,4)
print("3,4 metrix:")
print(metrix)

row_sum= np.sum(metrix, axis=0)
print("Sum of the row: ", row_sum)