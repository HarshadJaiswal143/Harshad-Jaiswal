
"""name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height in cms: "))
print(f"Hello my name is {name} I am {age} years old and my height is {height} cms.")
    
print("My name is \"Ram\"")
print("My name is \\Ram\\")
print("My name is Ram. \t\t\t My name is Sita.") #Tab Space

num1 = eval(input("Type Number 1: "))
num2 = eval(input("Type Number 2: "))
print("Addition is: ",num1 + num2) #Addition
print("Subtraction is: ",num1 - num2) #Subtraction
print("Multiplication is: ",num1 * num2) #Multiplication
print("Division is: ",num1 / num2) #Division
print("Non-Decimal Value is: ",num1 // num2) #Floor Division
print("Remainder is: ",num1 % num2) #Modulus
print("Power is: ",num1 ** num2) #Power """

# MAJOR TASK
bill = float(input("Total Bill: "))
friends = int(input("No. of Friends: "))
total_bill = bill + bill*(20/100)
print("Total amount each friend has to pay: ",round(total_bill/friends,2))

