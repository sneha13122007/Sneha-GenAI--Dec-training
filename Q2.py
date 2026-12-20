
# Student Marks Analysis

# Create a list of student marks
marks = [78, 35, 92, 40, 61]

# Convert list into tuple
marks_tuple = tuple(marks)

# Display list and tuple
print("Marks List:", marks)
print("Marks Tuple:", marks_tuple)

# Display data types
print("List Data Type:", type(marks))
print("Tuple Data Type:", type(marks_tuple))

# Find highest and lowest marks
print("Highest Marks:", max(marks))
print("Lowest Marks:", min(marks))

# Count students who scored at least 40
count = (
    (marks[0] >= 40) +
    (marks[1] >= 40) +
    (marks[2] >= 40) +
    (marks[3] >= 40) +
    (marks[4] >= 40)
)

print("Students scoring at least 40:", count)

# Check whether all marks are between 0 and 100
valid_marks = all(0 <= mark <= 100 for mark in marks)

print("Are all marks valid?", valid_marks)

# Change an element in the list
marks[0] = 85
print("Modified List:", marks)

# Try changing an element in the tuple
try:
    marks_tuple[0] = 85
except TypeError:
    print("Tuple cannot be modified because it is immutable.")
