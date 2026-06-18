try:
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    result = num1 / num2
except ZeroDivisionError:
    print("You cannot divide a number by zero.")
except ValueError:
    print("Invalid input: please enter integer values.")
else:
    print("Result =", result)
finally:
    print("Division attempt complete.\n")
# multiple exceptions example
try:
    a = int(input("Input a number: "))
    b = int(input("Input another number: "))
    result = a / b
    print("result =", result)
    num = [5, 4, 5, 6, 7]
    print("Accessing element at index 10:", num[10])
except ZeroDivisionError:
    print("You cannot divide a number by zero.")
except ValueError:
    print("Invalid input: please enter integer values.")
except IndexError:
    print("List index out of range.")
except Exception as e:
    print("Unexpected error:", e)
else:
    print("Result =", result)
finally:
    print("Example finished.")

      