'''Shira Krausz's Museum:
This program is an interactive game where the user must go from room to room collected clues until she/he cracks the code to quit the program'''




clues = []
#using clue variables to keep track which clues were solved
clue1 = 0
clue2 = 0
clue3 = 0
energy = 10
cost = -1
clue = 0
option = 0
escape = 0



#greet user and input name
def entrance():
    greeting = input("You were about to leave the museum. However the curator just locked it! Luckily for you there are clues hidden around the museum, which Can you escape before morning? What is your name?").strip()
    return greeting




#display menu
def show_menu(name, energy, clue1, clue2, clue3, option=0, ):
    #menu
    print("================================")
    print("    THE GREAT MUSEUM MYSTERY    ")
    print("================================")
    print()
    print(f"Welcome {name}")
    print(f"Energy:{energy}")
    print(f"Clues collected: {clue1 + clue2 + clue3} out of 3")
    print("1. Enter Gallery 1")
    print("2. Enter Gallery 2")
    print("3. Enter Gallery 3")
    print("4. View collected clues")
    print("5. Attempt to escape")
    print("6. Quit the museum")
    print()
    option = input("Choose an option").strip()
    return option




#subtract 1 energy from total energy
def reduce_energy( cost=-1):
    print("Sorry. Wrong answer. You just lost an energy point.")
    #changing energy globally
    global energy
    #cost is negative, so really subtracting
    energy = energy + cost




#display clue 1, if player guesses right unlock clue, if guesses wrong redirect to reduce energy
def gallery_one():
    guess1 = input("Welcome to The Ancient Numbers Room. What is the difference of 135 and 40 added to 200?")
    #validation
    while True:
        try:
            guess1 = int(guess1)
            break
        except ValueError:
            guess1 = input("Incorrect input. Try again.")
    if guess1 == 295:
        print("You win the clue: Bronze 5")
        clues.append("Bronze 5")
        # returning 1 will be converted into clue1 = 1, keeping track of clue count
        clue1 = 1
        return clue1
    elif guess1 != 295:
        energy = reduce_energy(energy,cost=-1)





#display clue 2, if player guesses right unlock clue, if guesses wrong redirect to reduce energy
def gallery_two():
    print("Welcome to The Clockwork Code.Study the following sequence:")
    list =[1, 4, 8, 26, 34]
    #printing clue as a column
    for l in list:
        print(l)
    guess2 = input("Which number doesn't belong?")
    #validation
    while True:
        try:
            guess2 = int(guess2)
            break
        except ValueError:
            guess2 = input("Incorrect input. Try again.")
    if guess2 == 1:
        print("You win the clue: Silver 18")
        clues.append("Silver 18")
        # returning 1 will be converted into clue2 = 1, keeping track of clue count
        clue2 = 1
        return clue2
    elif guess2 != 1:
        reduce_energy(energy, cost)




#display clue 3, if player guesses right unlock clue, if guesses wrong redirect to reduce energy
def gallery_three():
    guess3 = input("Welcome to The Logic Chamber. If the passage opens when the light is on or when the code is unlocked and the light is closed and the code is locked. Can the passage open?").strip().lower()
    #validation
    while True:
        try:
            if guess3 != 'yes' and guess3 != 'no':
                raise ValueError
        except ValueError:
            guess3 = input("Yes or no required. Try again.")
        else:
            break
    if guess3 == 'no':
        print("You win the clue: Gold 7")
        clues.append("Gold 7")
        # returning 1 will be converted into clue3 = 1, keeping track of clue count
        clue3 = 1
        return clue3
    else:
        reduce_energy(energy, cost=-1)




# display list of clues collected
def show_clues(clues):
    if clues == []:
        print("you don't have any clues yet.")
    else:
        print("Clues collected:")
        for clue in clues:
            print(clue)




#display final clue, if player guesses right print message and allow escape, if guesses wrong redirect to reduce energy
def attempt_escape():
    final_guess = input("What is the number of the most expensive metal?")
    while True:
        try:
            final_guess = int(final_guess)
            break
        except ValueError:
            final_guess = input("Incorrect input. Try again.")
    if final_guess == 7:
        print("You have successfully solved the final clue. The door is finally open.")
        #if escape is switched to one, the user is able to quit
        escape = 1
        return escape
    else:
        reduce_energy(energy, -1)




#display escape message
def escape_ending(name):
    print("=======================================")
    print("      YOU ESCAPED!")
    print("=======================================")
    print()
    print(f"Congratulations {name}!")
    print()
    print("You collected all three clues,")
    print("disabled the museum security system,")
    print(f"and escaped with {energy} energy points!")
    print()
    print("The curator would be proud.")
    print("=======================================")




#runing all functions in main
def main(energy):
    name = entrance()
    #loop to show menu and options
    while True:
        #option is taken from users input during show_menu()
        option = show_menu(name, energy, clue1=0, clue2=0, clue3=0, option=0,)
        #if no energy left, break to game over
        if energy == 0:
            print("You have no energy left. You are stuck in the museum.")
            break
        # run functions based on input and alternate factors
        elif option == '1':

            clue1 = gallery_one()
        elif option == '2':

            clue2 = gallery_two()
        elif option == '3':

            clue3 = gallery_three()
        elif option == '4':
            show_clues(clues)
        elif option == '5':
          #dual verification: need input 5 and all clues collected
            if clue1 + clue2 + clue3 == 3:
                escape = attempt_escape()
            else:
                print("You didn't find all the clues nessisary to escape.")
        elif option == '6' and escape == 1:
            escape_ending(name)
            break

        else:
            print("Invalid entry")
    print("Game over.")


#call the main
main(energy)

#Expirement
list1 = ["Smile"]
list2 = ["Sugar"]
def experiment(list2):
    list1.append("Hi")
    print(list2)
experiment(list2)
print(list1)



'''Reflection:
    1)I found the reduce_energy() the hardest because I wasn't sure how to retuen the value globally
    2) I used returns when I needed to updating anyhing for outside a function. For example, the greeting. The calling co
    3)If something is mutable, the whole list changes no matter where it is written.
    4)One bug was setting two variables with the same name (I had a clue list and a clue variable). That was an easy fix. Honestly, this whole program was one big bug:) with a lot of work put into it. I still am unsure fully how to use functions and return values. It's definitely a learning experience.'''