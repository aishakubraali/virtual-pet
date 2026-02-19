# // importing files 
import json
import os
from datetime import datetime
import random
import requests
import tkinter as tk
from tkinter import messagebox


# // MAIN SCRIPT BELOW //
# This version has no save file but have an input text box. And GIF API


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

# // UI update fuction for buttons to refresh
def update_display(message=""):
    hunger_label.config(text=f"Hunger:    {hunger}/10")
    spicy_label.config(text=f"Spiciness: {spicy}/10")
    happiness_label.config(text=f"Happiness: {happiness}/10")
    energy_label.config(text=f"Energy:    {energy}/10")
    mood_label.config(text=f"Mood: {get_mood()}")

    if happiness >= 8:
        mood_emoji_label.config(text="🤩")
    elif happiness >= 5:
        mood_emoji_label.config(text="😊")
    elif happiness >= 3:
        mood_emoji_label.config(text="😕")
    else:
        mood_emoji_label.config(text="😢")

    if message:
        message_label.config(text=message)


# // UI Create button handler functions
def on_feed():
    feed()
    update_display(f"You fed {pet_name}!")

def on_play():
    play()
    update_display(f"You played with {pet_name}!")

def on_sleep():
    sleep()
    update_display(f"{pet_name} had a nap!")

def on_spice():
    spice()
    update_display(f"You picked up {pet_name}!")

def on_fact():
    fact = fetch_fun_fact()
    update_display(f"{pet_name} says: \"{fact}\"")

def on_quit():
    save_pet()
    root.destroy()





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
        pet_name = ""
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
    pet_name = ""
    hunger = 5
    spicy = 5
    happiness = 5
    energy = 5



# // UI interface \\

# // Setting up the main window
root = tk.Tk()
# // Create name input screen
def show_name_screen():
    root.title("Welcome!")
    root.geometry("400x420")
    root.configure(bg="#2b2b2b")
    root.resizable(False, False)

    welcome_label = tk.Label(
        root,
        text="🐾 Welcome!",
        font=("Helvetica", 28, "bold"),
        bg="#2b2b2b",
        fg="white"
    )
    welcome_label.pack(pady=(50, 10))

    prompt_label = tk.Label(
        root,
        text="What would you like to name your pet?",
        font=("Helvetica", 13),
        bg="#2b2b2b",
        fg="#e0e0e0"
    )
    prompt_label.pack(pady=(0, 20))

    name_entry = tk.Entry(
        root,
        font=("Helvetica", 14),
        width=20,
        justify="center",
        bd=0,
        highlightthickness=1,
        highlightcolor="#2196F3",
        highlightbackground="#555555"
    )
    name_entry.pack(pady=(0, 20))
    name_entry.focus()

    def confirm_name():
        global pet_name
        entered = name_entry.get().strip()
        if entered == "":
            prompt_label.config(text="Please enter a name first!", fg="#FF5555")
            return
        pet_name = entered
        for widget in root.winfo_children():
            widget.destroy()
        show_game_screen()

    name_entry.bind("<Return>", lambda event: confirm_name())

    tk.Button(
        root,
        text="Let's go! 🐾",
        font=("Helvetica", 13),
        bg="#4CAF50",
        fg="Red",
        width=15,
        bd=0,
        cursor="hand2",
        command=confirm_name
    ).pack()


def show_game_screen():
    root.title(f"{pet_name}'s Virtual Pet")
    root.geometry("400x700")
    root.configure(bg="#2b2b2b")
    root.resizable(False, False)

    global name_label, mood_emoji_label, hunger_label, spicy_label
    global happiness_label, energy_label, mood_label, message_label

    name_label = tk.Label(
        root,
        text=f"{pet_name}",
        font=("Helvetica", 22, "bold"),
        bg="#2b2b2b",
        fg="white"
    )
    name_label.pack(pady=(30, 5))

    mood_emoji_label = tk.Label(
        root,
        text="😊",
        font=("Helvetica", 48),
        bg="#2b2b2b"
    )
    mood_emoji_label.pack(pady=5)

    stats_frame = tk.Frame(root, bg="#2b2b2b")
    stats_frame.pack(pady=10)

    hunger_label = tk.Label(stats_frame, text=f"Hunger:    {hunger}/10", font=("Helvetica", 13), bg="#2b2b2b", fg="#e0e0e0")
    hunger_label.pack(anchor="w", padx=20)

    spicy_label = tk.Label(stats_frame, text=f"Spiciness: {spicy}/10", font=("Helvetica", 13), bg="#2b2b2b", fg="#e0e0e0")
    spicy_label.pack(anchor="w", padx=20)

    happiness_label = tk.Label(stats_frame, text=f"Happiness: {happiness}/10", font=("Helvetica", 13), bg="#2b2b2b", fg="#e0e0e0")
    happiness_label.pack(anchor="w", padx=20)

    energy_label = tk.Label(stats_frame, text=f"Energy:    {energy}/10", font=("Helvetica", 13), bg="#2b2b2b", fg="#e0e0e0")
    energy_label.pack(anchor="w", padx=20)

    mood_label = tk.Label(stats_frame, text=f"Mood: {get_mood()}", font=("Helvetica", 13, "italic"), bg="#2b2b2b", fg="#aaaaaa")
    mood_label.pack(anchor="w", padx=20, pady=(5, 0))

    message_label = tk.Label(
        root,
        text="What would you like to do?",
        font=("Helvetica", 12),
        bg="#2b2b2b",
        fg="#ffcc00",
        wraplength=360,
        justify="center"
    )
    message_label.pack(pady=15)

    button_style = {
        "font": ("Helvetica", 13),
        "width": 20,
        "pady": 6,
        "bd": 0,
        "cursor": "hand2"
    }

    tk.Button(root, text="🍖 Feed", bg="#4CAF50", fg="Red", command=on_feed, **button_style).pack(pady=4)
    tk.Button(root, text="🎾 Play", bg="#2196F3", fg="Red", command=on_play, **button_style).pack(pady=4)
    tk.Button(root, text="💤 Sleep", bg="#9C27B0", fg="Red", command=on_sleep, **button_style).pack(pady=4)
    tk.Button(root, text="🤲 Cuddle", bg="#FF9800", fg="Red", command=on_spice, **button_style).pack(pady=4)
    tk.Button(root, text="💡 Ask for a Fact", bg="#607D8B", fg="Red", command=on_fact, **button_style).pack(pady=4)
    tk.Button(root, text="👋 Quit & Save", bg="#f44336", fg="Red", command=on_quit, **button_style).pack(pady=4)

if pet_name == "":
    show_name_screen()
else:
    show_game_screen()

root.mainloop()