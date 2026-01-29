from datetime import date
from storage import load_data, save_data

def add_log(hours, files, notes):
    data = load_data()

    entry = {
        "date": str(date.today()),
        "hours": hours,
        "files": files,
        "notes": notes
    }

    data.append(entry)
    save_data(data)
    print("✅ Coding activity logged successfully!")

def view_logs():
    data = load_data()

    if not data:
        print("No logs found.")
        return

    for entry in data:
        print("-" * 40)
        print(f"Date  : {entry['date']}")
        print(f"Hours : {entry['hours']}")
        print(f"Files : {', '.join(entry['files'])}")
        print(f"Notes : {entry['notes']}")