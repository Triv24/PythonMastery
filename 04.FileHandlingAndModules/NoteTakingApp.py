import os

def display():
    print("\nNote Taking App")
    print("1. View Notes")
    print("2. Add Note")
    print("3. Delete Note")
    print("4. Exit")

def add_note():
    note_title = input("Enter Title of the note :\n")
    note_content = input("Enter Content of the note :\n")

    notes_dir = 'notes'
    if not os.path.exists(notes_dir):
        os.makedirs(notes_dir)

    note_path = os.path.join(notes_dir, f"{note_title}.txt")
    with open(note_path, 'a') as file :
        file.write(f"{note_content}\n")
    print(f"Note : {note_title} added successfully...")

def view_notes():
    print("\nExisting Notes : ")
    notes_dir = 'notes'
    if not os.path.exists(notes_dir):
        print("No notes available...")
        return
    for file_name in os.listdir(notes_dir):
        with open(os.path.join(notes_dir, file_name), 'r') as file :
            content = file.read()
            print(f"Title : {file_name} \nContent : {content} \n")
            print("\n")

def delete_note():
    note_title = input("Enter the title of note to be deleted :")
    notes_dir = 'notes'
    note_path = os.path.join(notes_dir, f"{note_title}.txt")

    if os.path.exists(notes_dir):
        os.remove(note_path)
        print(f"Note : {note_title} deleted successfully...")
    else :
        print(f"Note : {note_title} not found!")

def exit():
    notes_dir = 'notes'
    if os.path.exists(notes_dir):
        for file_name in os.listdir(notes_dir):
            os.remove(os.path.join(notes_dir, file_name))

        os.rmdir(notes_dir)
        print("Exiting the app...")
    else :
        print("Exiting the app...")

def main():
    while True :
        display()
        choice = input("Enter your choice : ")
        match choice :
            case '1' :
                view_notes()
            case '2' :
                add_note()
            case '3' :
                delete_note()
            case '4' :
                exit()
                return
            case _ :
                print("Invalid choice!")

main()