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
    mealTracker[todayDate]["Eaten"] = itemsConsumed
    mealTracker[todayDate]["Calories"] = calories



def main():

    idChoice = 0 # Because some goob made it after the loop.

    while idChoice != 4:
        # print menu - We will be adding to these as we go throughout the course
        print("### Health and Wellness App ###")
        print("1. Add Meal")
        print("2. Add Workout")
        print("3. Search Date")
        print("4. Exit")

        # get input
        idChoice = int(input("Choose operation: "))

        if not idChoice >= 1 and idChoice <= 4:
            while idChoice < 0 or idChoice > 4:
                print(f"{idChoice} is not a valid option. Please choose between 1 and 4.")
                idChoice = int(input("Choose a VALID operation: "))
                # Whoa. It did that for me?

        # call other functions based on input - You need to do this

        # TODO: You need to create other functions outside of main and call them here for each operation.
        if idChoice == 1:
            pass
        elif idChoice == 2:
            pass
        elif idChoice == 3:
            pass
        elif idChoice == 4:
            print("System Exiting...")
            break


if __name__ == "__main__":
    main()