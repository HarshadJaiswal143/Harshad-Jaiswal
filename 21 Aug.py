'''student = {'name':'John', 'age': 20, 'grade': 'A'}
student.update({'age': 21, 'grade': 'B'})
print(student.keys())
print(student.values())
print(student.items())
print(student.get('name'))

student['location'] = 'New York'
print(student)

for _ in range(10):
    print("Students")
    
student = [1,2,3,4,5,6,7,8,9,10]
print(student[0:10:2])

for i in range(2,21,2):
    print(i)

i = 0   
while True:
    i += 1
    print(f"{i}. Square of {i} is {i*i}")
    if i == 1000:
        break
    
students = ['Pukar','Harshad','Aayush','Sohel','Suvam','Pukar','Harshad','Harshad']
filtered_student = set(students)
listed_student = list(filtered_student)
print(listed_student)

students = {}
for i in range(3):
    name = input("Enter the name of Student: ")
    grade = int(input("Enter their Grade: "))
    students[name]=grade
print(students)'''
    
num = int(input("Enter a No.: "))
print(f"Multiplication Table of {num} is: ")
for i in range(1,11):
    print(f"{num} x {i} = {num*i}")