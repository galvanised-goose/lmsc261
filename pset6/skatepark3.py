# importing skaters.json and converting it to a readable dictionary
import json

def check_age_experience(skaters):
    for skater in skaters:
        name = skater["name"]
        age = skater["age"]
        is_experienced = skater["is_experienced"]  # define variables for boolean

        if age >= 13 and is_experienced: # filter items
            print(f"Hi {name}, welcome to the skate park!")

try:
    data_json = open("skaters.json") 
    data_dict = json.load(data_json)
    check_age_experience(data_dict) # call function
except FileNotFoundError:
    print(f"Sorry, the {"skaters.json"} file could not be found. Ensure it exists in the same directory. ")