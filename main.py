import os

version = 0.1

def main_screen():
    """Return to the home page with options"""
    os.system("cls")
    print(f"""{"=" * 35}
PERSONAL KNOWLEDGE MANAGER - v{version}
{"=" * 35}

1. Open Notes Library
2. Create New Note
3. Edit Exisiting Note
4. Delete Existing Note

""")





def display_notes():
    print("1 selected")

def create_note():
    print("2 selected")

def edit_note():
    print("3 selected")

def delete_note():
    print("4 selected")


while True:
    main_screen()
    try:
        main_screen_choice = int(input(">>>"))

        if main_screen_choice not in (1, 2, 3, 4):
            print("Invalid Input")
            continue
        if main_screen_choice == 1:
            display_notes()

        elif main_screen_choice == 2:
            create_note()

        elif main_screen_choice == 3:
            edit_note()

        elif main_screen_choice == 4:
            delete_note()


    except ValueError as e:
        print(f"Invalid Input: {e}")


    if input("Press Enter to Continue") == "":
        continue
    
        