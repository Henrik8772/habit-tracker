from models import HabitManager, DailyHabit, WeeklyHabit, LimitHabit, MoodLog
from datetime import date


def show_habits(habit_manager):
    habits = habit_manager.get_habits()
    if not habits:
        print("No habits added yet")
        return
    for index, habit in enumerate(habits, start=1):
        print(f"{index}. {habit.get_status()}")


def add_habits(habit_manager):
    print("Daily: 1, Weekly: 2, Limit: 3")
    habit_type = input("Choose type: ").strip()
    if habit_type not in ["1", "2", "3"]:
        print("Invalid type!")
        return
    name = input("Habit name: ").strip()
    try:
        if habit_type == "1":
            new_habit = DailyHabit(name)

        elif habit_type == "2":
            goal = int(input("Weekly goal: "))
            new_habit = WeeklyHabit(name, goal)

        elif habit_type == "3":
            limit = int(input("Total limit: "))
            new_habit = LimitHabit(name, limit)

        habit_manager.add_habit(new_habit)
        print(f"Added {new_habit.get_name()} as a habit!")

    except ValueError as e:
        print(e)


def check_in_habit(habit_manager):
    habits = habit_manager.get_habits()
    if not habits:
        print("There are no habits to check in.")
        return

    show_habits(habit_manager)
    try:
        habit = int(input("Type the number of the habit: "))
        index = habit - 1
        habit_date = input(
            "Type in a date (YYYY-MM-DD) or press enter: ").strip()
        if not habit_date:
            habit_date = None
        else:
            date.fromisoformat(habit_date)

        success = habit_manager.check_in_habit(index, habit_date)
        if success:
            print(f"Checked in {habits[index].get_name()}!")
        else:
            print("Could not check in habit (invalid number or already completed).")
    except ValueError:
        print("invalid date or number")


def log_mood(habit_manager):
    try:
        score = int(input("Rate your mood (1-5): "))
        note = input("Optional note (press enter to skip): ").strip()
        mood_entry = MoodLog(score, note)
        habit_manager.add_moodlog(mood_entry)
        print(f"Todays mood logged ({score}/5)!")

    except ValueError as e:
        print(e)


def show_daily_overview(habit_manager):
    overview = habit_manager.get_daily_overview()
    print(f"\n---- Daily Overview {overview["date"]} ----")

    print("\nMood Logs:")
    moods = overview["moodlogs"]
    if moods:
        for log in moods:
            print(f"- {log.get_status()}")
    else:
        print("No mood logged today.")

    print("\nCompleted Habits:")
    completed = overview["completed_habits"]
    if completed:
        for habit in completed:
            print(f"- {habit.get_name()}")

    else:
        print("No habits completed today.")


def remove_habit(habit_manager):
    habits = habit_manager.get_habits()
    if not habits:
        print("There are no habits to remove.")
        return
    show_habits(habit_manager)
    try:
        habit = int(input("Type the number of the habit you want to remove: "))
        index = habit - 1
        if 0 <= index < len(habits):
            removed_name = habits[index].get_name()
        success = habit_manager.remove_habit(index)
        if success:
            print(f"Removed {removed_name}!")

        else:
            print("Could not remove habit (invalid number).")

    except ValueError:
        print("invalid number")


def main():
    habit_manager = HabitManager()

    while True:
        print("----------")
        print("Show all habits and their status(1)")
        print("Add new a habit(2)")
        print("Check in a habit(3)")
        print("Remove a habit(4)")
        print("Todays moodlog(5)")
        print("Show daily overview(6)")
        print("End program(7)")
        print("----------")

        choice = input("What do you want to do?: ").strip()

        if choice == "1":
            show_habits(habit_manager)

        elif choice == "2":
            add_habits(habit_manager)

        elif choice == "3":
            check_in_habit(habit_manager)

        elif choice == "4":
            remove_habit(habit_manager)

        elif choice == "5":
            log_mood(habit_manager)

        elif choice == "6":
            show_daily_overview(habit_manager)

        elif choice == "7":
            print("Progress has been saved, GOODBYE!!")
            exit()

        else:
            print("invalid choice please try again.")


if __name__ == "__main__":
    main()
