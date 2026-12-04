import sys

import string
import json

import getpass
from pathlib import Path

debug_mode = True

STS2Characters = ["Ironclad", "Silent", "Regent", "Necrobinder", "Defect", "Fool"]
STS2Ascensions = list(range(11))
STS2GameModes = ["Standard", "Daily", "Blitz", "Dread"]
STS2PlayerOptions = ["Single Player", "Multiplayer"]

class STS2Run:
    def __init__(self, file):
        self.file = file.name

        self.character = ""
        self.ascension = 0
        self.game_mode = ""
        self.multiplayer = False
        self.win = False
        self.abandoned = False

        self.acts = []
        self.deck = []
        self.relics = []

        self.load_run(Path(file))

    def load_run(self, path):
        with open(path, "r", encoding="utf-8") as f:
            # Load the file
            run_data = json.load(f)

            # Load top-level information
            player = run_data["players"][0]

            self.character = player["character"][10:].capitalize()
            self.ascension = run_data["ascension"]
            self.game_mode = run_data["game_mode"]
            self.multiplayer = False if len(run_data["players"]) == 1 else True
            self.win = run_data["win"]
            self.abandoned = run_data["was_abandoned"]

            # Load deck information
            cards = player["deck"]
            for card in cards:
                self.deck.append(STS2Card(card, self.character))

            # Load relic information
            relics = player["relics"]
            for relic in relics:
                self.relics.append(STS2Relic(relic))

            # Load act information
            act_names = run_data["acts"]
            for i, act in enumerate(run_data["map_point_history"]):
                self.acts.append(STS2Act(act_names[i], act))


class STS2Act:
    def __init__(self, name, act_data):
        self.act_data = act_data
        self.floors = []
        self.name = name[4:].capitalize()

        self.populate_act()

    def populate_act(self):
        for floor in self.act_data:
            self.floors.append(STS2Floor(floor))


class STS2Floor:
    def __init__(self, floor_data):
        self.floor_data = floor_data
        self.type = string.capwords(self.floor_data["map_point_type"].replace("_", " "))
        self.subtype = ""

        room = self.floor_data["rooms"][0]
        if self.type == "Ancient":
            self.subtype += f"{self.identify_ancient(room)}"
        elif self.type == "Monster":
            self.subtype += f"{self.identify_monster(room)}"
        elif self.type == "Unknown":
            self.subtype += f"{self.identify_unknown(room)}"
        elif self.type == "Elite":
            self.subtype += f"{self.identify_elite(room)}"
        elif self.type == "Boss":
            self.subtype += f"{self.identify_boss(room)}"

    def identify_ancient(self, room) -> str:
        return string.capwords(room["model_id"][6:].replace("_", " "))

    def identify_monster(self, room) -> str:
        return string.capwords(room["model_id"][10:].replace("_WEAK", "").replace("_NORMAL", "").replace("_", " "))

    def identify_unknown(self, room) -> str:
        room_type = room["room_type"].capitalize()

        if room_type == "Event":
            room_type += f': {string.capwords(room["model_id"][6:].replace("_", " "))}'
        elif room_type == "Monster":
            room_type += f': {self.identify_monster(room)}'

        return room_type

    def identify_elite(self, room) -> str:
        return string.capwords(room["model_id"][10:].replace("_ELITE", "").replace("_", " "))

    def identify_boss(self, room) -> str:
        return string.capwords(room["model_id"][10:].replace("_BOSS", "").replace("_", " "))


class STS2Card:
    MAD_SCIENCE_TINKER_TIME_TYPE_MAP = {
        1: "Attack",
        2: "Skill",
        3: "Power",
    }

    MAD_SCIENCE_TINKER_TIME_RIDER_MAP = {
        1: "Sapping",
        2: "Violence",
        3: "Choking",
        4: "Energized",
        5: "Wisdom",
        6: "Chaos",
        7: "Expertise",
        8: "Curious",
        9: "Improvement",
    }

    def __init__(self, card, character):
        self.name = string.capwords(card["id"][5:].replace(f"_{character.upper()}", "").replace("_", " "))
        self.upgrade_level = card.get("current_upgrade_level", 0)
        self.floor_added = card["floor_added_to_deck"]
        self.enchantment = card["enchantment"]["id"][12:] if "enchantment" in card else ""
        self.special_properties = []

        # Add additional properties related to Mad Science selection
        if self.name == "Mad Science":
            special_properties = card["props"]["ints"]
            self.special_properties.append(STS2Card.MAD_SCIENCE_TINKER_TIME_TYPE_MAP[special_properties[0]["value"]])
            self.special_properties.append(STS2Card.MAD_SCIENCE_TINKER_TIME_RIDER_MAP[special_properties[1]["value"]])

    # Allows comparison of one STS2Card to another
    def __eq__(self, other):
        if not isinstance(other, STS2Card):
            return NotImplemented
        else:
            return (self.name, self.upgrade_level, self.enchantment) == (other.name, other.upgrade_level, other.enchantment)

    # Necessary to define to allow class to be used as dictionary key when __eq__() is defined
    def __hash__(self):
        return hash((self.name, self.upgrade_level, self.enchantment))


class STS2Relic:
    def __init__(self, relic):
        self.name = string.capwords(relic["id"][6:].replace("_", " "))
        self.floor_added = relic["floor_added_to_deck"]


class CharacterStats:
    def __init__(self, name):
        self.name = name
        self.runs = 0
        self.wins = 0


def debug_print(str=""):
    if debug_mode:
        print(str)


def load_runs(directory) -> list[STS2Run]:
    path = Path(directory)
    run_files = [f for f in path.glob("*.run") if f.is_file()]

    # Import all the runs from the history directory
    runs = list()
    for file in run_files:
        runs.append(STS2Run(file))

    return runs


def deduplicate_deck(deck: list[STS2Card]) -> dict[STS2Card, int]:
    card_counts: dict[STS2Card, int] = {}

    for card in deck:
        if card in card_counts:
            card_counts[card] += 1
        else:
            card_counts[card] = 1

    return card_counts


def show_run_history(run: STS2Run) -> str:
    history = f"Run {run.file[:-4]}: "
    if run.win:
        history += "Won"
    elif run.abandoned:
        history += "Abandoned"
    else:
        history += "Lost"
    history += "\n"

    history += f"Ascension {run.ascension}\n\n"

    # Compile floor information
    for i, act in enumerate(run.acts):
        history += f"Act {i+1} ({act.name}) floors:\n"
        for floor in act.floors:
            history += f"{floor.type}"
            history += f" ({floor.subtype})\n" if floor.subtype else "\n"
        history += "\n"

    # Remove duplicates from the deck and keep track of how many of each card there was
    card_counts = deduplicate_deck(run.deck)

    # Compile deck information
    history += f"Deck ({len(run.deck)} cards):\n"
    for card, count in card_counts.items():
        history += f"{count}x {card.name}"

        if card.upgrade_level == 1:
            history += "+"
        elif card.upgrade_level > 1:
            history += f" (level {card.upgrade_level})"
        history += "\n"
    history += "\n"

    # Compile relic information
    history += f"Relics: ({len(run.relics)}):\n"
    for relic in run.relics:
        history += f"{relic.name}\n"
    history += "\n"

    return history


def filter_runs(runs: list[STS2Run], character: str = "All", ascension: int | str = "All",
                ending: str = "All") -> list[STS2Run]:
    characters = [character] if character != "All" else STS2Characters
    ascensions = [int(ascension)] if ascension != "All" else STS2Ascensions

    filtered_runs = [run for run in runs if run.character in characters and run.ascension in ascensions]

    if ending == "Won":
        filtered_runs = [run for run in filtered_runs if run.win]
    elif ending == "Lost":
        filtered_runs = [run for run in filtered_runs if not run.win and not run.abandoned]
    elif ending == "Abandoned":
        filtered_runs = [run for run in filtered_runs if run.abandoned]

    return filtered_runs


def data_query(runs: list[STS2Run], query: str, character: str, ascension: int | str):
    response = {}

    if query == "Win Rate":
        runs_to_analyze = filter_runs(runs, character, ascension)

        num_runs = len(runs_to_analyze)
        wins = sum(run.win for run in runs_to_analyze)
        win_rate = wins / num_runs

        # Form response
        response["runs"] = num_runs
        response["wins"] = wins
        response["win_rate"] = win_rate
    elif query == "Pick Rate":
        # If character isn't "All", we're looking for the pick rate of a character
        if character != "All":
            runs_at_ascension = filter_runs(runs, ascension=ascension)
            picks_at_ascension = filter_runs(runs_at_ascension, character)

            num_runs = len(runs_at_ascension)
            picks = len(picks_at_ascension)
            pick_rate = picks / num_runs
        # If character is "All", we're looking for the pick rate of an ascension
        else:
            runs_at_ascension = filter_runs(runs, ascension=ascension)

            num_runs = len(runs)
            picks = len(runs_at_ascension)
            pick_rate = picks / num_runs

        # Form response
        response["runs"] = num_runs
        response["picks"] = picks
        response["pick_rate"] = pick_rate

    return response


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
        return 1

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

    # Report data from run files
    response = data_query(single_player_runs, "Win Rate", "All", "All")
    debug_print()
    debug_print(f'Wins: {response["wins"]}/{response["runs"]} ({response["win_rate"]*100:.1f}%)')

    debug_print()
    debug_print("Character pick rates:")
    for character in STS2Characters:
        response = data_query(single_player_runs, "Pick Rate", character, "All")
        debug_print(f'{character} runs: {response["picks"]}/{response["runs"]} ({response["pick_rate"]*100:.1f}%)')

    debug_print()
    debug_print("Character win rates:")
    for character in STS2Characters:
        response = data_query(single_player_runs, "Win Rate", character, "All")
        debug_print(f'{character} runs: {response["wins"]}/{response["runs"]} ({response["win_rate"]*100:.1f}%)')

    debug_print()
    debug_print("Ascension win rates:")
    for ascension in STS2Ascensions:
        response = data_query(single_player_runs, "Win Rate", "All", ascension)
        debug_print(f'Ascension {ascension} wins: {response["wins"]}/{response["runs"]} ({response["win_rate"]*100:.1f}%)')

    debug_print()
    run_of_interest = next((run for run in single_player_runs if run.file == "1795567843.run"), None)
    if not run_of_interest:
        run_of_interest = single_player_runs[0]

    run_history = show_run_history(run_of_interest)
    debug_print(run_history)

    return 0


if __name__ == "__main__":
    sys.exit(main())
