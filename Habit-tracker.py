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
            limit = int(input("Daily limit: "))
            new_habit = LimitHabit(name, limit)

        habit_manager.add_habit(new_habit)
        print(f"Added {new_habit.get_name()} as a habit!")

    except ValueError as e:
        print(e)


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
            print("2")

        elif choice == "3":
            print("3")

        elif choice == "4":
            print("4")

        elif choice == "5":
            print("5")

        elif choice == "6":
            print("6")

        elif choice == "7":
            print("7")

        else:
            print("99")


if __name__ == "__main__":
    main()
