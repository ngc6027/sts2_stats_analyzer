import json

import getpass
from pathlib import Path

debug_flag = True

class CharacterStats:
    def __init__(self, name):
        self.name = name
        self.runs = 0
        self.wins = 0

def debug_print(str=""):
    if debug_flag:
        print(str)


def main():
    # Set directories containing Slay the Spire 2 run history
    username = getpass.getuser()
    steam_id = ""
    profile = 1

    default_dir = f"C:\\Users\\{username}\\AppData\\Roaming\\SlayTheSpire2\\steam\\{steam_id}\\profile{profile}\\saves\\history"
    backup_dir = f"C:\\Users\\{username}\\Dropbox\\Gaming\\Backups\\Slay The Spire 2\\run_history\\2026_11_24"

    debug_print(f"User: {username}")
    debug_print(f"Default directory: {default_dir}")
    debug_print(f"Backup directory: {backup_dir}")

    # Collect list of run files
    active_dir = Path(default_dir)
    runs = [f for f in active_dir.glob("*.run") if f.is_file()]

    # Initialize data to be gathered
    character_names = ["Ironclad", "Silent", "Regent", "Necrobinder", "Defect", "Fool"]
    characters: dict[str, CharacterStats] = {}
    for name in character_names:
        characters[name] = CharacterStats(name)

    total_wins = 0
    total_runs = 0

    num_ascensions = 11
    ascension_runs = [0] * num_ascensions
    ascension_wins = [0] * num_ascensions

    # Gather data from run files
    for run in runs:
        with open(run, "r", encoding="utf-8") as f:
            run_data = json.load(f)

            if run_data["game_mode"] == "standard" and len(run_data["players"]) == 1:
                total_runs += 1

                # Collect character information
                character = run_data["players"][0]["character"][10:].capitalize()
                characters[character].runs += 1

                # Collect Ascension information
                ascension = run_data["ascension"]
                ascension_runs[ascension] += 1
                if run_data["win"] is True:
                    characters[character].wins += 1
                    total_wins += 1
                    ascension_wins[ascension] += 1


    # Report data from run files
    debug_print()
    debug_print(f"Wins: {total_wins}/{total_runs} ({(total_wins/total_runs)*100:.1f}%)")

    debug_print()
    debug_print("Character pick rates:")
    for name, character in characters.items():
        debug_print(f"{name} runs: {character.runs}/{total_runs} ({(character.runs/total_runs)*100:.1f}%)")

    debug_print()
    debug_print("Character win rates:")
    for name, character in characters.items():
        debug_print(f"{name} wins: {character.wins}/{character.runs} ({(character.wins/character.runs)*100:.1f}%)")

    debug_print()
    debug_print("Ascension win rates:")
    for i, (aruns, awins) in enumerate(zip(ascension_runs, ascension_wins)):
        debug_print(f"Ascension {i} wins: {awins}/{aruns} ({(awins/aruns)*100:.1f}%)")

if __name__ == "__main__":
    main()
