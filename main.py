#controls user interaction and delegates logic to the manager.
#this helps to run the project

from manager import CodeRepositoryManager

def show_menu():
    print("\nIntelligent Code Repository Manager")
    print("1. Add Snippet")
    print("2. Search Snippet")
    print("3. Autocomplete")
    print("4. Update Snippet")
    print("5. Undo")
    print("6. Redo")
    print("7. Recent Snippets")
    print("8. Popular Snippets")
    print("9. Add Dependency")
    print("10. Check Delete Safety")
    print("11. Delete snippet")
    print("12. Save to file")
    print("13. Load from file")
    print("14. Clear Storage File")
    print("15. Reset Everything")    
    print("0. Exit")


def main():
    manager=CodeRepositoryManager()
    
    print("loading existing data...")
    success,message=manager.load_from_file()
    if success:
        print(message)
    else:
        print("starting fresh (no previous data found)")
        
    while True:
        show_menu()
        choice=input("enter choice(1 or 2 or 3 etc.): ")
        
        if choice == "1":
            name=input("snippet name: ")
            code=input("snippet code: ")
            tags_input=input("Tags(comma separated): ")
            tags = [tag.strip() for tag in tags_input.split(",")] if tags_input.strip() else []
            try:
                snippet=manager.add_snippet(name,code,tags)
                print("Added: ",snippet)
            except Exception as e:
                print(f"Error adding snippet: {e}")
                
        elif choice == "2":
            try:
                sid=int(input("snippet ID: "))
                snippet=manager.search_snippet(sid)
                if snippet:
                    print(f"\n--- Snippet Details ---")
                    print(f"ID: {snippet.snippet_id}")
                    print(f"Name: {snippet.name}")
                    print(f"Tags: {', '.join(snippet.tags)}")
                    print(f"Code:\n{snippet.code}")
                    print(f"Created: {snippet.created_at}")
                    print(f"Updated: {snippet.updated_at}")
                    print(f"Usage Count: {snippet.usage_count}")
                else:
                    print("Not found")
            except ValueError:
                print("Error: Please enter a valid number")
                continue
                
        elif choice == "3":
            prefix=input("prefix: ")
            suggestions = manager.autocomplete(prefix)
            if suggestions:
                print("Matching Snippets:")
                for snippet in suggestions:
                    print(f"  ID: {snippet.snippet_id}, Name: {snippet.name}, Tags: {snippet.tags}")
            else:
                print("No matches found")
                
        elif choice == "4":
            try:
                sid = int(input("Snippet ID: "))
                code = input("New code: ")
                manager.update_snippet(sid, code)
                print("Snippet updated")
            except ValueError:
                print("Error: Please enter a valid number")
                continue
        
        elif choice == "5":
            manager.undo()
            print("Undo done")

        elif choice == "6":
            manager.redo()
            print("Redo done")

        elif choice == "7":
            print("Recent:", manager.get_recent_snippet())

        elif choice == "8":
            top = manager.get_popular_snippets()
            for count, snippet in top:
                print(f"{snippet.name} -> used {count} times")

        elif choice == "9":
            try:
                f = int(input("From snippet ID: "))
                t = int(input("To snippet ID: "))
                manager.add_dependency(f, t)
                print("Dependency added")
            
            except ValueError:
                print("Error: Please enter a valid number")
                continue

        elif choice == "10":
            try:
                sid = int(input("Snippet ID: "))
                print("Safe to delete:", manager.can_delete(sid))
            
            except ValueError:
                print("Error: Please enter a valid number")
                continue
            
        elif choice == "11":
            try:
                sid=int(input("snippet id to delete: "))
                success, message = manager.delete_snippet(sid)
                print(message)
            except ValueError:
                print("Error: Please enter a valid number")
                continue
            
        elif choice == "12":
            success,message= manager.save_to_file()
            print(message)
            
        elif choice == "13":
            success,message=manager.load_from_file()
            print(message)
            
        elif choice == "14":
            confirm = input("Are you sure you want to delete all saved data? (yes/no): ")
            if confirm.lower() == "yes":
                success, message = manager.clear_storage()
                print(message)
            else:
                print("Operation cancelled")

        elif choice == "15":
            confirm = input("⚠️  WARNING: This will delete ALL snippets from memory AND storage. Continue? (yes/no): ")
            if confirm.lower() == "yes":
                success, message = manager.reset_all()
                if success:
                    print("All data cleared from memory and storage")
                else:
                    print(f"{message}")
            else:
                print("Operation cancelled")
                
        elif choice == "0":
            print("Saving data...")
            success, message = manager.save_to_file()
            print(message)
            print("Exiting...")
            break
        
if __name__ == "__main__":
    main()