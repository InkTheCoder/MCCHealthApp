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

todayDate = date.today().strftime("%m/%d/%Y")




# This is the UI for the Health and Wellness system

# Global dictionaries for meal and workout
# I changed the format for dates to be MM/DD/YYY. Thank me later.


mealTracker = {} # each value is the calorie count for the meal
workoutTracker = {} # Each entry is the calorie count burned from the workout

def addMeal(): #This adds a meal to the mealTracker dictionary.
    itemsConsumed = str(input("Name what you had eaten: "))
    calories = int(input("How many calories did those items have together?: "))
    if todayDate not in mealTracker:
        mealTracker[todayDate] = {} #If the date is not already in our dictionary, it makes a dictionary
        # named after the date
    mealTracker[todayDate][itemsConsumed] = {} #Makes a nested dictionary with the name of the meal.
    mealTracker[todayDate][itemsConsumed]["calories"] = calories #Then it puts the calories into it.

    print(f"Your meal has been added to {todayDate}. You can inspect the meal {itemsConsumed} it if you select option 3 in \
    the main menu.")

def addWorkout(): #This adds a workout when called.
    addDetail = 0 #A defensive declaration. I didn't feel comfortable not having it. Sue me. (Please don't)
    description = "No description provided." #Declares description.
    workoutName = (input("What workout did you do today?: ")) #Asks for the workout name and calories
    burnt = int(input(f"How many calories did you burn during {workoutName}?: "))

    #Below is just adding details.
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

    #This is where description code stops.

    if todayDate not in workoutTracker: #Then it adds the workout to the workoutTracker dictionary and makes keys!!!
        workoutTracker[todayDate] = {}

    workoutTracker[todayDate][workoutName] = {}
    workoutTracker[todayDate]["workoutName"]["burntCalories"] = burnt
    workoutTracker[todayDate]["workoutName"]["description"] = description



def inspectDate(date): #When called, it lists all the meals and workouts and their calories.
    # Also it tells you if you were fat today or not.

    #Declaring the relevant variables.
    caloriesGained = 0
    caloriesBurnt = 0
    mealList = []
    workoutList = []
    workoutDList = []

    #This makes sure that the dates are all pretty and stuff and aren't like: "TwelveChar//"
    if date.count("/") == 2 and len(date) == 10 and date in mealTracker or workoutTracker:

        #These two for loops add up the calorie values in both the workout and meal dictionaries.
        for mealName, meal in mealTracker[date].items():
            mealList.append(mealName)
            caloriesGained += meal["calories"]

        for workoutName, workout in workoutTracker[date].items():
            caloriesBurnt += workout["calories"]
            workoutList.append(workoutName)
            workoutDList.append(workout["description"])


        #Then this big chunk of text (from this line to the indented print statement) is for printing the
        # names and values of the workouts and meals.
        print("Meals:")
        if date in mealTracker[date]:
            for i in range(len(mealList)):
                print(mealList[i])
                print("Calories:", mealTracker[date][mealList[i]]["burntCalories"])
        if date in workoutTracker[date]:
            for i in range(len(workoutList)):
                print(workoutList[i])
                print("Calories Burnt: ", workoutTracker[date][workoutList[i]]["burntCalories"])
                if workoutTracker[date][workoutList[i]]["description"] != "No description provided.":
                    print("Workout Description: ", workoutTracker[date][workoutList[i]]["description"])


        #This is the part that tells you if you're fat or not.

        if caloriesBurnt > caloriesGained:
            print(f"\nYou burned: {caloriesBurnt-caloriesGained} today.")
        elif caloriesBurnt == caloriesGained:
            print("You ate and burned the same amount of calories today! Right on!")
        elif caloriesBurnt < caloriesGained:
            print(f"\nYou gained: {caloriesGained-caloriesBurnt} today.")
        else:
            print("\nWhat the hell did you do?!!! How'd you get here?!")


    else:

        #If your date wasn't valid,  you get this.
        print(f"{date} is not a valid date. It may not be a valid format or it is not a date you have recorded."
                  f"\nCheck the format again. (MM/DD/YYYY) and make sure that"
                  f"for numbers less than 10 have a 0 before them. (Such as 8 becoming 08)")
        print("\nExample: 09/20/2009 (September 20th, 2009)")
        print("\nTo retry this or another date, select option 3 again.")



def main(): #The main code. Duh.

    idChoice = 0 # Because some goob declared it after the loop.

    while idChoice != "4":
        # print menu - We will be adding to these as we go throughout the course
        print("### Health and Wellness App ###")
        print("1. Add Meal")
        print("2. Add Workout")
        print("3. Search Date")
        print("4. Exit")

        # Get's the input.
        idChoice = (input("Choose operation: "))

        if idChoice not in menuOptions:
            while idChoice not in menuOptions:
                print(f"{idChoice} is not a valid option. Please choose between 1 and {len(menuOptions)}.")
                idChoice = (input("Choose a VALID operation: "))
                # Whoa. It did that for me?

        # Calls other functions based on input.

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


if __name__ == "__main__": #Stupid main calling defender. I don't even know what it actually does. It was just here.
    main()