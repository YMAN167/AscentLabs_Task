slang_dictionary = {
    "Bro": "A close friend or buddy",
    "Lit": "Something exciting or amazing",
    "Bunk": "Skipping a class or lecture",
    "Fresher": "A first-year college student",
    "Chill": "Relax or take it easy",
    "Scene": "A plan or situation",
    "Vibe": "The mood or atmosphere",
    "Proxy": "Marking attendance for an absent friend"
}

while True:
    print("\n===== CAMPUS SLANG DICTIONARY =====")
    print("1. Search for a slang word")
    print("2. Add a new slang word")
    print("3. Display all slang words")
    print("4. Exit")

    choice = input("\nEnter your choice (1-4): ")

    if choice == "1":
        word = input("Enter slang word to search: ")

        found = False

        for slang in slang_dictionary:
            if slang.lower() == word.lower():
                print("Meaning:", slang_dictionary[slang])
                found = True
                break

        if not found:
            print("Slang word not found!")

    elif choice == "2":
        word = input("Enter new slang word: ").strip()
        meaning = input("Enter its meaning: ").strip()

        if word and meaning:
            slang_dictionary[word] = meaning
            print("New slang word added successfully!")
        else:
            print("Word and meaning cannot be empty!")

    elif choice == "3":
        print("\nAll Campus Slang Words:")

        for word, meaning in slang_dictionary.items():
            print(word, ":", meaning)

    elif choice == "4":
        print("Thank you for using Campus Slang Dictionary!")
        break

    else:
        print("Invalid choice! Please enter 1 to 4.")