def bubble_sort_students_by_gpa(students):
    n = len(students)
    for i in range(n):
        for j in range(0, n - i - 1):
            if students[j].gpa > students[j + 1].gpa:
                students[j], students[j + 1] = students[j + 1], students[j]
    return students


def quick_sort_students_by_name(students):
    if len(students) <= 1:
        return students
    pivot = students[0]
    less = [s for s in students[1:] if s.name.lower() <= pivot.name.lower()]
    greater = [s for s in students[1:] if s.name.lower() > pivot.name.lower()]
    return quick_sort_students_by_name(less) + [pivot] + quick_sort_students_by_name(greater)
