
import tkinter as tk
from tkinter import scrolledtext

def get_response(message):
    message = message.lower().strip()

    if "college" in message:
        return "Amrutvahini College of Engineering, Sangamner. Established in 1983."

    elif "branch" in message or "department" in message:
        return "AI & DS, Computer, IT, E&TC, Electrical, Mechanical and Civil."

    elif "admission" in message:
        return "Admissions are subject to university and CET Cell rules."

    elif "fees" in message or "fee" in message:
        return "Fees depend on your branch and category. Contact the college for updated details."

    elif "placement" in message:
        return "Please contact the Training and Placement Cell for updated information."

    elif "facility" in message or "facilities" in message:
        return "Library, Computer Labs, Sports Facilities, Hostel and Canteen."

    elif "contact" in message:
        return "College: AVCOE, Sangamner. Website: www.avcoe.org"

    elif "bye" in message or "exit" in message:
        return "Thank you for visiting AVCOE Chatbot!"

    else:
        return "Sorry, I didn't understand. Please try another question."


def send_message():
    message = message_entry.get().strip()

    if message == "":
        return

    chat_area.insert(tk.END, "YOU: " + message + "\n")

    response = get_response(message)

    chat_area.insert(tk.END, "BOT: " + response + "\n\n")

    message_entry.delete(0, tk.END)
    chat_area.see(tk.END)


root = tk.Tk()
root.title("AVCOE Smart Chatbot")
root.geometry("600x500")

heading = tk.Label(
    root,
    text="AVCOE SMART COLLEGE CHATBOT",
    font=("Arial", 16, "bold")
)
heading.pack(pady=10)

chat_area = scrolledtext.ScrolledText(
    root,
    width=65,
    height=20,
    font=("Arial", 11)
)
chat_area.pack(padx=10, pady=10)

chat_area.insert(tk.END, "BOT: Welcome to AVCOE Virtual Assistant!\n\n")

message_entry = tk.Entry(root, width=45, font=("Arial", 12))
message_entry.pack(pady=10)

send_button = tk.Button(
    root,
    text="Send",
    command=send_message,
    font=("Arial", 11)
)
send_button.pack(pady=5)

root.mainloop()
