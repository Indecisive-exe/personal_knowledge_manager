## Version History


### v1.2.3
- Small UI Improvements
- Smaller and more coordinated interfaces
- Enter no longer needs to be inputted twice to escape for better ease of use 

### v1.2.2
- Fixed notes loading to function before user_settings has been initialised
- Added Note.from_saved_data() class method to bypass the validation
- Elipses added if a note title is longer than 17 characters

### v1.2.1
- Loading a file assumes ".json" unless a file extension is provided
- Title length setting is functional, whoops

### v1.2.0
- Finished the Settings class
- 6 Editable Settings: 
1. Autosave Notes 
2. Autosave Default File Name
3. Default File Extension 
4. Maximum Note Title Length
5. Maximum Note Body Length 
6. Auto Capitalisation of Note Titles

### v1.1.1
- Autosave can now be disabled 
- Added Note body validation
- Max Body Length validation works, but the length cant be adjusted yet
- Modified time and Created time are now identical when a new note is created
- Refactored the file loading screen to handle invalid files

### v1.1.0
- Created Settings Class
- Settings Screen
- Autosave and Capitalisation Features

### v1.0.1
- Refactored Search function
- Select_note() now requires a list of note objects, default is user_notes
