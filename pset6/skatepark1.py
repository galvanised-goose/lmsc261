# initialises the dictionary for the skater's identities
skater_identities = {}

# declares the starting number for user inputs
skater_amount = 1

# while loop to cycle Q&A using f string for efficiency
while skater_amount <= 4:
    name = input(f"Hello skater {skater_amount}, what is your name? ")

    while name in skater_identities: # defends programme against duplicate names so that dictionary key values are not overwritten
        name = input(f"This name has already been entered! If you have an identical name please add a number afterwards: ")

    colour = input(f"Nice to meet you {name}, what colour is your board? ")
    
    skater_identities.update({name: colour}) # updates the initiliased dictionary with the user input
    skater_amount += 1 # increases the skater amount so another (up to 4) may give input

print(skater_identities)


""" This was my first attempt, but I forgot about the while loop

# prompt skater names and skateboard colours
name1 = input("Hello user 1, what is your name? ")
colour1 = input("And please tell me what your skaterboard's colour is, " + name1 + ". ")

name2 = input("Great, now user 2, please tell me your name. ")
colour2 = input("Thanks " + name2 + ". What is the colour of your skateboard? ")

name3 = input("Awesome, we're almost done. User 3, what's your name? ")
colour3 = input("Thank you " + name3 + ", and what's your skateboard's colour? ")

name4 = input("And last but not least, user 4, please tell me your name. ")
colour4 = input("Good stuff " + name4 + ", what colour is your skateboard? ")

skater_identities = {
    name1 : colour1,
    name2 : colour2,
    name3 : colour3,
    name4 : colour4
}

print(skater_identities) """