# Question 2: Student Marks Analysis
# Note: no loops or functions are used, as required by the assignment.

# Task 1: create a list of five marks and convert it into a tuple.
marks_list = [78, 35, 92, 40, 61]
marks_tuple = tuple(marks_list)

# Task 2: display both collections and their data types.
print("List of marks:", marks_list)
print("Type of list:", type(marks_list))
print("Tuple of marks:", marks_tuple)
print("Type of tuple:", type(marks_tuple))

# Task 3: highest and lowest marks.
print("Highest mark:", max(marks_tuple))
print("Lowest mark:", min(marks_tuple))

# Task 4: count students who scored at least 40 marks (no loops).
# True is treated as 1 and False as 0 when summed.
passed_count = sum([
    marks_list[0] >= 40,
    marks_list[1] >= 40,
    marks_list[2] >= 40,
    marks_list[3] >= 40,
    marks_list[4] >= 40,
])
print("Students scoring at least 40 marks:", passed_count)

# Task 5: check that all marks are between 0 and 100.
all_valid = (
    0 <= marks_list[0] <= 100
    and 0 <= marks_list[1] <= 100
    and 0 <= marks_list[2] <= 100
    and 0 <= marks_list[3] <= 100
    and 0 <= marks_list[4] <= 100
)
print("All marks within 0 to 100:", all_valid)

# Task 6: changing an element in a list vs a tuple.
# A list is mutable, so its element can be changed.
marks_list[1] = 45
print("List after changing the second mark:", marks_list)

# A tuple is immutable, so changing an element raises a TypeError.
# Observation: the list change works, but the tuple change is blocked
# by Python with "TypeError: 'tuple' object does not support item assignment".
try:
    marks_tuple[1] = 45
except TypeError as error:
    print("Tuple change failed as expected:", error)
