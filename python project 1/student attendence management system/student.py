attendance = 0

# Simulated inputs
choices = [1, 1, 2, 3]

for choice in choices:
    if choice == 1:
        attendance += 1
        print("Attendance marked successfully")

    elif choice == 2:
        print("Total Attendance =", attendance)

    elif choice == 3:
        print("Exiting Attendance System")
        break

    else:
        print("Invalid choice")