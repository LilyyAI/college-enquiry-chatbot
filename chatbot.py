import time

print("=" * 60)
print("       AMRUTVAHINI COLLEGE OF ENGINEERING")
print("             SMART COLLEGE CHATBOT")
print("=" * 60)

time.sleep(1)

print("\nBOT:: Hello! Welcome to AVCOE Virtual Assistant.")

name = input("BOT:: May I know your name?\nYOU:: ")

print("\nBOT:: Nice to meet you,", name + "!")

while True:

    print("\n" + "=" * 60)
    print("                   MAIN MENU")
    print("=" * 60)

    print("1. College Information")
    print("2. Branches and Departments")
    print("3. Admission Enquiry")
    print("4. Fees Structure")
    print("5. Placement Information")
    print("6. Campus Facilities")
    print("7. Contact Information")
    print("8. Frequently Asked Questions")
    print("9. Exit")

    print("-" * 60)

    choice = input("YOU:: Enter your choice (1-9): ")

    if choice == "1":

        print("\nBOT:: College Information")
        print("College Name: Amrutvahini College of Engineering")
        print("Established: 1983")
        print("Location: Sangamner, Maharashtra")

    elif choice == "2":

        print("\nBOT:: Branches and Departments")
        print("1. Artificial Intelligence and Data Science")
        print("2. Computer Engineering")
        print("3. Information Technology")
        print("4. Electronics and Telecommunication")
        print("5. Electrical Engineering")
        print("6. Mechanical Engineering")
        print("7. Civil Engineering")

    elif choice == "3":

        print("\nBOT:: Admission Enquiry")
        print("Admissions are subject to university and CET Cell rules.")
        print("Contact the admission office for further details.")

    elif choice == "4":

        print("\nBOT:: Fees Structure")
        print("Fees depend on your branch and category.")
        print("Please contact the college for updated fees.")

    elif choice == "5":

        print("\nBOT:: Placement Information")
        print("Contact the Training and Placement Cell")
        print("for recruitment and placement statistics.")

    elif choice == "6":

        print("\nBOT:: Campus Facilities")
        print("Library")
        print("Computer Laboratories")
        print("Sports Facilities")
        print("Hostel")
        print("Canteen")

    elif choice == "7":

        print("\nBOT:: Contact Information")
        print("College: Amrutvahini College of Engineering")
        print("Location: Sangamner, Maharashtra")
        print("Website: www.avcoe.org")

    elif choice == "8":

        print("\nBOT:: Frequently Asked Questions")
        print("Q: Where is the college located?")
        print("A: Sangamner, Maharashtra.")
        print("Q: When was the college established?")
        print("A: 1983.")

    elif choice == "9":

        print("\nBOT:: Thank you,", name + "!")
        print("BOT:: Have a wonderful day. Goodbye!")
        break

    else:

        print("\nBOT:: Invalid choice! Please try again.")