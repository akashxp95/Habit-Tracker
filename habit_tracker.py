import json
import os
import datetime

DATA_FILE = "habits.json"

def load_data():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

def add_habit(name):
    data = load_data()
    data.append({"name": name, "streak": 0, "last_done": None})
    save_data(data)
    print(f"✅ Added new habit: {name}")

def list_habits():
    data = load_data()
    if not data:
        print("No habits found. Add one using 'python habit_tracker.py add <habit_name>'")
        return
    print("\nYour Habits:\n")
    for i, h in enumerate(data, 1):
        print(f"{i}. {h['name']} — streak: {h['streak']} days (last done: {h['last_done'] or 'never'})")

def complete_habit(index):
    data = load_data()
    if 0 <= index < len(data):
        today = str(datetime.date.today())
        habit = data[index]
        if habit["last_done"] == today:
            print("⚠️ Already marked complete today.")
            return
        habit["streak"] += 1
        habit["last_done"] = today
        save_data(data)
        print(f"🎯 Great job! Streak for '{habit['name']}' is now {habit['streak']} days.")
    else:
        print("Invalid index.")

def reset_habits():
    save_data([])
    print("🔄 All habits cleared.")

def main():
    import sys
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python habit_tracker.py add <habit_name>")
        print("  python habit_tracker.py list")
        print("  python habit_tracker.py done <index>")
        print("  python habit_tracker.py reset")
        return

    cmd = sys.argv[1]
    if cmd == "add" and len(sys.argv) >= 3:
        add_habit(" ".join(sys.argv[2:]))
    elif cmd == "list":
        list_habits()
    elif cmd == "done" and len(sys.argv) == 3:
        complete_habit(int(sys.argv[2]) - 1)
    elif cmd == "reset":
        reset_habits()
    else:
        print("Invalid command or arguments.")

if __name__ == "__main__":
    main()
