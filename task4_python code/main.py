class Node:
    def __init__(self, roll, name):
        self.roll = roll
        self.name = name
        self.left = None
        self.right = None


def insert(root, roll, name):
    if root is None:
        return Node(roll, name)

    if roll < root.roll:
        root.left = insert(root.left, roll, name)
    else:
        root.right = insert(root.right, roll, name)

    return root


def search(root, roll):
    if root is None:
        return None

    if root.roll == roll:
        return root

    if roll < root.roll:
        return search(root.left, roll)

    return search(root.right, roll)


def display(root):
    if root:
        display(root.left)
        print(root.roll, "-", root.name)
        display(root.right)


root = None

while True:
    print("\n1. Add Student")
    print("2. Search Student")
    print("3. Display Students")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        roll = int(input("Enter roll number: "))
        name = input("Enter student name: ")
        root = insert(root, roll, name)
        print("Student added!")

    elif choice == "2":
        roll = int(input("Enter roll number: "))
        result = search(root, roll)

        if result:
            print("Student found:", result.name)
        else:
            print("Student not found")

    elif choice == "3":
        display(root)

    elif choice == "4":
        break

    else:
        print("Invalid choice")