'''
projekt 1.py: Ett gissa talet-spel där användaren får 7 försök
att hitta rätt tal mellan 1-100.

__author__  = "Calle Guméus"
__version__ = "1.0.0"
__email__   = "callemarcusmikael.gumeus@elev.ga.dbgy.se"
'''



import os

# Rensa terminalen
os.system('cls' if os.name == 'nt' else 'clear')







import random

while True:
    hemligt = random.randint(1, 100)
    forsok = 7
    print("\nGissa talet (1-100)! Du har", forsok, "försök.")

    while forsok > 0:
        giss = input("Din gissning: ")

        if not giss.isdigit():
            print("Skriv ett tal tack!")
            continue

        giss = int(giss)
        forsok -= 1

        if giss == hemligt:
            print("Rätt! Du vann!")
            break
        elif giss < hemligt:
            print("För lågt! Försök igen.")
        else:
            print("För högt! Försök igen.")

        print("Försök kvar:", forsok)

    if giss != hemligt:
        print("Du förlorade! Talet var:", hemligt)

    igen = input("Spela igen? (ja/nej): ")
    if igen != "ja":
        break
