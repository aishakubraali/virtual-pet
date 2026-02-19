#!/usr/bin/env python3
# pet2.py - Virtual Pet with GUI

import json
import os
from datetime import datetime
import random
import requests
import tkinter as tk
from tkinter import messagebox, ttk

# ========== GLOBAL VARIABLES ==========
# These need to be defined at the top level
SAVE_FILE = "pet_save.json"
pet_name = ""
hunger = 5
spicy = 5
happiness = 5
energy = 5

# ========== FILE OPERATIONS ==========
def save_pet():
    """Save pet data to JSON file"""
    global pet_name, hunger, spicy, happiness, energy
    pet_data = {
        "name": pet_name,
        "hunger": hunger,
        "spicy": spicy,
        "happiness": happiness,
        "energy": energy,
        "last_seen": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    with open(SAVE_FILE, "w") as file:
        json.dump(pet_data, file, indent=4)
    print("\nGame saved!")

def load_pet():
    """Load pet data from JSON file"""
    with open(SAVE_FILE, "r") as file:
        pet_data = json.load(file)
    return pet_data

def calculate_time_passed(last_seen_string):
    """Calculate hours passed since last save"""
    last_seen = datetime.strptime(last_seen_string, "%Y-%m-%d %H:%M:%S")
    now = datetime.now()
    difference = now - last_seen
    hours_passed = difference.total_seconds() / 3600
    return hours_passed

# ========== LOAD OR CREATE PET ==========
def initialize_pet():
    """Load existing pet or create new one"""
    global pet_name, hunger, spicy, happiness, energy
    
    if os.path.exists(SAVE_FILE):
        try:
            pet_data = load_pet()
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

                if hours > 10:
                    print(f"{pet_name} is really hungry and a bit miserable. You've been gone ages!")
                elif hours > 4:
                    print(f"{pet_name} has missed you and could do with a feed.")
                else:
                    print(f"{pet_name} is doing okay!")
            else:
                print(f"\nWelcome back! {pet_name} has been waiting for you.")
                print("----------------------------")
                
        except (json.JSONDecodeError, KeyError) as e:
            print(f"\n⚠️  Save file corrupted! Starting new game...")
            new_pet_setup()
    else:
        new_pet_setup()

def new_pet_setup():
    """Setup a new pet"""
    global pet_name, hunger, spicy, happiness, energy
    pet_name = input("What would you like to name your pet? ")
    hunger = 5
    spicy = 5
    happiness = 5
    energy = 5
    print(f"\nGreat! {pet_name} is ready to play!")
    print("----------------------------")

# ========== GAME FUNCTIONS ==========
def show_status():
    """Display pet status in console"""
    print(f"\n--- {pet_name}'s Status ---")
    print(f"Hunger:    {hunger}/10  (lower is better)")
    print(f"Spiciness: {spicy} /10  (lower is better)")
    print(f"Happiness: {happiness}/10")
    print(f"Energy:    {energy}/10")
    print("----------------------------")

def feed():
    """Feed the pet"""
    global hunger, spicy, energy, happiness
    if hunger > 1:
        hunger = max(0, min(hunger - 2, 10))
        spicy = max(0, min(spicy + 2, 10))
        happiness = max(0, min(happiness + 1, 10))
        energy = max(0, min(energy + 2, 10))
        print(f"\nYou fed {pet_name}. Hunger decreased!")
    else:
        print(f"\n{pet_name} is not hungry right now.")

def spice():
    """Pet the pet"""
    global happiness, energy, hunger, spicy
    if spicy > 8:
        happiness = max(0, min(happiness - 1, 10))
        energy = max(0, min(energy - 2, 10))
        print(f"\n{pet_name} is annoyed. Go away!")
    else:
        happiness = max(0, min(happiness + 1, 10))
        print(f"\n{pet_name} is in a good mood, and will allow it.")

def play():
    """Play with the pet"""
    global happiness, energy, hunger, spicy
    if energy > 2:
        happiness = max(0, min(happiness + 2, 10))
        spicy = max(0, min(spicy - 2, 10))
        energy = max(0, min(energy - 2, 10))
        hunger = max(0, min(hunger + 1, 10))
        print(f"\nYou played with {pet_name}. They're happier but tired and a little hungry!")
    else:
        print(f"\n{pet_name} is too tired to play.")

def sleep():
    """Let the pet sleep"""
    global happiness, energy, hunger, spicy
    energy = max(0, min(energy + 3, 10))
    spicy = max(0, min(spicy - 2, 10))
    happiness = max(0, min(happiness + 2, 10))
    print(f"\n{pet_name} had a nap. Energy restored!")

# ========== GUI CLASS ==========
class VirtualPetGUI:
    def __init__(self, name, h, s, ha, e):
        # Store the pet's stats as instance variables
        self.pet_name = name
        self.hunger = h
        self.spicy = s
        self.happiness = ha
        self.energy = e
        
        # Create the window
        self.window = tk.Tk()
        self.window.title(f"{self.pet_name} - Virtual Pet")
        self.window.geometry("500x600")
        self.window.configure(bg='#f0f0f0')
        
        # Center the window
        self.window.eval('tk::PlaceWindow . center')
        
        # Title
        self.title_label = tk.Label(
            self.window, 
            text=f"{self.pet_name}", 
            font=("Helvetica", 24, "bold"),
            bg='#f0f0f0',
            fg='#333333'
        )
        self.title_label.pack(pady=20)
        
        # Pet emoji/avatar (changes with mood)
        self.pet_avatar = tk.Label(
            self.window,
            text="🐱",
            font=("Helvetica", 80),
            bg='#f0f0f0'
        )
        self.pet_avatar.pack(pady=10)
        
        # Mood text
        self.mood_label = tk.Label(
            self.window,
            text="Happy",
            font=("Helvetica", 14),
            bg='#f0f0f0',
            fg='#666666'
        )
        self.mood_label.pack()
        
        # Stats Frame
        stats_frame = tk.Frame(self.window, bg='#f0f0f0')
        stats_frame.pack(pady=20, padx=40, fill='x')
        
        # Create stat bars
        self.stat_bars = []
        self.stat_values = []
        self.create_stat_bars(stats_frame)
        
        # Buttons Frame
        button_frame = tk.Frame(self.window, bg='#f0f0f0')
        button_frame.pack(pady=30)
        
        # Button styles
        button_style = {
            'font': ('Helvetica', 12),
            'width': 10,
            'height': 2,
            'bd': 0,
            'cursor': 'hand2'
        }
        
        # Create buttons
        self.feed_btn = tk.Button(
            button_frame,
            text="🍖 Feed",
            bg='#4CAF50',
            fg='white',
            command=self.feed_pet,
            **button_style
        )
        self.feed_btn.grid(row=0, column=0, padx=5)
        
        self.play_btn = tk.Button(
            button_frame,
            text="🎮 Play",
            bg='#2196F3',
            fg='white',
            command=self.play_pet,
            **button_style
        )
        self.play_btn.grid(row=0, column=1, padx=5)
        
        self.sleep_btn = tk.Button(
            button_frame,
            text="😴 Sleep",
            bg='#9C27B0',
            fg='white',
            command=self.sleep_pet,
            **button_style
        )
        self.sleep_btn.grid(row=1, column=0, padx=5, pady=5)
        
        self.pet_btn = tk.Button(
            button_frame,
            text="✋ Pet",
            bg='#FF9800',
            fg='white',
            command=self.pet_pet,
            **button_style
        )
        self.pet_btn.grid(row=1, column=1, padx=5, pady=5)
        
        # Save & Quit button
        self.quit_btn = tk.Button(
            self.window,
            text="💾 Save & Quit",
            bg='#f44336',
            fg='white',
            font=('Helvetica', 12),
            width=15,
            height=2,
            bd=0,
            cursor='hand2',
            command=self.quit_game
        )
        self.quit_btn.pack(pady=20)
        
        # Update the display
        self.update_display()
    
    def create_stat_bars(self, parent):
        """Create progress bars for all stats"""
        stat_names = ["Hunger:", "Spiciness:", "Happiness:", "Energy:"]
        
        for name in stat_names:
            frame = tk.Frame(parent, bg='#f0f0f0')
            frame.pack(fill='x', pady=5)
            
            # Label
            label = tk.Label(
                frame,
                text=name,
                font=('Helvetica', 11),
                bg='#f0f0f0',
                width=10,
                anchor='w'
            )
            label.pack(side='left')
            
            # Progress bar
            progress = ttk.Progressbar(
                frame,
                length=200,
                mode='determinate',
                maximum=10
            )
            progress.pack(side='left', padx=10)
            
            # Value label
            value_label = tk.Label(
                frame,
                text="5/10",
                font=('Helvetica', 10),
                bg='#f0f0f0',
                width=5
            )
            value_label.pack(side='left')
            
            self.stat_bars.append(progress)
            self.stat_values.append(value_label)
    
    def update_display(self):
        """Update all GUI elements with current stats"""
        # Use self.stats
        stats = [self.hunger, self.spicy, self.happiness, self.energy]
        
        # Update pet avatar based on happiness
        if self.happiness > 7:
            self.pet_avatar.config(text="😺")
            self.mood_label.config(text="Very Happy!", fg='#4CAF50')
        elif self.happiness > 4:
            self.pet_avatar.config(text="😐")
            self.mood_label.config(text="Content", fg='#2196F3')
        else:
            self.pet_avatar.config(text="😿")
            self.mood_label.config(text="Sad", fg='#f44336')
        
        # Update stat bars
        for i, (bar, value_label) in enumerate(zip(self.stat_bars, self.stat_values)):
            bar['value'] = stats[i]
            value_label.config(text=f"{stats[i]}/10")
        
        # Schedule next update
        self.window.after(1000, self.update_display)
    
    def feed_pet(self):
        """Feed the pet"""
        global hunger, spicy, energy, happiness
        if self.hunger > 1:
            self.hunger = max(0, min(self.hunger - 2, 10))
            self.spicy = max(0, min(self.spicy + 2, 10))
            self.happiness = max(0, min(self.happiness + 1, 10))
            self.energy = max(0, min(self.energy + 2, 10))
            
            # Update global variables for saving
            hunger = self.hunger
            spicy = self.spicy
            happiness = self.happiness
            energy = self.energy
            
            messagebox.showinfo("Yum!", f"You fed {self.pet_name}!")
        else:
            messagebox.showinfo("Not Hungry", f"{self.pet_name} is not hungry right now.")
    
    def play_pet(self):
        """Play with the pet"""
        global hunger, spicy, happiness, energy
        if self.energy > 2:
            self.happiness = max(0, min(self.happiness + 2, 10))
            self.spicy = max(0, min(self.spicy - 2, 10))
            self.energy = max(0, min(self.energy - 2, 10))
            self.hunger = max(0, min(self.hunger + 1, 10))
            
            # Update global variables for saving
            hunger = self.hunger
            spicy = self.spicy
            happiness = self.happiness
            energy = self.energy
            
            messagebox.showinfo("Fun!", f"You played with {self.pet_name}!")
        else:
            messagebox.showinfo("Too Tired", f"{self.pet_name} is too tired to play!")
    
    def sleep_pet(self):
        """Let the pet sleep"""
        global hunger, spicy, happiness, energy
        self.energy = max(0, min(self.energy + 3, 10))
        self.spicy = max(0, min(self.spicy - 2, 10))
        self.happiness = max(0, min(self.happiness + 2, 10))
        
        # Update global variables for saving
        energy = self.energy
        spicy = self.spicy
        happiness = self.happiness
        
        messagebox.showinfo("Zzz...", f"{self.pet_name} had a nice nap!")
    
    def pet_pet(self):
        """Pet the pet"""
        global hunger, spicy, happiness, energy
        if self.spicy > 8:
            self.happiness = max(0, min(self.happiness - 1, 10))
            self.energy = max(0, min(self.energy - 2, 10))
            
            # Update global variables for saving
            happiness = self.happiness
            energy = self.energy
            
            messagebox.showinfo("Annoyed", f"{self.pet_name} is annoyed!")
        else:
            self.happiness = max(0, min(self.happiness + 1, 10))
            happiness = self.happiness
            messagebox.showinfo("Purr...", f"{self.pet_name} enjoys the attention!")
    
    def quit_game(self):
        """Save and quit"""
        if messagebox.askyesno("Quit", "Save game before quitting?"):
            # Update global variables one last time
            global hunger, spicy, happiness, energy
            hunger = self.hunger
            spicy = self.spicy
            happiness = self.happiness
            energy = self.energy
            save_pet()
        self.window.quit()
    
    def run(self):
        """Start the GUI"""
        self.window.mainloop()

# ========== MAIN PROGRAM ==========
if __name__ == "__main__":
    import sys
    
    # Initialize the pet (load from file or create new)
    initialize_pet()
    
    # Check if we should run console mode
    if len(sys.argv) > 1 and sys.argv[1] == "--console":
        # Console mode (your original loop)
        while True:
            show_status()
            print("\nWhat do you want to do?")
            print("1. Feed")
            print("2. Play")
            print("3. Sleep")
            print("4. Pick up")
            print("5. Quit")
            
            choice = input("\nEnter a number: ")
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
                save_pet()
                print(f"\nGoodbye! {pet_name} will miss you! Meow\n")
                break
            else:
                print("\nNot a number between 1 and 5...")
    else:
        # GUI mode - pass the pet's stats to the GUI
        print(f"Starting GUI for {pet_name}...")
        gui = VirtualPetGUI(pet_name, hunger, spicy, happiness, energy)
        gui.run()