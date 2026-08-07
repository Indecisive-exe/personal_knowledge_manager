import os
import json
import time
import uuid

version = 0.8


class Note():

    def __init__(self, title, body="", id=None, created=None, modified=None):

        if not self._validate_title(title):

            raise Exception

        self.title = title
        
        self.body = body

        if not id:

            self.id = generate_id()
            
        else:

            self.id = id

        if not created:

            self.created = current_time()

        else:

            self.created = created

        if not modified:

            self.modified = self.created

        else:

            self.modified = modified

    def _validate_title(self, new_title):

        if not new_title:
        
            print(f"\nError: Invalid title.")
            return False
        
        if len(new_title) > 40:

            print(f"\nError: Invalid title length: {len(new_title) - 40} character(s) too long.")
            return False

        if new_title.strip() == "":

            print(f"\nError: A title must contain characters.")
            return False

        return True

    def update_title(self, new_title):

        if self._validate_title(new_title):

            self.title = new_title

            self.modified = current_time()

        else:

            return

    def _validate_body(self, new_body):

        if len(new_body) > 100:

            print(f"\nError: Invalid body length. {len(new_body) - 100} character(s) too long.")
            return False

        return True

    def update_body(self, new_body):

        self.modified = current_time()

        self.body = new_body

        return True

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
1. Open Notes Library
2. Create New Note
3. Edit Exisiting Note
4. Delete Existing Note
5. Export Existing Notes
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

    header()

    if not user_notes:

        print("No notes saved.")
        return False

    print(f"Showing {len(user_notes)} notes.\n")

    for index, object in enumerate(user_notes, 1):

        print(f"({index}) {object}")

    return True


def select_note():

    if display_notes():

        selection_choice = input(f"Select a note by typing it's number: ")

        try:

            selection_choice = int(selection_choice)

        except Exception:

            print("\nError: Choice must be an integer.")
            return False, None                     

        if selection_choice > len(user_notes) or selection_choice < 1:

            print("\nError: Choice outside bounds.")
            return False, None


        selection_choice -= 1

        return True, selection_choice


def create_note():

    header()

    while True:

        new_note_title = input("\nEnter note title: ")

        try:    

            new_note = Note(new_note_title)

            break

        except Exception:

            continue


    new_note_body = input("\nEnter note body: ")

    new_note.update_body(new_note_body)

    print("\nNote successfully created.")

    user_notes.append(new_note)

            

def edit_note():

    valid, selection_choice = select_note()

    if not valid:

        return

    header()

    edit_note_choice = input("""
What would you like to edit:

1 | Note Title
2 | Note Body
3 | Note Title & Note Body
""")

    selected_note = user_notes[selection_choice]

    if edit_note_choice in ("1", "3"):

        new_title = input("Enter new note title: ")

        selected_note.update_title(new_title)

    if edit_note_choice in ("2", "3"):

        new_body = input("Enter new note body: ")

        selected_note.update_body(new_body)


def delete_note():

        valid, selection_choice = select_note()

        if not valid:

            return

        user_notes.remove(user_notes[selection_choice])

        print("\nNote successfully removed.")
        return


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

        print("\nError: Must be an integer between 1-5")

    input("\n=Press any key to continue=\n")
