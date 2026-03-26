def main():
    print("Enter a number")
    numOne = int(input(" --> "))
    print("Enter an operation (+, -, *, /)")
    operation = input(" --> ")
    print("Enter another number")
    numTwo = int(input(" --> "))

    if operation == "+":
        print(numOne + numTwo)
    elif operation == "-":
        print(numOne - numTwo)
    elif operation == "*":
        print(numOne * numTwo)
    elif operation == "/":
        try:
            print(numOne / numTwo)
        except ZeroDivisionError:
            print("You can't divide by zero!")


main()