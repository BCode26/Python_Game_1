import time
import subprocess as sub
import sys
launched = True
if __name__ == "__main__":
    launched = False
time.sleep(1)
if not launched:
    print("Hello!")
    print("This is the game launcher for my games.")
    launched = True
    print("Select the game you want to play:")
    games = {
        "1": "rpg_original.py",
        "2": "casino.py",
        "3": "incremental_launcher.py"
    }
    print(" 1. RPG Game")
    print(" 2. Casino Games")
    print(" 3. Incremental Game")
    game = input("Enter the number of the game you want to launch: ")
    if game in games:
        print("Launching...")
        time.sleep(3)
        sub.run([sys.executable, str(games[game])])
    else:
        print("Invalid game choice.")
