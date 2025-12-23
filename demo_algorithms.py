from student import Student
from data_structures.bst import BST
from algorithms.sorting import bubble_sort_students_by_gpa

# Создаём студентов
students = [
    Student(101, "Ali", 3.5),
    Student(102, "Dana", 3.8),
    Student(103, "Nurik", 3.2)
]

# Bubble Sort
print("Before sorting:")
for s in students:
    print(s)

bubble_sort_students_by_gpa(students)

print("\nAfter sorting by GPA:")
for s in students:
    print(s)

# BST демонстрация
bst = BST()
for s in students:
    bst.insert(s)

print("\nBST Search for ID 102:")
found = bst.search(102)
if found:
    print(found)
else:
    print("Not found")
