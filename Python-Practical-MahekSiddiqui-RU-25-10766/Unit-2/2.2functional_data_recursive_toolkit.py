
# Global variable to track operations
total_operations = 0

# Recursive Fibonacci
def fibonacci(n):
    global total_operations
    total_operations += 1

    if n <= 1:
        return n

    return fibonacci(n - 1) + fibonacci(n - 2)


# Recursive Factorial
def factorial(n):
    global total_operations
    total_operations += 1

    if n < 0:
        return "Factorial not defined for negative numbers"

    if n == 0 or n == 1:
        return 1

    return n * factorial(n - 1)


# Recursive List Sum
def list_sum(numbers):
    global total_operations
    total_operations += 1

    if len(numbers) == 0:
        return 0

    return numbers[0] + list_sum(numbers[1:])


# Recursive Binary Search
def binary_search(arr, target, low=0, high=None):
    global total_operations
    total_operations += 1

    if high is None:
        high = len(arr) - 1

    if low > high:
        return -1

    mid = (low + high) // 2

    if arr[mid] == target:
        return mid
    elif target < arr[mid]:
        return binary_search(arr, target, low, mid - 1)
    else:
        return binary_search(arr, target, mid + 1, high)


# Default and keyword arguments
def student_details(name, course="Python", level="Beginner"):
    print("Name:", name)
    print("Course:", course)
    print("Level:", level)


# Local and global scope
def scope_demo():
    local_variable = 100
    print("Local Variable:", local_variable)


# Functional Data Pipeline
def data_pipeline(numbers):
    print("\nOriginal List:", numbers)

    # Remove negative numbers
    positive = list(filter(lambda x: x >= 0, numbers))
    print("Non-negative Numbers:", positive)

    # Extract even numbers
    evens = list(filter(lambda x: x % 2 == 0, positive))
    print("Even Numbers:", evens)

    # Calculate discounted values (10% discount)
    discounted = list(map(lambda x: x * 0.90, positive))
    print("Discounted Values:", discounted)

    # Calculate square values
    squared = list(map(lambda x: x ** 2, positive))
    print("Squared Values:", squared)


# Main Menu
while True:
    print("\n===== FUNCTIONAL DATA PIPELINE & RECURSIVE TOOLKIT =====")
    print("1. Fibonacci Series")
    print("2. Factorial")
    print("3. Recursive List Sum")
    print("4. Recursive Binary Search")
    print("5. Default and Keyword Arguments")
    print("6. Local and Global Scope")
    print("7. Data Transformation Pipeline")
    print("8. Total Operations Executed")
    print("9. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        n = int(input("Enter number of terms: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        print("Fibonacci Series:")

        for i in range(n):
            print(fibonacci(i), end=" ")

        print()

    elif choice == "2":
        n = int(input("Enter a number: "))
        print("Factorial:", factorial(n))

    elif choice == "3":
        numbers = list(map(int, input(
            "Enter numbers separated by spaces: ").split()))

        print("Sum:", list_sum(numbers))

    elif choice == "4":
        arr = list(map(int, input(
            "Enter sorted numbers separated by spaces: ").split()))

        target = int(input("Enter target value: "))

        result = binary_search(arr, target)

        if result == -1:
            print("Element not found.")
        else:
            print("Element found at index:", result)

    elif choice == "5":
        student_details("Mahek")
        print("\nUsing Keyword Arguments:")
        student_details(name="Mahek", course="AIML", level="Intermediate")

    elif choice == "6":
        scope_demo()
        print("Global Variable:", total_operations)

    elif choice == "7":
        numbers = list(map(int, input(
            "Enter numbers separated by spaces: ").split()))

        data_pipeline(numbers)

    elif choice == "8":
        print("Total Operations Executed:", total_operations)

    elif choice == "9":
        print("Exiting Program. Thank You!")
        break

    else:
        print("Invalid choice! Try again.")
