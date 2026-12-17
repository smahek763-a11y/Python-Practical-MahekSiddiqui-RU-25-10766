def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input! Please enter an integer.")
while True:
    print("\n===== NUMBER THEORY & PATTERN SUITE =====")
    print("1. Prime Check and Prime Factors")
    print("2. Armstrong and Palindrome Check")
    print("3. GCD and LCM")
    print("4. Numeric Pyramid Pattern")
    print("5. Future Option")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if not choice.isdigit():
        print("Invalid choice! Enter a number.")
        continue

    choice = int(choice)

    if choice == 1:
        n = int(input("Enter a positive integer: "))

        if n <= 0:
            print("Enter a positive number.")
            continue

        prime = True

        if n == 1:
            prime = False
        else:
            for i in range(2, n):
                if n % i == 0:
                    prime = False
                    break

        if prime:
            print(n, "is a Prime Number")
        else:
            print(n, "is not a Prime Number")

        print("Prime Factors:")
        num = n
        for i in range(2, num + 1):
            while num % i == 0:
                print(i, end=" ")
                num = num // i
        print()

    elif choice == 2:
        n = int(input("Enter a positive integer: "))

        if n < 0:
            print("Enter a non-negative number.")
            continue

        # Armstrong check
        digits = str(n)
        power = len(digits)
        total = 0

        for digit in digits:
            total += int(digit) ** power

        if total == n:
            print("Armstrong Number")
        else:
            print("Not an Armstrong Number")

        # Palindrome check
        reverse = digits[::-1]

        if digits == reverse:
            print("Palindrome Number")
        else:
            print("Not a Palindrome Number")

    elif choice == 3:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        x, y = a, b

        while y != 0:
            x, y = y, x % y

        gcd = abs(x)

        if a == 0 or b == 0:
            lcm = 0
        else:
            lcm = abs(a * b) // gcd

        print("GCD =", gcd)
        print("LCM =", lcm)

    elif choice == 4:
        rows = int(input("Enter number of rows: "))

        if rows <= 0:
            print("Enter a positive number of rows.")
            continue

        for i in range(1, rows + 1):
            for j in range(1, i + 1):
                print(j, end=" ")
            print()

    elif choice == 5:
        pass

    elif choice == 6:
        print("Exiting Program. Thank You!")
        break

    else:
        print("Invalid choice! Try again.")
        continue
