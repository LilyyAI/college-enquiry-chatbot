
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

    choice = input("YOU:: Enter your choice or ask a question: ").strip()

    message = choice.lower()

    if message in ["9", "exit", "bye", "quit"]:
        print("\nBOT:: Thank you,", name + "!")
        print("BOT:: Have a wonderful day. Goodbye!")
        break

    elif message == "1" or "college" in message:
        print("\nBOT:: College Information")
        print("College Name: Amrutvahini College of Engineering")
        print("Established: 1983")
        print("Location: Sangamner, Maharashtra")

    elif message == "2" or "branch" in message or "department" in message:
        print("\nBOT:: Branches and Departments")
        print("1. Artificial Intelligence and Data Science")
        print("2. Computer Engineering")
        print("3. Information Technology")
        print("4. Electronics and Telecommunication")
        print("5. Electrical Engineering")
        print("6. Mechanical Engineering")
        print("7. Civil Engineering")

    elif message == "3" or "admission" in message:
        print("\nBOT:: Admission Enquiry")
        print("Admissions are subject to university and CET Cell rules.")
        print("Contact the admission office for further details.")

    elif message == "4" or "fees" in message or "fee" in message:
        print("\nBOT:: Fees Structure")
        print("Fees depend on your branch and category.")
        print("Please contact the college for updated fees.")

    elif message == "5" or "placement" in message:
        print("\nBOT:: Placement Information")
        print("Contact the Training and Placement Cell")
        print("for recruitment and placement statistics.")

    elif message == "6" or "facility" in message or "facilities" in message:
        print("\nBOT:: Campus Facilities")
        print("Library")
        print("Computer Laboratories")
        print("Sports Facilities")
        print("Hostel")
        print("Canteen")

    elif message == "7" or "contact" in message:
        print("\nBOT:: Contact Information")
        print("College: Amrutvahini College of Engineering")
        print("Location: Sangamner, Maharashtra")
        print("Website: www.avcoe.org")

    elif message == "8" or "faq" in message or "question" in message:
        print("\nBOT:: Frequently Asked Questions")
        print("Q: Where is the college located?")
        print("A: Sangamner, Maharashtra.")
        print("Q: When was the college established?")
        print("A: 1983.")

    else:
        print("\nBOT:: Sorry, I didn't understand.")
        print("BOT:: Please try another question.")
