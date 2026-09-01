import os
import json
import time
import uuid


version = "1.2.2"


class Settings():

    def __init__(self, autosave=True, autosave_file_name="notes", default_file_extension=".json", max_title=40, max_body=100, capitalisation=True):

        self.autosave = autosave

        self.autosave_file_name = autosave_file_name

        self.default_file_extension = default_file_extension
        
        self.capitalisation = capitalisation

        self.max_title = max_title

        self.max_body = max_body

        self.total_settings = 6

    def toggle(self, setting):

        setattr(self, setting, not getattr(self, setting))

        print(f"\nSetting: '{setting}' is now [{self.setting_state(setting)}]")

    def setting_state(self, setting):

        return 'ON' if getattr(self, setting) else 'OFF'

    def __str__(self):

        return f"""
Enter the index of the setting you want to change:\n

1. Autosave Notes [{self.setting_state("autosave")}]
2. Autosave Default File Name [{self.autosave_file_name}]
3. Default File Extension [{self.default_file_extension}]
4. Maximum Note Title Length [{self.max_title}]
5. Maximum Note Body Length [{self.max_body}]
6. Auto Capitalisation of Note Titles [{self.setting_state("capitalisation")}]

Press Enter twice to return.
"""


class Note():

    def __init__(self, title, body="", id=None, created=None, modified=None):

        self._validate_title(title)

        self.title = title

        self._validate_body(body)
        
        self.body = body

        if not id:

            self.id = generate_id()
            
        else:

            self.id = id

        if not created:

            self.created = get_time()

        else:

            self.created = created

        if not modified:

            self.modified = self.created

        else:

            self.modified = modified

    def _validate_title(self, new_title):

        invalid = False

        if not new_title:
        
            print(f"\nError: Invalid title.")

            invalid = True
        
        elif len(new_title) > user_settings.max_title:

            print(f"\nError: Invalid title length: {len(new_title) - user_settings.max_title} character(s) too long.")

            invalid = True

        elif not new_title.strip():

            print(f"\nError: A title must contain characters.")

            invalid = True

        if invalid:

            raise NameError

    def update_title(self, new_title):

        self._validate_title(new_title)

        self.title = new_title

        self.modified = get_time()

        return

    def _validate_body(self, new_body):

        invalid = False

        if len(new_body.strip()) > user_settings.max_body:

            print(f"\nError: Invalid Note Boy length: {len(new_body) - user_settings.max_body} character(s) too long.")

            invalid = True

        if invalid:

            raise TypeError

    def update_body(self, new_body, update_modified=True):

        self._validate_body(new_body)

        self.body = new_body

        if update_modified:

            self.modified = get_time()

        return

    @classmethod
    def from_file_data(cls, data):

        note = cls.__new__(cls)

        note.title = data["title"]
        note.body = data["body"]
        note.id = data["id"]
        note.created = data["created"]
        note.modified = data["modified"]

        return note
        
    def __str__(self):

        if user_settings.capitalisation:

            return f"{generate_note_title(self.title):<20} C: {self.created}, M: {self.modified}\n{self.body}\nNote ID: {self.id}\n"

        return f"{generate_note_title(self.title):<20} C: {self.created}, M: {self.modified}\n{self.body}\nNote ID: {self.id}\n"




def generate_note_title(note_title):

    note_title_length = len(note_title)

    if note_title_length >= 20:

        output = note_title[:17] + "..."

    else:

        output = note_title

    if user_settings.capitalisation:

        output.capitalize()

    return output


def generate_id():

    return str(uuid.uuid4())


def get_time():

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
6. Search 
7. Settings""")


def load_file_screen():

    while True:

        file_loaded = False

        header()

        print(f"""
To load a previous notes file, enter its filename.
If no file extension is provided, '.json' will be assumed automatically.
Press Enter without typing a filename to start with a new notes file.
    """)
        
        load_file_filename = input(">>>")

        if load_file_filename == "":

            return Settings()

        else:

            if "." not in load_file_filename:

                load_file_filename += ".json"

            if load_file_filename.endswith("."):

                load_file_filename += ".json"

            try:

                with open((load_file_filename), "r") as file:

                    file_data = json.load(file)
                    
                    file_loaded = True
                
            except FileNotFoundError:

                print("\nError: Invalid file name.") 

        if file_loaded:

            try:

                for object in file_data[:-1]:

                    user_notes.append(Note.from_file_data(object))

                for attrribute in file_data[-1:]:

                    user_settings = Settings(attrribute["autosave"], attrribute["autosave_file_name"], attrribute["default_file_extension"], attrribute["max_title"], attrribute["max_body_length"], attrribute["capitalisation"])

                input("\nFile successfully loaded. Press any key to continue.")

                return user_settings

            except KeyError:

                print("\nError: Invalid File for this version")

        input("\nPress Enter to continue\n")


def settings_save_data():

    return {
"autosave" : user_settings.autosave,
"autosave_file_name" : user_settings.autosave_file_name,
"default_file_extension" : user_settings.default_file_extension,
"max_title" : user_settings.max_title,
"max_body_length" : user_settings.max_body,
"capitalisation" : user_settings.capitalisation
}


user_notes = []

user_settings = load_file_screen()


def open_note(note_object):

    header()

    print(f"""
\033[1m{note_object.title.center((35 - len(note_object.title) // 2))}\033[0m

{note_object.body}

Created: {note_object.created}
Last Modified: {note_object.modified}

""")

    open_note_choice = input("[1. Edit] [2. Delete] [3. Close]\n")

    if open_note_choice not in ("1", "2"):

        return

    if open_note_choice == "1":

        edit_note(note_object)

    if open_note_choice == "2":

        delete_note(note_object)

    return


def select_note(notes_list=user_notes):

    header()

    if not notes_list:

        print("\nNo notes saved.")
        return False, None

    else:

        print(f"Showing {len(notes_list)} notes.\n")

        for index, object in enumerate(notes_list, 1):

            print(f"({index}) {object}")

        selection_choice = input(f"Press Enter to return or select a note by typing it's number: ")

        if selection_choice == "":
            
            return False, ""

        try:

            selection_choice = int(selection_choice)

        except Exception:

            print("\nError: Choice must be an integer.")

            return False, None                     

        if selection_choice > len(notes_list) or selection_choice < 1:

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

        except NameError:

            continue

        except TypeError:

            continue


    while True:

        new_note_body = input("\nEnter note body: ")

        try:

            new_note.update_body(new_note_body, False)

            break

        except TypeError:

            continue  


    print("\nNote successfully created.")

    user_notes.append(new_note)

    autosave_notes()
            

def edit_note(note_object):

    if not note_object:

        valid, selection_choice = select_note()

        if not valid:

            return
        
        selected_note = user_notes[selection_choice]    

    else:

        selected_note = note_object

    header()

    edit_note_choice = input("""
What would you like to edit:

1 | Note Title
2 | Note Body
3 | Note Title & Note Body
""")

    try:

        edit_note_choice = int(edit_note_choice)

        if edit_note_choice not in (1, 2, 3):

            raise TypeError

        if edit_note_choice in (1, 3):

            while True:

                new_title = input("Enter new note title: ")

                try:

                    selected_note.update_title(new_title)  

                    break 

                except NameError:

                    continue

        if edit_note_choice in (2, 3):

            while True:

                new_body = input("Enter new note body: ")

                try:

                    selected_note.update_body(new_body)

                    break

                except TypeError:

                    continue

        autosave_notes()

    except TypeError:

        print("Invalid choice")


def delete_note(note_object):

    if not note_object:

        valid, selection_choice = select_note()

        if not valid:
        
                return

        user_notes.pop(selection_choice)

    else:

        selection_choice = note_object

        user_notes.remove(selection_choice)

    print("\nNote successfully removed.")

    autosave_notes()


def export_notes():

    header()

    if len(user_notes) >= 1:

        export_notes_filename = input("Input a filename or press Enter to use the default filename: 'notes.json'.\n")

        if export_notes_filename == "":
            filename = "notes" + user_settings.default_file_extension

        else:
            filename = export_notes_filename + user_settings.default_file_extension

        export_note_list = []

        for object in user_notes:

            export_note_list.append(
                {
                    "title" : object.title,
                    "body" : object.body,
                    "id" : object.id,
                    "created" : object.created,
                    "modified" : object.modified

                }
            )

        export_note_list.append(
            settings_save_data()
        )

        try:

            with open(filename, "x") as file:
                json.dump(export_note_list, file, indent=4)

                print(f"\nNotes successfully exported as: {filename}")

        except FileExistsError:

            if input("\nError: File Already Exists. Do you want to overwrite it? Press Enter to confirm, otherwise press any other key.\n") == "":

                with open(filename, "w") as file:
                    json.dump(export_note_list, file, indent=4)

                    print(f"Notes successfully exported as: {filename}\n")

            else:
                print("\nFile Export Cancelled.\n")

    else:

        print("\nNo notes saved.")


def search_notes():

    header()

    if user_notes:

        possible_notes = []

        search_notes_choice = input("\nEnter title to search for: ")

        if search_notes_choice == "":

            print("Invalid Search Term")

            return

        for object in user_notes:

            if search_notes_choice.lower() in object.title.lower():

                possible_notes.append(object)       
                print(possible_notes)     

        valid, note_index = select_note(possible_notes)

        if valid:

            open_note(possible_notes[note_index])

    else:

        print("\nNo notes saved.")


def open_settings():

    header()

    print(user_settings)

    open_settings_choice = input("\n>>>")

    if open_settings_choice == "":

        return


    try:

        open_settings_choice = int(open_settings_choice)

        amount_of_settings = [i for i in range(1, user_settings.total_settings + 1)]

        if open_settings_choice not in amount_of_settings:

            raise Exception

        elif open_settings_choice == 1:

            user_settings.toggle("autosave")

        elif open_settings_choice == 2:

            new_autosave_file_name = input("\nType the new file name: ")

            print(f"\nFile name changed. {user_settings.autosave_file_name} -> {new_autosave_file_name}")

            user_settings.autosave_file_name = new_autosave_file_name

            return 

        elif open_settings_choice == 3:

            new_default_file_extension_choice = input("\nType the new default file extension: ")

            print(f"\nDefault file extension changed: {user_settings.default_file_extension} -> {new_default_file_extension_choice}")

            user_settings.default_file_extension = new_default_file_extension_choice

            return
            
        elif open_settings_choice == 4:

            try:

                new_max_title = int(input("\nEnter new max note title length: "))

            except TypeError:

                print("\nInvalid Input: Must be an integer")

                return

            print(f"\nMax length of Note title changed: {user_settings.max_title} -> {new_max_title}")

            user_settings.max_title = new_max_title

        elif open_settings_choice == 5:

            try:

                new_max_body = int(input("\nEnter new max note body length: "))

            except TypeError:

                print("\nInvalid Input: Must be an integer")

                return

            print(f"\nMax length of Note body changed: {user_settings.max_body} -> {new_max_body}")

            user_settings.max_body = new_max_body

        elif open_settings_choice == 6:

            user_settings.toggle("capitalisation")

        autosave_notes()


        
    except Exception:

        print("Invalid Choice")

        return


def autosave_notes():

    if user_settings.autosave:

        if len(user_notes) >= 0:

            export_note_list = []

            for object in user_notes:

                export_note_list.append(
                    {
                        "title" : object.title,
                        "body" : object.body,
                        "id" : object.id,
                        "created" : object.created,
                        "modified" : object.modified

                    }
                )

            export_note_list.append(
               settings_save_data() 
            )


            filename = user_settings.autosave_file_name + user_settings.default_file_extension
            
            with open(filename, "w") as file:
                json.dump(export_note_list, file, indent=4)

                print(f"\n(AUTOSAVE) Save exported as: {filename}")


    else:

        return


while True:

    main_screen_prompt()

    try:

        main_screen_choice = int(input(">>>"))

        if main_screen_choice not in (1, 2, 3, 4, 5, 6, 7):

            raise ValueError

        elif main_screen_choice == 1:

            valid, note_index = select_note()

            if valid:

                note_object = user_notes[note_index]

                open_note(note_object)

            if note_index == "":
            # ^ To avoid pressing enter twice
                continue

            

        elif main_screen_choice == 2:

            create_note()

        elif main_screen_choice == 3:

            edit_note(None)

        elif main_screen_choice == 4:

            delete_note(None)

        elif main_screen_choice == 5:

            export_notes()

        elif main_screen_choice == 6:

            search_notes()

        elif main_screen_choice == 7:

            open_settings()


    except ValueError:

        print("\nError: Must be an integer between 1-7")

    input("\n=Press any Enter to continue=\n")
