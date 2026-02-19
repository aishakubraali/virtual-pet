# // importing files 
import json
import os
from datetime import datetime
import random
import requests
import tkinter as tk
from tkinter import messagebox



# // UI interface



# // MAIN SCRIPT BELOW //

# // Saving JSON file
SAVE_FILE = "pet_save.json"

# // the as e captures the actual error message and stores it in a variable called e 
# so you can print it. This is useful for debugging.
def save_pet():
    try: 
        pet_data = {
            "name": pet_name,
            "hunger": hunger,
            "spicy": spicy,
            "happiness": happiness,
            "energy": energy,
            "last_seen": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        with open("pet_save.json", "w") as file:
            json.dump(pet_data, file)
        print("\nGame saved!")
    except Exception as e:
        print(f"\nCouldn't save the game. Error: {e}")
    


# // Loading the save file with error capture
def load_pet():
    try:
        with open(SAVE_FILE, "r") as file:
            pet_data = json.load(file)
        return pet_data
    except FileNotFoundError:
        print("\nNo save file found. Starting fresh!")
        return None
    except json.JSONDecodeError:
        print("\nSave file is corrupted. Starting fresh!")
        return None


# // Checks how much time has passed since previous save
def calculate_time_passed(last_seen_string):
    try:
        last_seen = datetime.strptime(last_seen_string, "%Y-%m-%d %H:%M:%S")
        now = datetime.now()
        difference = now - last_seen
        hours_passed = difference.total_seconds() / 3600
        return hours_passed
    except ValueError:
        print("\nCouldn't read the last save time. Assuming no time has passed.")
        return 0




def show_status():
    print(f"\n--- {pet_name}'s Status ---")
    print(f"Mood:      {get_mood()}")
    print(f"Hunger:    {hunger}/10  (lower is better)")
    print(f"Spiciness: {spicy}/10  (lower is better)")
    print(f"Happiness: {happiness}/10")
    print(f"Energy:    {energy}/10")
    print("----------------------------")


# Creating the random fuction
def random_event():
    global hunger, happiness, energy, spicy

    chance = random.random()

    if chance < 0.15:
        event = random.choice([
            "found a secret snack behind the sofa!",
            "discovered a crumb and is very pleased about it.",
            "somehow acquired a biscuit. No one knows how."
        ])
        hunger -= 2
        hunger = max(0, min(hunger, 10))
        print(f"\n*** RANDOM EVENT: {pet_name} {event} Hunger decreased! ***")

    elif chance < 0.30:
        event = random.choice([
            "is having a sudden existential crisis.",
            "has decided everything is terrible for no reason.",
            "spotted something suspicious and won't calm down."
        ])
        happiness -= 2
        spicy += 2
        happiness = max(0, min(happiness, 10))
        spicy = max(0, min(spicy, 10))
        print(f"\n*** RANDOM EVENT: {pet_name} {event} Mood dropped! ***")

    elif chance < 0.45:
        event = random.choice([
            "just had a power nap out of nowhere.",
            "got a second wind from absolutely nowhere.",
            "drank some mystery liquid and feels great."
        ])
        energy += 3
        energy = max(0, min(energy, 10))
        print(f"\n*** RANDOM EVENT: {pet_name} {event} Energy restored! ***")

    elif chance < 0.55:
        event = random.choice([
            "is being unbelievably cute right now.",
            "did a little dance and it was adorable.",
            "looked at you with big eyes and you melted."
        ])
        happiness += 3
        spicy -= 1
        happiness = max(0, min(happiness, 10))
        spicy = max(0, min(spicy, 10))
        print(f"\n*** RANDOM EVENT: {pet_name} {event} Happiness boosted! ***")

    else:
        pass


def get_mood():
    if happiness >= 8:
        return "absolutely thriving"
    elif happiness >= 5:
        return "doing alright"
    elif happiness >= 3:
        return "a bit grumpy"
    else:
        return "genuinely miserable"
        

def feed():
    global hunger, spicy, energy, happiness
    try:
        if hunger > 1:
            hunger -= 2
            spicy += 2
            happiness += 1
            energy += 2
            print(f"\nYou fed {pet_name}. Hunger decreased!")
        else:
            print(f"\n{pet_name} is not hungry right now.")
    finally:
        random_event()

def spice():
    global happiness, energy, hunger, spicy
    try:
        if spicy > 8:
            happiness -= 1
            energy -= 2
            print(f"\n{pet_name} is annoyed. Go away!")
        else:
            print(f"\n{pet_name} is in a good mood, and will allow it.")
    finally:
        random_event()

def play():
    global happiness, energy, hunger, spicy
    try:
        if energy > 2:
            happiness += 2
            spicy += 2 
            energy -= 2
            hunger += 1
            print(f"\nYou played with {pet_name}. They're happier but tired and a little hungry!")
            # // Below calling on the fact fucnction
            fact = fetch_fun_fact()
            print(f"\n{pet_name} wants to tell you something: \"{fact}\"")
        else:
            print(f"\n{pet_name} is too tired to play.")
    finally:
        random_event()

def sleep():
    global happiness, energy, hunger, spicy
    try:
        energy += 3
        spicy -= 1
        happiness += 2
        print(f"\n{pet_name} had a nap. Energy restored!")
    finally:
        random_event()


# // The function for the API call
def fetch_fun_fact():
    try:
        response = requests.get(
            "https://uselessfacts.jsph.pl/api/v2/facts/random?language=en",
            timeout=5
        )
        response.raise_for_status()
        data = response.json()
        return data["text"]
    except requests.exceptions.ConnectionError:
        return "your pet tried to share a fact but there's no internet connection."
    except requests.exceptions.Timeout:
        return "your pet tried to share a fact but the request took too long."
    except requests.exceptions.HTTPError as e:
        return f"your pet tried to share a fact but the server said no. Error: {e}"
    except Exception as e:
        return f"your pet tried to share a fact but something went wrong. Error: {e}"




# // Applying the time affects on load of save file. Sitting below all functions

if os.path.exists(SAVE_FILE):
    pet_data = load_pet()

    if pet_data is None:
        pet_name = input("Something went wrong with your save. Name your new pet: ")
        hunger = 5
        spicy = 5
        happiness = 5
        energy = 5
    else:
        pet_name = pet_data["name"]
        hunger = pet_data["hunger"]
        spicy = pet_data["spicy"]
        happiness = pet_data["happiness"]
        energy = pet_data["energy"]

        if "last_seen" in pet_data:
            hours = calculate_time_passed(pet_data["last_seen"])
            hours_rounded = round(hours, 1)

            hunger += int(hours * 1.5)
            happiness -= int(hours * 1)
            energy -= int(hours * 0.5)

            hunger = max(0, min(hunger, 10))
            happiness = max(0, min(happiness, 10))
            energy = max(0, min(energy, 10))
            print(f"\nWelcome back! {pet_name} has been waiting for you for {hours_rounded} hours.")

        

            if hours > 8:
                    print(f"{pet_name} is really hungry and a bit miserable. You've been gone ages!")
            elif hours > 3:
                    print(f"{pet_name} has missed you and could do with a feed.")
            else:
                    print(f"{pet_name} is doing okay!")
        else:
            print(f"\nWelcome back! {pet_name} has been waiting for you.")
        
        random_event()

# // If file doesn't already exist
else:
    pet_name = input("What do you want to name your pet? ")
    hunger = 5
    spicy = 5
    happiness = 5
    energy = 5
    print(f"\n{pet_name} has been created!")


# // Setting up loop until quit and save
while True:
    #random_event()
    show_status()
    print("\nWhat do you want to do?")
    print("1. Feed")
    print("2. Play")
    print("3. Sleep")
    print("4. Pick up")
    print("5. Ask for a fact")
    print("6. Quit")

    try:
        choice = input("\nEnter a number: ").strip()
    except KeyboardInterrupt:
        save_pet()
        print(f"\n\nInterrupted! {pet_name} has been saved.")
        break

 
    print("------------")

    if choice == "1":
        feed()
    elif choice == "2":
        play()
    elif choice == "3":
        sleep()
    elif choice == "4":
        spice()
    elif choice == "5":
        fact = fetch_fun_fact()
        print(f"\n{pet_name} clears their throat and announces: \"{fact}\"")
    elif choice == "6":
        save_pet()
        print(f"\nGoodbye! {pet_name} will miss you! Meow\n")
        break
    else:
        print("\nNo a number between 1 and 6...")



