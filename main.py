import os
import json
import time
import uuid

version = 0.6


class Note():
    def __init__(self, id=None, title="", body="", created=None, modified=None):

        if not id:
            self.id = generate_id()
        else:
            self.id = id

        self.title = title

        self.body = body

        if not created:
            self.created = current_time()
        else:
            self.created = created

        if not modified:
            self.modified = self.created

        else:
            self.modified = modified


    def change_title(self, new_title):

        if not new_title:

            print(f"Error: Invalid title.")
            return
        
        if len(new_title) > 40:

            print(f"Error: Invalid title length: {len(new_title) - 40} character(s) too long.")
            return


        self.title = new_title

    def change_body(self, new_body):

        if len(new_body) > 100:

            print(f"Error: Invalid body length. {len(new_body) - 100} character(s) too long.")
            return

        self.body = new_body

    def __str__(self):

        return f"{self.title.capitalize():<25} C: {self.created}, M: {self.modified}\n{self.body}\nNote ID: {self.id}\n"





def generate_id():

    return str(uuid.uuid4())


def current_time():

    return time.strftime("%H:%M:%S")


def header():

    os.system("cls")

    print(f"""{"=" * 35}
PERSONAL KNOWLEDGE MANAGER - v{version}
{"=" * 35}""")
    

def main_screen_prompt():

    header()

    print(f"""
1. Error: Open Notes Library
2. Create New Note
3. Error: Edit Exisiting Note
4. Error: Delete Existing Note
5. Export Existing Notes
6. DEBUG - Print user_notes list
""")


def load_file_screen():

    while True:

        header()

        print(f"""
To load a previous notes file, paste it's filename now.
Else, press Enter to create a new program.
    """)
        
        load_file_filename = input(">>>")

        if load_file_filename == "":

            return False, None

        else:

            try:

                with open((load_file_filename + ".json"), "r") as file:
                    data = json.load(file)
                    return True, data
                
            except FileNotFoundError:

                print("\nError: Invalid file name.")

        input("\n=Press any key to continue=\n")


def display_notes():
    print("Error")
    return
    header()
    if not len(user_notes):
        print("\nNo existing notes\n")
        return
    for index, note in enumerate(user_notes, 1):
        print(f"({index}) Title: {note["note_title"]}")
        if note["note_body"]:
            print(f" ╚═ {note["note_body"]}")
        print(f"Created: {note["created"]}")
        print(f"Last Modified: {note["modified"]}\n")


def create_note():

    header()

    new_note_title = input("\nEnter note title: ")

    new_note_body = input("\nEnter note body: ")

    new_note = Note()

    new_note.change_title(new_note_title)

    if new_note_body:

        new_note.change_body(new_note_body)

    print("\nNote successfully created.")

    user_notes.append(new_note)


def edit_note():
    print("Error")
    return
    header()
    edit_note_choice = input(
        "\nEnter the title/name of the note to edit.\nCapitalisation doesn't matter.\n\nNote name: "
    )
    for note in user_notes:

        if note["note_title"].lower() == edit_note_choice:

            header()
            print("\nNote successfully opened.\n")

            print(f"Title: {note["note_title"]}")

            if note["note_body"]:
                print(f"Body: {note["note_body"]}\n")

            else:
                print("Body: N/A\n")

            while True:
                print("To edit a section of the note, please type the number of the section from the list below:")
                print("""\n1. Title\n2. Body""")
                edit_note_choice_section = input("\n>>>")
                if edit_note_choice_section in ("1", "2"):
                    break
                else:
                    print("\nInvalid Input\n")


            if edit_note_choice_section == "1":
                print("Title selected")
                new_title = input("\nPlease type the replacement title for this note: ")
                try:
                    temp_title = note["note_title"]
                    note["note_title"] = new_title
                    print(f"Note Title successfully changed: {temp_title} -> {new_title}")

                except Exception as e:
                    print(f"Error: Invalid Title {e}")

            elif edit_note_choice_section == "2":
                print("Body selected")
                new_body = input("\nPlease type the replacement body for this note: ")
                try:
                    temp_body = note["note_body"]
                    note["note_body"] = new_body
                    print(f"Note Body successfully changed: {temp_body} -> {new_body}")

                except Exception as e:
                    print(f"Error: Invalid Body {e}")

            note["modified"] = current_time()
            return
            # new inputs need to be checked under the same criteria as the original ones
            # setup a class function __str__ for printing a note
    else:
        print("\nError: Note not found.\n")


def delete_note():
    print("Error")
    return
    header()
    delete_note_choice = input(
        "\nEnter the title/name of the note to delete.\nCapitalisation doesn't matter.\n\nNote name: "
    ).lower()
    for note in user_notes:
        if note["note_title"].lower() == delete_note_choice:
            user_notes.remove(note)
            print("\nNote successfully deleted.\n")
            break
    else:
        print("\nError: Note not found.\n")


def export_notes():

    header()

    export_notes_filename = input("Input a filename or press Enter to use the default filename: 'notes.json'.\n")

    if export_notes_filename == "":
        filename = "notes.json"

    else:
        filename = str(export_notes_filename + ".json")

    export_note_list = []

    for object in user_notes:

        export_note_list.append(
            {
                "id" : object.id,
                "title" : object.title,
                "body" : object.body,
                "created" : object.created,
                "modified" : object.modified

            }
        )

    try:

        with open(filename, "x") as file:
            json.dump(export_note_list, file, indent=4)

            print(f"Notes successfully exported as: {filename}")

    except FileExistsError:

        if input("Error: File Already Exists. Do you want to overwrite it? Press Enter to confirm, otherwise press any other key.\n") == "":

            with open(filename, "w") as file:
                json.dump(export_note_list, file, indent=4)

                print(f"Notes successfully exported as: {filename}\n")

        else:
            print("\nFile Export Cancelled.\n")
            return


user_notes = []

file_loaded, file_data = load_file_screen()

if file_loaded:

    for object in file_data:

        user_notes.append(Note(object["id"], object["title"], object["body"], object["created"], object["modified"]))

    input("\nFile successfully loaded. Press any key to continue.")


while True:
    main_screen_prompt()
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

            for object in user_notes:
                print(object)


    except ValueError:
        print("\nInvalid Input: Must be an integer between 1-5")

    input("\n=Press any key to continue=\n")
