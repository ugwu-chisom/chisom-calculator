def add(x, y):
    """adds two numbers"""
    return x + y
def subtract(x, y):
    """subtract two numbers"""
    return x - y
def multiply(x, y):
    """multiply two numbers"""
    return x * y
def divide(x, y):
    if y==0:
        return "error: can not divide numbr by zero!"
    """divide teo numbers"""
    return x / y
def chisom_calculator():
    print("select operation:")
print("1. Add (+)")
print("2. Subtract (-)")
print("3. multiply (*)")
print("4. divide (/)")

while True:
    choice = input("\nEnter choice (1/2/3/4) or 'q' to quit: ")
    if choice == 'q':
        print("Goodbye!")
        break
    if choice in ('1', '2', '3', '4'):
        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Ente second number: "))
        except ValueError:
            print("Invalid input. please enter a number.")
            continue
        if choice == '1':
            print(f"{num1} + {num2} = {add(num1, num2)}")
        elif choice =='2':
            print(f"{num1} - {num2} = {subtract(num1, num2)}")
        elif choice =='3':
            print(f"{num1} * {num2} = {multiply(num1, num2)}")
        elif choice =='4':
            print(f"{num1} / {num2} = {divide(num1, num2)}")
        else:
            print("Invalid input. please select 1, 2, 3, 4, or q")
            if __name__ =="___main___":
                chisom_calculator()
            