import os
import json

version = 0.4

def title():
    os.system("cls")
    print(f"""{"=" * 35}
PERSONAL KNOWLEDGE MANAGER - v{version}
{"=" * 35}""")

def main_screen():
    """Return to the home page with options"""
    title()
    print(f"""
1. Open Notes Library
2. Create New Note
3. Edit Exisiting Note
4. Delete Existing Note
5. Export Existing Notes
6. DEBUG - Print user_notes list
""")

def load_file_screen():
    while True:
        title()
        print(f"""
To load a previous notes file, paste it's filename now.
Else, press Enter to create a new program.
    """)
        load_file_screen_choice = input(">>>")
        if load_file_screen_choice == "":
            return False, None

        else:
            filename = load_file_screen_choice
            try:
                with open((filename + ".json"), 'r') as file:
                    data = json.load(file)
                    return True, data
            except FileNotFoundError:
                print("\nError: Invalid file name.")
        input("\n=Press any key to continue=\n")   


def display_notes():
    title()
    if not len(user_notes):
        print("\nNo existing notes\n")
        return
    for index, note in enumerate(user_notes, 1):
        print(f"({index}) Title: {note["note_title"]}")
        if note["note_body"]:
            print(f" ╚═ {note["note_body"]}\n") 


def create_note():
    title()
    note_title = input("\nEnter New Title: ")
    for note in user_notes:
        if note_title == note["note_title"]:
            print("\nInvalid Note: Already existing note with the same title.")
            return
    if not note_title:
        print("\nInvalid Note: Title can't be empty.")
        return
    elif len(note_title) > 20:
        print("\nInvalid Note: Title can't be longer than 20 characters.")
        return
    note_body = input("\nNote Body: ")
    if len(note_body) > 100:
        print("\nInvalid Note: Body can't be longer than 100 characters.")
        return
    user_notes.append({"note_title" : note_title, "note_body" : note_body})
    print("\nNote successfully created!")

def edit_note():
    
    print("3 selected")

def delete_note():
    title()
    delete_note_input = input("\nEnter the title/name of the note to delete.\nCapitalisation doesn't matter.\n\nNote name: ").lower()
    for note in user_notes:
        if note["note_title"].lower() == delete_note_input:
            user_notes.remove(note)
            print("\nNote successfully deleted.\n")
            break    
    else:
        print("\nError: Note not found.\n")   


def export_notes():
    title()
    export_notes_choice = input("Input a filename or press Enter to use the default filename: 'notes.json'.\n")
    if export_notes_choice == "":
        filename = "notes.json"
    else:
        filename = str(export_notes_choice + ".json")
    try:
        with open(filename, "x") as file:
            json.dump(user_notes, file, indent=4)
            print(f"Notes successfully exported as: {filename}")
    except FileExistsError:
        if input("Error: File Already Exists. Do you want to overwrite it? Y/N.\n").lower() == "y":
            with open(filename, "w") as file:
                json.dump(user_notes, file, indent=4)
                print(f"Notes successfully exported as: {filename}\n")
        else:
            return


user_notes = []

file_loaded, file_data = load_file_screen()

if file_loaded:
    user_notes = file_data
    input("\nFile successfully loaded. Press any key to continue.")
    

while True:
    main_screen()
    try:
        main_screen_choice = int(input(">>>"))

        if main_screen_choice not in (1, 2, 3, 4, 5, 6):
            raise ValueError

        elif main_screen_choice == 1:
            display_notes()

        elif main_screen_choice == 2:
            create_note()

        elif main_screen_choice == 3:
            edit_note()

        elif main_screen_choice == 4:
            delete_note()

        elif main_screen_choice == 5:
            export_notes()

        elif main_screen_choice == 6:
            print(user_notes)


    except ValueError:
        print("Invalid Input: Must be an integer between 1-5")


    input("=Press any key to continue=\n")    
        