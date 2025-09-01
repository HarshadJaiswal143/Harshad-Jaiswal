import sqlite3

conn = sqlite3.connect("contacts.db")

cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS Students (
    id INTEGER PRIMARY KEY,
    name VARCHAR(50),
    age INTEGER,
    gender VARCHAR(1),
    date_of_admission DATE,
    phone_no INTEGER NOT NULL
)
               ''')
conn.commit()

def add_contact():
    id = int(input("Enter your ID: "))
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    gender = input("Enter your gender (M/F): ")
    date_of_admission = input("Enter your date of admission: ")
    phone_no = int(input("Enter your phone no.: "))
    
    cursor.execute('''
                   INSERT INTO Students (
                       id, name, age, gender, date_of_admission, phone_no) VALUES (?, ?, ?, ?, ?, ?)
                       ''', (id, name, age, gender, date_of_admission, phone_no))
    print("Successfully added ID no.", id)
    conn.commit()
    
def view_contacts():
    print("The List of Student:")
    cursor.execute("SELECT * FROM STUDENTS")
    data = cursor.fetchall()
    for row in data:
        print(f"ID: {row[0]} - NAME: {row[1]} - AGE: {row[2]} - GENDER: {row[3]} - DATE OF ADMISSION: {row[4]} - PHONE NUMBER: {row[5]}")
        
def update_contact():
    id = int(input("Enter the ID of Student to Update Information: "))
    name = input("Enter the new name: ")
    age = int(input("Enter the new age: "))
    gender = input("Enter the new gender (M/F): ")
    date_of_admission = input("Enter the new date of admission: ")
    phone_no = int(input("Enter the new phone no.: "))
    
    cursor.execute('''UPDATE Students SET
                   name = ?,
                   age = ?,
                   gender = ?,
                   date_of_admission = ?,
                   phone_no = ? 
                   WHERE id = ?
                   ''', (name, age, gender, date_of_admission, phone_no, id))
    print("Successfully Updated the Information of ID no.", id)
    conn.commit()
  
def delete_contact():
    id = int(input("Enter the ID of Student to Delete: "))
    cursor.execute ("DELETE FROM Students WHERE id = ?", (id,))
    print("Successfully Deleted ID no.", id)
    conn.commit()
    
while True:
    try:
        print(f"{"="*15}CONTACT MANAGEMENT{"="*15}")
        print("1. Add Contact\n2. View Contacts\n3. Update Contacts\n4. Delete Contact\n5. Exit")
        print("="*48)
        inp = int(input("Enter your choice(1-5): "))
        if inp == 1:
            add_contact()
        elif inp == 2:
            view_contacts()
        elif inp == 3:
            update_contact()
        elif inp == 4:
            delete_contact()
        elif inp == 5:
            print("You exited the Program.")
            break
        else:
            print("Invalid Input.")
    except:
        print("Something went wrong. Check if the values are Duplicate.")
    
cursor.close()
conn.close()