import datetime
FILE_NAME = "diary.txt"

def add_entry():
    today = datetime.date.today()

    print("\n===== WRITE DIARY ENTRY =====")
    entry = input("Write your diary entry: ")

    with open(FILE_NAME, "a") as file:
        file.write("\nDate: " + str(today) + "\n")
        file.write(entry + "\n")
        file.write("-" * 40 + "\n")

    print("Diary entry saved successfully!")

def view_entries():
    print("\n===== ALL DIARY ENTRIES =====")

    try:
        with open(FILE_NAME, "r") as file:
            content = file.read()

            if content:
                print(content)
            else:
                print("No diary entries found.")

    except FileNotFoundError:
        print("No diary entries found. Write your first entry!")

def search_entries():
    keyword = input("\nEnter keyword to search: ").lower()

    try:
        with open(FILE_NAME, "r") as file:
            entries = file.read()

            if keyword in entries.lower():
                print("\nMatching entries found:\n")

                lines = entries.split("-" * 40)

                for entry in lines:
                    if keyword in entry.lower():
                        print(entry)
                        print("-" * 40)
            else:
                print("No matching entries found.")

    except FileNotFoundError:
        print("Diary file does not exist yet.")

while True:
    print("\n===== DIGITAL DIARY =====")
    print("1. Write a new entry")
    print("2. View all entries")
    print("3. Search entries by keyword")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        add_entry()

    elif choice == "2":
        view_entries()

    elif choice == "3":
        search_entries()

    elif choice == "4":
        print("Thank you for using Digital Diary!")
        break

    else:
        print("Invalid choice! Please enter 1 to 4.")