import sys

import string
import json

import getpass
from pathlib import Path

debug_mode = True

class STS2Run:
    def __init__(self, file):
        self.file = file.name

        self.character = ""
        self.ascension = 0
        self.game_mode = ""
        self.multiplayer = False
        self.win = False

        self.acts = []

        self.load_run(Path(file))

    def load_run(self, path):
        with open(path, "r", encoding="utf-8") as f:
            # Load the file
            run_data = json.load(f)

            # Load top-level information
            self.character = run_data["players"][0]["character"][10:].capitalize()
            self.ascension = run_data["ascension"]
            self.game_mode = run_data["game_mode"]
            self.multiplayer = False if len(run_data["players"]) == 1 else True
            self.win = run_data["win"]
            self.abandoned = run_data["was_abandoned"]

            # Load act information
            act_names = run_data["acts"]
            for i, act in enumerate(run_data["map_point_history"]):
                self.acts.append(STS2Act(act_names[i], act))


class STS2Act:
    def __init__(self, name, act_data):
        self.floors = []
        self.name = name[4:].capitalize()

        self.populate_act(act_data)

    def populate_act(self, act_data):
        for floor in act_data:
            self.floors.append(STS2Floor(floor))


class STS2Floor:
    def __init__(self, floor_data):
        self.type = string.capwords(floor_data["map_point_type"].replace("_", " "))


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


def show_run_history(run):
    debug_print(f"Run {run.file[:-4]} history:")
    for i, act in enumerate(run.acts):
        debug_print(f"Act {i+1} ({act.name}) floors:")
        for floor in act.floors:
            debug_print(f"{floor.type}")
        debug_print()


def main() -> int:
    # Set directories containing Slay the Spire 2 run history
    username = getpass.getuser()

    # Determine Steam ID
    steam_id = ""
    STS2_local_steam_path = Path(f"C:\\Users\\{username}\\AppData\\Roaming\\SlayTheSpire2\\steam")

    possible_steam_ids = [id.name for id in STS2_local_steam_path.iterdir() if id.is_dir()]
    if len(possible_steam_ids) == 1:
        steam_id = possible_steam_ids[0]
    else:
        debug_print("Cannot determine Steam ID to analyze saves.")
        return

    # Formulate final run history directory
    profile = 1
    default_dir = STS2_local_steam_path / f"{steam_id}\\profile{profile}\\saves\\history"

    debug_print(f"User: {username}")
    debug_print(f"Default directory: {default_dir}")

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

    debug_print()
    run_of_interest = next((run for run in single_player_runs if run.file == "1795567843.run"), None)
    if not run_of_interest:
        run_of_interest = single_player_runs[0]

    show_run_history(run_of_interest)

    return 0


if __name__ == "__main__":
    sys.exit(main())
