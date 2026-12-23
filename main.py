import random

print("=== Jazz Tune Randomizer ===") 
print("Let's find a tune to practice!")

print("Bebop\nHard Bop\nModal\nRhythm Changes")

#input section
genre = input("Select a category: ")
genre = genre.lower()


bebop = ["Anthropology", "Donna Lee", "Confirmation"]

hard_bop = ["Moanin'", "Along Came Betty", "The Sidewinder"]

modal = ["So What", "Maiden Voyage", "Impressions"]

rhythm_changes = ["Oleo", "Rhythm-a-Ning", "Moose the Mooche"]

selected_tune = None

if genre == "modal":
    selected_tune = random.choice(modal)

elif genre == "bebop":
    selected_tune = random.choice(bebop)
    
elif genre == "hard bop":
    selected_tune = random.choice(hard_bop)
    
elif genre == "rhythm changes":
    selected_tune = random.choice(rhythm_changes)
    
else:
    print("Invalid genre selection.")

if selected_tune is not None:
    print(f"You Selected {genre.title()}!")
    print(f"Today's tune is {selected_tune}")


