import json

import getpass
from pathlib import Path

debug_mode = True

class STS2Run:
    def __init__(self, directory):
        self.character = ""
        self.ascension = 0
        self.game_mode = ""
        self.multiplayer = False
        self.win = False

        self.load_run(Path(directory))

    def load_run(self, path):
        with open(path, "r", encoding="utf-8") as f:
            run_data = json.load(f)
            self.character = run_data["players"][0]["character"][10:].capitalize()
            self.ascension = run_data["ascension"]
            self.game_mode = run_data["game_mode"]
            self.multiplayer = False if len(run_data["players"]) == 1 else True
            self.win = run_data["win"]


class CharacterStats:
    def __init__(self, name):
        self.name = name
        self.runs = 0
        self.wins = 0


def debug_print(str=""):
    if debug_mode:
        print(str)


def load_runs(directory):
    path = Path(directory)
    run_files = [f for f in path.glob("*.run") if f.is_file()]

    # Import all the runs from the history directory
    runs = list()
    for file in run_files:
        runs.append(STS2Run(file))

    return runs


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
    all_runs = load_runs(default_dir)

    # Break down the runs into types
    single_player_runs = [run for run in all_runs if run.game_mode == "standard" and not run.multiplayer]
    multiplayer_runs = [run for run in all_runs if run.game_mode == "standard" and run.multiplayer]
    blitz_runs = [run for run in all_runs if run.game_mode == "blitz" and not run.multiplayer]
    dread_runs = [run for run in all_runs if run.game_mode == "dread" and not run.multiplayer]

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
    total_runs = len(single_player_runs)
    total_wins = sum(run.win for run in single_player_runs)

    for character in character_names:
        characters[character].runs = sum(1 for run in single_player_runs if run.character == character)
        characters[character].wins = sum(1 for run in single_player_runs if run.character == character and run.win)

    for i in range(num_ascensions):
        ascension_runs[i] = sum(1 for run in single_player_runs if run.ascension == i)
        ascension_wins[i] = sum(1 for run in single_player_runs if run.ascension == i and run.win)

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
