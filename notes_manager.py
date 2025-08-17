import json
import os 
FILENAME = "notes.json"

def load_notes():
    if os.path.exists(FILENAME):
        with open(FILENAME,"r") as file:
            return json.load(file)
        return[]
    def save_notes(notes):
        with open(FILENAME,"w") as file :
            json.dump(notes,file,indent=4)
            
            
            #add note
            def add_note():
                notes = load_notes()
                title = input ("Enter note title:")
                content = input("Enter note content:")
                notes.append({"title": title, "content": content})
                save_notes(notes)
                print("note added successfully!")
                
                
                # list notes 
                def list_notes():
                    notes = load_notes()
                    if not notes:
                        print("No notes found.")
                    else:
                        for i, note in enumerate(notes,start=1):
                            print(f"{i}.{note['title']} - {note['content']}")
                            
                            
                            # search note 
                            def search_note():
                                notes = load_notes()
                                keyword = input("Enter keyword to search:")
                                found = False
                                for note in notes:
                                    if keyword.lower()in note['title'].lower() or keyword.lower() in note['content'].lower():
                                        print(f"found:{note['title']} - {note['content']}")
                                        found = True
                                        
                                        if not found:
                                            print("No matching note found.")
                                            
                                            # delete note 
                                            def delete_note():
                                                notes = load_notes()
                                                list_notes()
                                                if notes:
                                                    index = int(input("Enter note number to delete:")) - 1
                                                    
                                                if 0 <= index < len(notes):
                                                    removed = notes.pop(index)
                                                    save_notes(notes)
                                                    print(f"deleted:{removed['title']}")
                                                else:
                                                    print("invalid note number.")
                                                    
                                                    # Menu
                                                    def mmain():
                                                        while True:
                                                            print("\n CLI Notes Manager")
                                                            print("1. Add Note")
                                                            print("2. List Note")
                                                            print("3.Search Note")
                                                            print("4.Delete Note")
                                                            print("5.Exit")
                                                            choice = input("Choose an option:")
                                                            if choice == "1":
                                                                add_note()
                                                            elif choice == "2":
                                                                list_notes()
                                                            elif choice == "3":
                                                                search_note
                                                            elif choice =="4":
                                                                delete_note()
                                                            elif choice == "5":
                                                                print("Exiting Notes Manager .")
                                                                break
                                                            else:
                                                                print("Invalid choice,try again.")
                                                                if __name__ == "_main_":
                                                                    mmain()