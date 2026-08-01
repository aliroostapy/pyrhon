# i laurn olny list !
#Create an empty list to store student names
names = []

# Create an empty list to store student grades
grades = []

# A variable to control the loop status (the program keeps running as long as it is True)
runn = True

# Start an infinite loop until the user decides to exit
while runn:
    # Display the main menu options to the user
    print("\n--- Student Management System ---")
    print("1 - Add a student")
    print("2 - View all students")
    print("3 - Calculate class average")
    print("4 - Highest grade")
    print("6 - Search for a student")
    print("7 - Delete a student")
    print("8 - Passed and failed students")
    print("9 - Exit")
    
    # Get the user's menu choice from keyboard input
    choise = input("Enter a number: ")
    
    # If the user chooses option 1 (Register a new student)
    if choise == "1":
        student_name = input("Enter the desired name: ")
        duplicate = False
        i = 0
        # Check if the entered name already exists in the list
        while i < len(names):
            if names[i] == student_name:
                duplicate = True
            i += 1
            
        # If the name is a duplicate, registration is denied
        if duplicate == True:
            print("This name is already registered!")
        else:
            # If the name is unique, get the grade
            student_grade = float(input("Enter the grade (0 to 20): "))
            # Validate that the grade is between 0 and 20
            if student_grade >= 0 and student_grade <= 20:
                names.append(student_name)  # Add name to the list
                grades.append(student_grade)  # Add grade to the list
                print("Student added successfully.")
            else:
                print("Invalid grade! It must be between 0 and 20.")
                
    # If the user chooses option 2 (Display students and grades)
    elif choise == "2":
        if len(names) == 0:
            print("No students found.")
        else:
            print("--- List of Students ---")
            i = 0
            # Iterate through the lists and print names with their grades
            while i < len(names):
                print(i + 1, "-", names[i], ":", grades[i])
                i += 1
                
    # If the user chooses option 3 (Calculate class average)
    elif choise == "3":
        if len(grades) == 0:
            print("No grades recorded yet.")
        else:
            total = 0
            i = 0
            # Sum up all the grades in the list
            while i < len(grades):
                total += grades[i]
                i += 1
            # Calculate the average by dividing total sum by the count of grades
            avrage = total / len(grades)
            print("Class average:", avrage)
            
    # If the user chooses option 4 (Find the highest grade)
    elif choise == "4":
        if len(grades) == 0:
            print("No grades available.")
        else:
            hig_grade = grades[0]
            hig_index = 0
            i = 1
            # Check grades to find the maximum value
            while i < len(grades):
                if grades[i] > hig_grade:
                    hig_grade = grades[i]
                    hig_index = i
                i += 1
            print("Highest grade belongs to:", names[hig_index], "with a grade of", hig_grade)
            
    # If the user chooses option 6 (Search for a student by name)
    elif choise == "6":
        if len(names) == 0:
            print("No students found.")
        else:
            name_search = input("Enter a name to search: ")
            found_index = -1
            i = 0
            # Search for the name in the list
            while i < len(names):
                if names[i] == name_search:
                    found_index = i
                i += 1
                
            # If the student was not found
            if found_index == -1:
                print("Student not found.")
            else:
                # Display the student's details
                print("Name:", names[found_index])
                print("Grade:", grades[found_index])
                
    # If the user chooses option 7 (Delete a student)
    elif choise == "7":
        delete_name = input("Enter the name you want to delete: ")
        found_index = -1
        i = 0
        # Find the index of the name to delete
        while i < len(names):
            if names[i] == delete_name:
                found_index = i
            i += 1
            
        if found_index == -1:
            print("This student does not exist.")
        else:
            # Remove name and grade from both lists
            names.pop(found_index)
            grades.pop(found_index)
            print("Student deleted successfully.")
            
    # If the user chooses option 8 (Show passed and failed students)
    elif choise == "8":
        if len(grades) == 0:
            print("No data recorded yet.")
        else:
            pass_count = 0
            fail_count = 0
            
            # Section for passed students (grade >= 10)
            print("\n--- Passed Students (Grade >= 10) ---")
            i = 0
            while i < len(grades):
                if grades[i] >= 10:
                    print(names[i], ":", grades[i])
                    pass_count += 1
                i += 1
            if pass_count == 0:
                print("No one passed.")
                
            # Section for failed students (grade < 10)
            print("\n--- Failed Students (Grade < 10) ---")
            i = 0
            while i < len(grades):
                if grades[i] < 10:
                    print(names[i], ":", grades[i])
                    fail_count += 1
                i += 1
            if fail_count == 0:
                print("No one failed.")
                
            # Print total counts of passed and failed students
            print(f"Total passed: {pass_count} | Total failed: {fail_count}")
            
    # If the user chooses option 9 (Exit the program)
    elif choise == "9":
        runn = False
        print("Exiting program. Good luck!")
        
    # If the user enters an invalid number outside 1-9
    else:
        print("Please enter a number between 1 and 9.")