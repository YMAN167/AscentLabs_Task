import random
playlist = [
    "Shape of You",
    "Perfect",
    "Believer",
    "Let Her Go",
    "Counting Stars"
]

while True:
    print("\n===== PLAYLIST ORGANIZER =====")
    print("1. View Playlist")
    print("2. Add Song")
    print("3. Remove Song")
    print("4. Shuffle Playlist")
    print("5. Sort Playlist")
    print("6. Find Longest Song Title")
    print("7. Exit")

    choice = input("\nEnter your choice (1-7): ")

    if choice == "1":
        print("\nYour Playlist:")
        if playlist:
            for song in playlist:
                print("-", song)
        else:
            print("Playlist is empty!")

    elif choice == "2":
        song = input("Enter song name to add: ")
        playlist.append(song)
        print(song, "added successfully!")

    elif choice == "3":
        song = input("Enter song name to remove: ")
        if song in playlist:
            playlist.remove(song)
            print(song, "removed successfully!")
        else:
            print("Song not found!")

    elif choice == "4":
        random.shuffle(playlist)
        print("Playlist shuffled successfully!")

    elif choice == "5":
        playlist.sort()
        print("Playlist sorted alphabetically!")

    elif choice == "6":
        if playlist:
            longest = max(playlist, key=len)
            print("Longest song title:", longest)
            print("Number of characters:", len(longest))
        else:
            print("Playlist is empty!")

    elif choice == "7":
        print("Thank you for using Playlist Organizer!")
        break

    else:
        print("Invalid choice! Please enter 1 to 7.")