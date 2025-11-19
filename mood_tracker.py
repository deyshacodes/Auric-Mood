<<<<<<< HEAD
from datetime import datetime as dt
import os
import json

now = dt.now()
timestamp = now.strftime(" %m - %d - %Y at %H:%M")


print("Mood Tracker v0.1")

#Timestamp
print("Timestamp: ", timestamp)


#Print a welcome message & take inventory
print("Welcome to your mood tracker")

#Check is the name is saved
CONFIG_FILE = "user_config.json"
AURA_FILE = "moods.csv"


def get_username():
    #If config file exists load it in
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            data = json.load(f)
        return data.get("name")
    
    #Otherwise, get the name
    name = input("What is your name? ")
    
    #Save in the config file
    with open(CONFIG_FILE, "w") as f:
        json.dump({"name": name}, f)
        
    #Return so the program can use it 
    return name

name = get_username()

def view_history():
    # Check that the aura file exists
    if not os.path.exists(AURA_FILE):
        print("You haven't saved any aura yet.")
        return
    
    #Open the file
    with open(AURA_FILE, "r") as f:
        lines = f.readlines()
        
    #If there's nothing in the aura file
    if not lines:
        print("Your aura history is empty.")
        return
    
    #Print each entry
    print("\nYour Aura History:")
    for line in lines:
        clean_line = line.strip()
        parts = clean_line.split(",")
        
        if len(parts) < 3:
            continue
        timestamp = parts[0]
        aura = parts[1]
        note = parts[2]
        
        print(line.strip())

def show_stats():
    
    #print("DEBUG: inside show_stats")
    
    if not os.path.exists(AURA_FILE):
        print("No aura history yet, so no stats.")
        return
    
    with open(AURA_FILE, "r") as f:
        lines = f.readlines()
        print("There isn't any aura to analyse yet.")
        
    
    aura = []
    
    for line in lines:
        clean_line = line.strip()
        parts = clean_line.split(",")
        
        if len(parts) < 2:
            continue # No need keep any bad lines
        
        aura_str = parts[1].strip()
        
        try:
            aura_value = float(aura_str)
            aura.append(aura_value)
        except ValueError:
            #In the event something strange is in the aura column, skip
            continue
        if not aura:
            print("No valid aura data stored.")
            return
        
        count = len(aura)
        avg_aura = sum(aura) / count
        best = max(aura)
        worst = min(aura)
        
        print("Aura History: ")
        print(f"Total entries: {count}")
        print(f"Average mood: {avg_aura:.2f}/10")
        print(f"Best mood: {best}/10")
        print(f"Toughest mood: {worst}/10")

def log_mood():
    print("How are you feeling today,", name)
    mood = input(" Rate your mood (1-10): ")
    
    #print("Is there any particular reason why? ")
    note = input("Why? ")
    now = dt.now()
    
    #Saving & Confounding
    with open(AURA_FILE, "a") as file:
        file.write(f" {timestamp}, {mood}, {note}\n")
    
    print(name, "  , you logged ", mood, ": ", note)
    #Confirmation aura is saved
    print("Aura updated. See you tomorrow, queen")




def main():
    name = get_username()
    print(f"Welcome back, ", name,".")
    
    while True:
        print("\nWhat's the vibe?")
        print("1. Log your mood")
        print("2. Vibe check your aura history?")
        print("3. Check your mood stats?")
        print("4. Quit")
        
        choice = input("Pick Your Poison (Enter a number): ").strip()
        
        if choice == "1":
            log_mood()
        elif choice == "2":
            view_history()
        elif choice == "3":
            show_stats()
        elif choice == "4":
            print("Bye, bye for now :)")
            break
        else:
            print("Invalid choice, try again.")
            
if __name__ == "__main__":
    main()
            
    
=======
from datetime import datetime as dt
import os
import json

now = dt.now()
timestamp = now.strftime(" %m - %d - %Y at %H:%M")


print("Mood Tracker v0.1")

#Timestamp
print("Timestamp: ", timestamp)


#Print a welcome message & take inventory
print("Welcome to your mood tracker")

#Check is the name is saved
CONFIG_FILE = "user_config.json"
AURA_FILE = "moods.csv"


def get_username():
    #If config file exists load it in
    if os.path.exists(CONFIG_FILE):
        with open(CONFIG_FILE, "r") as f:
            data = json.load(f)
        return data.get("name")
    
    #Otherwise, get the name
    name = input("What is your name? ")
    
    #Save in the config file
    with open(CONFIG_FILE, "w") as f:
        json.dump({"name": name}, f)
        
    #Return so the program can use it 
    return name

name = get_username()

def view_history():
    # Check that the aura file exists
    if not os.path.exists(AURA_FILE):
        print("You haven't saved any aura yet.")
        return
    
    #Open the file
    with open(AURA_FILE, "r") as f:
        lines = f.readlines()
        
    #If there's nothing in the aura file
    if not lines:
        print("Your aura history is empty.")
        return
    
    #Print each entry
    print("\nYour Aura History:")
    for line in lines:
        clean_line = line.strip()
        parts = clean_line.split(",")
        
        if len(parts) < 3:
            continue
        timestamp = parts[0]
        aura = parts[1]
        note = parts[2]
        
        print(line.strip())

def show_stats():
    
    #print("DEBUG: inside show_stats")
    
    if not os.path.exists(AURA_FILE):
        print("No aura history yet, so no stats.")
        return
    
    with open(AURA_FILE, "r") as f:
        lines = f.readlines()
        print("There isn't any aura to analyse yet.")
        
    
    aura = []
    
    for line in lines:
        clean_line = line.strip()
        parts = clean_line.split(",")
        
        if len(parts) < 2:
            continue # No need keep any bad lines
        
        aura_str = parts[1].strip()
        
        try:
            aura_value = float(aura_str)
            aura.append(aura_value)
        except ValueError:
            #In the event something strange is in the aura column, skip
            continue
        if not aura:
            print("No valid aura data stored.")
            return
        
        count = len(aura)
        avg_aura = sum(aura) / count
        best = max(aura)
        worst = min(aura)
        
        print("Aura History: ")
        print(f"Total entries: {count}")
        print(f"Average mood: {avg_aura:.2f}/10")
        print(f"Best mood: {best}/10")
        print(f"Toughest mood: {worst}/10")

def log_mood():
    print("How are you feeling today,", name)
    mood = input(" Rate your mood (1-10): ")
    
    #print("Is there any particular reason why? ")
    note = input("Why? ")
    now = dt.now()
    
    #Saving & Confounding
    with open(AURA_FILE, "a") as file:
        file.write(f" {timestamp}, {mood}, {note}\n")
    
    print(name, "  , you logged ", mood, ": ", note)
    #Confirmation aura is saved
    print("Aura updated. See you tomorrow, queen")




def main():
    name = get_username()
    print(f"Welcome back, ", name,".")
    
    while True:
        print("\nWhat's the vibe?")
        print("1. Log your mood")
        print("2. Vibe check your aura history?")
        print("3. Check your mood stats?")
        print("4. Quit")
        
        choice = input("Pick Your Poison (Enter a number): ").strip()
        
        if choice == "1":
            log_mood()
        elif choice == "2":
            view_history()
        elif choice == "3":
            show_stats()
        elif choice == "4":
            print("Bye, bye for now :)")
            break
        else:
            print("Invalid choice, try again.")
            
if __name__ == "__main__":
    main()
            
    
>>>>>>> 23e3cc1 (inital commit from vscode)
