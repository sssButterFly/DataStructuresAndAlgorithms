from student import Student
from algorithms.sorting import bubble_sort_students_by_gpa, quick_sort_students_by_name
from data_structures.stack import Stack
from data_structures.queue import Queue
from data_structures.bst import BST

# Dynamic Array
students = []

# Hash Table: student_id -> Student
student_map = {}

# BST
bst_students = BST()

# Stack for history
history_stack = Stack()

# Queue for consultations
consultation_queue = Queue()


def show_menu():
    print("\nUniversity Student Management System")
    print("1. Add student")
    print("2. Show all students")
    print("3. Find student by ID (Linear Search)")
    print("4. Find student by ID (Hash Table)")
    print("5. Sort students by GPA (Bubble Sort)")
    print("6. Sort students by Name (Quick Sort)")
    print("7. Show action history (Stack)")
    print("8. Add student to consultation queue")
    print("9. Show consultation queue")
    print("10. Serve student from queue")
    print("11. Find student by ID (BST)")
    print("0. Exit")


def add_student():
    try:
        student_id = int(input("Enter student ID: "))
        name = input("Enter student name: ")
        gpa = float(input("Enter GPA: "))

        student = Student(student_id, name, gpa)

        students.append(student)  # Dynamic Array
        student_map[student_id] = student  # Hash Table
        bst_students.insert(student)  # BST
        history_stack.push(f"Added student: {student.student_id} - {student.name}")  # Stack

        print("Student added successfully.")
    except ValueError:
        print("Invalid input. Please try again.")


def show_students():
    if not students:
        print("No students found.")
        return

    print("\nList of students:")
    for student in students:
        print(student)


def find_student_by_id_linear():
    try:
        student_id = int(input("Enter student ID to search: "))
        for student in students:
            if student.student_id == student_id:
                print("Student found (Linear Search):")
                print(student)
                return
        print("Student not found.")
    except ValueError:
        print("Invalid input.")


def find_student_by_id_hash():
    try:
        student_id = int(input("Enter student ID to search: "))
        student = student_map.get(student_id)
        if student:
            print("Student found (Hash Table):")
            print(student)
        else:
            print("Student not found.")
    except ValueError:
        print("Invalid input.")


def find_student_by_id_bst():
    try:
        student_id = int(input("Enter student ID to search: "))
        student = bst_students.search(student_id)
        if student:
            print("Student found (BST):")
            print(student)
        else:
            print("Student not found.")
    except ValueError:
        print("Invalid input.")


def sort_by_gpa():
    if not students:
        print("No students to sort.")
        return
    bubble_sort_students_by_gpa(students)
    print("Students sorted by GPA (Bubble Sort).")
    show_students()


def sort_by_name():
    if not students:
        print("No students to sort.")
        return
    sorted_list = quick_sort_students_by_name(students)
    print("Students sorted by Name (Quick Sort).")
    for student in sorted_list:
        print(student)


def show_history():
    if history_stack.is_empty():
        print("No actions in history.")
        return
    print("\nAction history (last first):")
    for action in reversed(history_stack.items):
        print(action)


def add_to_queue():
    if not students:
        print("No students available to add to queue.")
        return
    try:
        student_id = int(input("Enter student ID to enqueue: "))
        if student_id in student_map:
            student = student_map[student_id]
            consultation_queue.enqueue(student)
            print(f"Student {student.name} added to consultation queue.")
        else:
            print("Student ID not found.")
    except ValueError:
        print("Invalid input.")


def show_queue():
    if consultation_queue.is_empty():
        print("Queue is empty.")
        return
    print("\nStudents in consultation queue (first in line first):")
    for student in consultation_queue.items:
        print(student)


def dequeue_student():
    if consultation_queue.is_empty():
        print("Queue is empty.")
        return
    student = consultation_queue.dequeue()
    print(f"Student {student.name} has been served and removed from the queue.")


def main():
    while True:
        show_menu()
        choice = input("Choose an option: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            show_students()
        elif choice == "3":
            find_student_by_id_linear()
        elif choice == "4":
            find_student_by_id_hash()
        elif choice == "5":
            sort_by_gpa()
        elif choice == "6":
            sort_by_name()
        elif choice == "7":
            show_history()
        elif choice == "8":
            add_to_queue()
        elif choice == "9":
            show_queue()
        elif choice == "10":
            dequeue_student()
        elif choice == "11":
            find_student_by_id_bst()
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()
