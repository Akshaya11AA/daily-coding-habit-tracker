from tracker import add_log, view_logs

def show_menu():
    print("\n📌 Daily Coding Habit Tracker")
    print("1. Add today's coding log")
    print("2. View all logs")
    print("3. Exit")

def main():
    while True:
        show_menu()
        choice = input("Choose an option (1/2/3): ").strip()

        if choice == "1":
            try:
                hours = float(input("Hours spent coding today: "))

                files_input = input(
                    "Files worked on (comma separated, e.g. main.py, tracker.py): "
                )
                files = [f.strip() for f in files_input.split(",") if f.strip()]

                notes = input("Notes about today's work: ")

                add_log(hours, files, notes)

            except ValueError:
                print("❌ Please enter a valid number for hours.")

        elif choice == "2":
            view_logs()

        elif choice == "3":
            print("👋 Great job staying consistent. See you tomorrow!")
            break

        else:
            print("❌ Invalid choice. Please select 1, 2, or 3.")

if __name__ == "__main__":
    main()