class BSTNode:
    def __init__(self, student):
        self.student = student
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, student):
        if self.root is None:
            self.root = BSTNode(student)
        else:
            self._insert(self.root, student)

    def _insert(self, node, student):
        if student.student_id < node.student.student_id:
            if node.left is None:
                node.left = BSTNode(student)
            else:
                self._insert(node.left, student)
        elif student.student_id > node.student.student_id:
            if node.right is None:
                node.right = BSTNode(student)
            else:
                self._insert(node.right, student)
        else:
            node.student = student

    def search(self, student_id):
        return self._search(self.root, student_id)

    def _search(self, node, student_id):
        if node is None:
            return None
        if student_id == node.student.student_id:
            return node.student
        elif student_id < node.student.student_id:
            return self._search(node.left, student_id)
        else:
            return self._search(node.right, student_id)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is not None:
            self._inorder(node.left, result)
            result.append(node.student)
            self._inorder(node.right, result)
