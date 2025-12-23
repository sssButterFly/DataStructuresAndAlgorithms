def linear_search(students, student_id):
    for student in students:
        if student.student_id == student_id:
            return student
    return None

def binary_search(students, student_id):
    left, right = 0, len(students) - 1
    while left <= right:
        mid = (left + right) // 2
        if students[mid].student_id == student_id:
            return students[mid]
        elif students[mid].student_id < student_id:
            left = mid + 1
        else:
            right = mid - 1
    return None

def hash_search(student_dict, student_id):
    return student_dict.get(student_id, None)
