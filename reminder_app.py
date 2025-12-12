import time
from datetime import datetime

def set_reminder():
    reminder_msg = input("Enter reminder message: ")

    print("Enter reminder time in this format: DD-MM-YYYY HH:MM")
    reminder_time = input("Reminder time: ")

    try:
        reminder_dt = datetime.strptime(reminder_time, "%d-%m-%Y %H:%M")
        print("\nReminder set successfully!")
        print(f"Reminder: \"{reminder_msg}\" at {reminder_dt}\n")

        # Wait till reminder time
        while True:
            now = datetime.now()
            if now >= reminder_dt:
                print("\n⏰ Reminder Time!")
                print("Message:", reminder_msg)
                print("--------------------------")
                break
            time.sleep(1)

    except ValueError:
        print("Invalid format! Use DD-MM-YYYY HH:MM")


def main():
    print("===== Reminder Application =====")

    while True:
        print("\n1. Set a Reminder")
        print("2. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            set_reminder()
        elif choice == "2":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid option! Try again.")


if __name__ == "__main__":
    main()
