for i in range(3):
    for j in range(2):
        print(i, j)

def square():        
    num = int(input("Enter a no. "))
    sq = num ** 2
    print(sq) 
    
def calculate(a, b = 10):
    return a + b, a * b

def aile_tha_xaina():
   pass
    
square()
num1 = 10
num2 = 20
sum1, product = calculate(num1, num2)
print(sum1, product)

add = lambda a,b: a + b
print(f"Add: {add(3, 2)}")

# TASK
def cube(a):
    return a*a*a

a = int(input("Enter a no. "))
print(cube(a))

b = int(input("Enter a no. "))
cube = lambda b: b*b*b

print(cube(b))

def add(num1, num2):
    print(f"Number1: {num1} - Number2: {num2}")
    return num1 + num2

add(num1= 1, num2= 2)

add      = lambda a, b: a + b
multiply = lambda a, b: a * b
subtract = lambda a, b: a - b
divide   = lambda a, b: a / b

while True:
    
    inp = int(input("Enter your choice:\n1. Add\n2. Subtract\n3. Multiply\n4. Divide\n5. Exit: "))
    
    if inp == 5:
        break
    
    a = int(input("Enter first number: "))
    b = int(input("Enter Second number: "))
    
    if inp == 1:
        print(f"Addition of {a} and {b} is {add(a, b)}")
        
    elif inp == 2:
        print(f"Subtraction of {a} and {b} is {subtract(a, b)}")
        
    elif inp == 3:
        print(f"Multiplication of {a} and {b} is {multiply(a, b)}")
        
    elif inp == 4:
        if b != 0:
            print(f"Division of {a} and {b} is {divide(a, b)}\nRemainder: {a%b}")
        
    else: 
        print("Invalid Input. Try Again")