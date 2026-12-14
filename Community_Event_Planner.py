'''PsuedoCode:
1. Menu:
    print schedule
    input choice
    validate
    if logic to run functions
2. Functions:
    display_schedule
    add_activity - mutate old list
    remove_activity - mutate old list
    search_for_activities - new list
    preview schedule - new list
    '''




activities = [
    "Welcome Breakfast",
    "Candy Menorah Workshop",
    "Community Lunch",
    "Paper Crafts",
    "Music and Games",
    "Gift Exchange"
]

def display_schedule(activities):
    print("CURRENT EVENT SCHEDULE:")
    print()
    for activity in activities:
        print(activities.index(activity) + 1, activity)
    print()
    print(f"Total activites: {len(activities)}")

def add_activity(activities):
    new = input("Enter the new activity: ")
    if new != '' and new.lower() not in "".join(activities).lower():
        activities.append(new.strip())
        "Activity successfully added!"

def remove_activity(activities):
    delete = input("Enter the activity to remove:")
    if delete.lower().strip() in "".join(activities).lower():
        activities.remove(delete.strip())
        print("Activity successfully removed!")
    else:
        print("There is no such activity on the schedule.")

def search_for_activities(activities):
    search_results = []
    search = input("Enter a search term: ")
    for activity in activities:
        if search.lower().strip() in activity.lower():
            search_results.append(activity)

    print("Search results:")
    for result in search_results:
        print(search_results.index(result) + 1, result)

def preview_schedule(activities):
    alpha_list = activities.sort()
    print("ALPHABETIC PREVIEW")
    for activity in alpha_list:
        print(alpha_list.index(activity) + 1, activity)

def menu():
    while True:
        print("================================")
        print("    COMMUNITY EVENT PLANNER")
        print("================================")
        print()
        print("1. Display current schedule")
        print("2. Add an activity")
        print("3. Remove an activity")
        print("4. Search for activities")
        print("5. Preview alphabetical schedule")
        print("6. Exit")
        print()
        choice = input("Enter your choice: ")
        while True:
            try:
                choice = int(choice)
                if choice < 1 or choice > 6:
                    raise ValueError
            except ValueError:
                choice = input("Invalid input. Enter your choice: ")
            else:
                break
        print()
        if choice == 1:
            display_schedule(activities)
        elif choice == 2:
            add_activity(activities)
        elif choice == 3:
            remove_activity(activities)
        elif choice == 4:
            search_for_activities(activities)
        elif choice == 5:
            preview_schedule(activities)
        else:
            break
    print("Thank you for using the Coommunity Event Planner!")
    print("Have a wonderful event!")

menu()










