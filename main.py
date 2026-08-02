import os
import json

version = 0.2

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
            print(filename)
            try:
                with open((filename + ".json"), 'r') as file:
                    data = json.load(file)
                    return True, data
                break
            except FileNotFoundError:
                print("Error: Invalid File Name")
            #except ValueError:
                #print('Invalid configuration format')
        input("\n=Press any key to continue=\n")   


def display_notes():
    print("1 selected")
    for index, note_name in enumerate(user_notes):
        print(f"{index} - {note_name}\n")


def create_note():
    print("2 selected")

def edit_note():
    print("3 selected")

def delete_note():
    print("4 selected")

def export_notes():
    print("5 selected")



user_notes = {}

file_loaded, file_data = load_file_screen()

if file_loaded:
    user_notes = file_data
    print("File successfully loaded:")
    print(user_notes)
    input("Press any key to continue")
    

while True:
    main_screen()
    try:
        main_screen_choice = int(input(">>>"))

        if main_screen_choice not in (1, 2, 3, 4, 5):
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


    except ValueError:
        print("Invalid Input: Must be an integer between 1-5")


    input("\n=Press any key to continue=\n")    
        