# conditional
# loop_manu system
# dictionary - store data 

# TEacher add student
# view all student 
# check result
# exit

student = {}
while True:
    print("\n----Student Manager App---")
    print("1. Add student")
    print("2. View student")
    print("3. Chek student")
    print("4. Exit")

    choice = input("Enter your choice: ")
    if choice=="1":
        name = input("Enter student name: ")
        marks = int(input("Enter marks: "))
        student[name]=marks
        print(f"{name} Successfully added! ")

    elif choice=="2":
        if not student:
            print("Student not found ")
        else:
            for  name,marks in student.items():
                print(name ,":", marks)

    elif choice=="3":
        name=input("Enter student name: ")
        if name in student:
            marks=student[name]
            if marks>=40:
                print("Pass")
            else:
                print("Fail")

        
        else:
            print("Student not found ")

    elif choice=="4":
        print("Exiting... ")
        break
    else:
        print("Iavalid input ")
    
