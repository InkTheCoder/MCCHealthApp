'''
    INFO 1501 - Python I
    Welcome to the Health and Wellness System
    You will be working on this throughout the course and adding to it

    Please read instructions for each assignment clearly and don't go beyond the functionality
    required as we will be adding more each week.

    Make sure to merge branches and create new branches for each week's assignment.
'''

from random import choice
from datetime import date

menuOptions = ["1", "2", "3", "4"]

todayDate = str(date.today())

# This is the UI for the Health and Wellness system

# global dictionaries for meal and workout
# keys are date - in string format - for now
mealTracker = {} # each value is the calorie count for the meal
workoutTracker = {} # each entry is the calorie count burned from the workout

# TODO: Create functions to add meal, add workout and search via date in the dictionary.

def addMeal():
    itemsConsumed = str(input("Name what you had eaten: "))
    calories = int(input("How many calories did those items have together?: "))
    if todayDate not in mealTracker:
        mealTracker[todayDate] = {}
    mealTracker[todayDate]["ate"] = itemsConsumed
    mealTracker[todayDate]["ate"]["calories"] = calories

    print(f"Your meal has been added to {todayDate}. You can inspect the meal {itemsConsumed} it if you select option 3 in \
    the main menu.")

def addWorkout():
    addDetail = 0
    description = "No description provided."
    workoutName = (input("What workout did you do today?: "))
    burnt = input(f"How many calories did you burn during {workoutName}?: ")

    print('''
    "Would you like to add a description to your workout?
    
    1. Add a description.
    2. Skip.
    
    ''')

    addDetail = input("Select an option from the list: ")
    while addDetail not in ["1", "2"]:
        print(f"{addDetail} is not a valid option. Please choose between 1 and 2.")
        print('''
            
            "Would you like to add a description to your workout?

            1. Add details
            2. Skip.

            ''')
        addDetail = input("Please select a VALID option: ")

    if addDetail == "1":
        description = input("Add a description to your workout: \n\n")

    workoutTracker[todayDate]["workoutName"] = workoutName
    workoutTracker[todayDate]["workoutName"]["burntCalories"] = burnt
    workoutTracker[todayDate]["workoutName"]["description"] = description



def inspectDate(date):
        if date.count("/") == 2 and len(date) == 10:
            print(f'''
            Meals Recorded today
            
            
            ''')


        else:
            print(f"{date} is not a valid date. It may not be a valid format or it is not a date you have recorded."
                  f"\nCheck the format again. (MM/DD/YYYY) and make sure that"
                  f"for numbers less than 10 have a 0 before them. (Such as 8 becoming 08)")
            print("\nExample: 09/20/2009 (September 20th, 2009)")
            print("\nTo retry this or another date, select option 3 again.")



def main():

    idChoice = 0 # Because some goob made it after the loop.

    while idChoice not in menuOptions:
        # print menu - We will be adding to these as we go throughout the course
        print("### Health and Wellness App ###")
        print("1. Add Meal")
        print("2. Add Workout")
        print("3. Search Date")
        print("4. Exit")

        # get input
        idChoice = str(input("Choose operation: "))

        if idChoice not in menuOptions:
            while idChoice not in menuOptions:
                print(f"{idChoice} is not a valid option. Please choose between 1 and {len(menuOptions)}.")
                idChoice = int(input("Choose a VALID operation: "))
                # Whoa. It did that for me?

        # call other functions based on input - You need to do this

        # TODO: You need to create other functions outside of main and call them here for each operation.
        if idChoice == "1":
            addMeal()
        elif idChoice == "2":
            addWorkout()
        elif idChoice == "3":
            inspectDate(input("Using the format of MM/DD/YYYY (Month/Day/Year), please enter which date you'd like"
                              " to search: "))
        elif idChoice == "4":
            print("System Exiting...")
            break


if __name__ == "__main__":
    main()