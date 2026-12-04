import sys
import ctypes
import getpass
from pathlib import Path

from PySide6.QtWidgets import QApplication, QMainWindow, QFileDialog, QLabel
from PySide6.QtGui import QPixmap
from PySide6.QtCore import Qt, QFileInfo, QSignalBlocker

from sts2_stats_ui import Ui_MainWindow
import utils.sts2_data

debug_mode = True

class MainWindow(QMainWindow):
    def __init__(self):
        # Set default art assets directory, resolve link if necessary
        default_art_assets_directory = "./assets/sts2_official/export.lnk"
        file_info = QFileInfo(default_art_assets_directory)
        if file_info.isSymLink():
            self.art_assets_directory = file_info.symLinkTarget()
        else:
            self.art_assets_directory = default_art_assets_directory

        self.last_query = ""

        # Initialize the UI
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # # Populate the toolbar
        self.ui.actionLoadRunDirectory.triggered.connect(self.select_run_directory)
        self.ui.actionSetArtAssetsDirectory.triggered.connect(self.select_art_assets_directory)

        # # Populate the UI elements
        # Populate the query options
        query_select_options = ["Win Rate", "Pick Rate", "Run History"]
        self.ui.queryComboBox.clear()
        self.ui.queryComboBox.addItems(query_select_options)
        self.ui.queryComboBox.currentIndexChanged.connect(self.on_any_query_changed)

        # Populate the character select options
        character_select_options = ["All"] + utils.sts2_data.STS2Characters
        self.ui.characterSelectComboBox.clear()
        self.ui.characterSelectComboBox.addItems(character_select_options)
        self.ui.characterSelectComboBox.currentIndexChanged.connect(self.on_any_query_changed)
        self.ui.characterSelectComboBox.setEditable(True)

        # Populate the ascension options
        ascension_select_options = ["All"] + [str(i) for i in utils.sts2_data.STS2Ascensions]
        self.ui.ascensionSelectComboBox.clear()
        self.ui.ascensionSelectComboBox.addItems(ascension_select_options)
        self.ui.ascensionSelectComboBox.currentIndexChanged.connect(self.on_any_query_changed)
        self.ui.ascensionSelectComboBox.setEditable(True)

        # Populate the run endings options
        run_ending_options = ["All", "Won", "Lost", "Abandoned"]
        self.ui.runEndingComboBox.clear()
        self.ui.runEndingComboBox.addItems(run_ending_options)
        self.ui.runEndingComboBox.currentIndexChanged.connect(self.on_any_query_changed)

        # Set up the runs box
        self.ui.runSelectComboBox.setEnabled(False)
        self.ui.runSelectComboBox.currentIndexChanged.connect(self.display_run_history)
        self.ui.runSelectComboBox.setEditable(True)

        # Set up the run history combo/display boxes
        self.ui.relicsComboBox.currentIndexChanged.connect(self.on_relic_selection_change)
        self.ui.deckComboBox.currentIndexChanged.connect(self.on_deck_selection_change)

        # Create lists of display boxes for floors
        act1FloorLabels = [self.ui.floor1Label, self.ui.floor2Label, self.ui.floor3Label, self.ui.floor4Label,
                      self.ui.floor5Label, self.ui.floor6Label, self.ui.floor7Label, self.ui.floor8Label,
                      self.ui.floor9Label, self.ui.floor10Label, self.ui.floor11Label, self.ui.floor12Label,
                      self.ui.floor13Label, self.ui.floor14Label, self.ui.floor15Label, self.ui.floor16Label,
                      self.ui.floor17Label]
        # Act 2 is usually 16 floors, but the Golden Compass makes a path that's 18 floors
        act2FloorLabels = [self.ui.floor18Label, self.ui.floor19Label, self.ui.floor20Label, self.ui.floor21Label,
                      self.ui.floor22Label, self.ui.floor23Label, self.ui.floor24Label, self.ui.floor25Label,
                      self.ui.floor26Label, self.ui.floor27Label, self.ui.floor28Label, self.ui.floor29Label,
                      self.ui.floor30Label, self.ui.floor31Label, self.ui.floor32Label, self.ui.floor33Label,
                      self.ui.floor34Label, self.ui.floor35Label]
        # Act 3 is usually 16 floors but increases to 17 floors on Ascension 10 runs
        act3FloorLabels = [self.ui.floor36Label, self.ui.floor37Label, self.ui.floor38Label, self.ui.floor39Label,
                           self.ui.floor40Label, self.ui.floor41Label, self.ui.floor42Label, self.ui.floor43Label,
                           self.ui.floor44Label, self.ui.floor45Label, self.ui.floor46Label, self.ui.floor47Label,
                           self.ui.floor48Label, self.ui.floor49Label, self.ui.floor50Label, self.ui.floor51Label]
        self.actFloorLabels = [act1FloorLabels, act2FloorLabels, act3FloorLabels]

        # # Load runs from the default directory
        self.load_runs()

        # # Initialize the output box
        self.ui.outputConsoleTextEdit.setReadOnly(True)
        self.on_any_query_changed()

    def select_run_directory(self) -> str:
        directory = QFileDialog.getExistingDirectory(self, "Select Folder", "",
                                                     QFileDialog.Option.ShowDirsOnly)
        if directory:
            self.load_runs(directory)

    def select_art_assets_directory(self):
        directory = QFileDialog.getExistingDirectory(self, "Select Folder", "",
                                                     QFileDialog.Option.ShowDirsOnly)
        if directory:
            self.art_assets_directory = directory
            self.on_any_query_changed()

    def load_runs(self, directory=""):
        if directory == "":
            # # Set directories containing Slay the Spire 2 run history
            username = getpass.getuser()

            # Determine Steam ID
            steam_id = ""
            STS2_local_steam_path = Path(f"C:\\Users\\{username}\\AppData\\Roaming\\SlayTheSpire2\\steam")

            possible_steam_ids = [id.name for id in STS2_local_steam_path.iterdir() if id.is_dir()]
            steam_id = possible_steam_ids[0]

            # Formulate final run history directory
            profile = 1
            directory = STS2_local_steam_path / f"{steam_id}\\profile{profile}\\saves\\history"

        # Collect list of run files
        self.all_runs = utils.sts2_data.load_runs(directory)
        self.populate_run_options(self.all_runs)

    def populate_run_options(self, runs: list[utils.sts2_data.STS2Run], reload: bool = False):
        with QSignalBlocker(self.ui.runSelectComboBox):
            self.ui.runSelectComboBox.clear()
            self.ui.runSelectComboBox.addItems([run.file for run in runs])

        if reload:
            self.ui.runSelectComboBox.currentIndexChanged.emit(self.ui.runSelectComboBox.currentIndex())

    def configure_ui_for_query(self, query):
        if query != self.last_query:
            if query == "Run History":
                # Show/Hide UI elements for "Run History" query
                self.ui.runSelectComboBox.setEnabled(True)
                self.ui.runHistoryWidget.show()
                self.ui.runHistoryFloorWidget.show()
            else:
                # Show/hide UI elements for other queries
                self.ui.runSelectComboBox.setEnabled(False)
                self.ui.runHistoryWidget.hide()
                self.ui.runHistoryFloorWidget.hide()

        if query == "Run History":
            # Filter down run options based on other selection criteria
            character = self.ui.characterSelectComboBox.currentText()
            ascension = self.ui.ascensionSelectComboBox.currentText()
            ending = self.ui.runEndingComboBox.currentText()

            filtered_runs = utils.sts2_data.filter_runs(self.all_runs, character, ascension, ending)
            self.populate_run_options(filtered_runs)

        self.last_query = query

    def on_any_query_changed(self):
        character = self.ui.characterSelectComboBox.currentText()
        ascension = self.ui.ascensionSelectComboBox.currentText()
        query = self.ui.queryComboBox.currentText()

        self.configure_ui_for_query(query)

        if query == "Run History":
            self.display_run_history()
            return

        self.display_character(character)

        # TODO: want to parameterize this. Modes and single/multiplayer are already set up in sts2_data
        single_player_runs = [run for run in self.all_runs if run.game_mode == "standard" and not run.multiplayer]

        response = utils.sts2_data.data_query(single_player_runs, query, character, ascension)
        if query == "Win Rate":
            numerator = response["wins"]
            rate = response["win_rate"]
        elif query == "Pick Rate":
            numerator = response["picks"]
            rate = response["pick_rate"]

        display_str = f"Hello {character}!\n\n" if character != "All" else ""
        display_str += f"You have a {query.lower()} of {rate*100:.1f}% ({numerator}/{response['runs']}) "
        display_str += f"on all ascensions." if ascension == "All" else f"on Ascension {ascension}."

        self.ui.outputConsoleTextEdit.setPlainText(display_str)

    def on_relic_selection_change(self):
        relic = self.ui.relicsComboBox.currentText()
        self.display_selected_relic(relic)

    def on_deck_selection_change(self):
        card_display_name = self.ui.deckComboBox.currentText()
        self.display_selected_card(card_display_name, self.active_run, self.minimized_deck_map)

    def display_run_history(self):
        run_file = self.ui.runSelectComboBox.currentText()
        run = next((run for run in self.all_runs if run.file == run_file), None)

        # Clear previous run's display elements
        with QSignalBlocker(self.ui.relicsComboBox):
            self.ui.relicsComboBox.clear()

        with QSignalBlocker(self.ui.deckComboBox):
            self.ui.deckComboBox.clear()

            for act in self.actFloorLabels:
                for floorLabel in act:
                    floorLabel.clear()

        self.ui.cardDisplayLabel.clear()
        self.ui.relicDisplayLabel.clear()

        # Only if the selected run was found, populate its display elements
        if run:
            self.active_run = run
            history_str = utils.sts2_data.show_run_history(run)

            # Populate the relic box with relic names
            with QSignalBlocker(self.ui.relicsComboBox):
                self.ui.relicsComboBox.addItems([relic.name for relic in run.relics])
            self.ui.relicsComboBox.currentIndexChanged.emit(self.ui.relicsComboBox.currentIndex())

            # Reduce the deck to the minimum amount of strings to represent it
            minimized_deck = utils.sts2_data.deduplicate_deck(run.deck)
            self.minimized_deck_map: dict[str, utils.sts2_data.STS2Card] = {}

            # Keep upgrade levels in the strings in order to keep that information in the box's text
            # for later card display
            for card in minimized_deck:
                # Formulate display string
                if card.upgrade_level == 0:
                    display_str = card.name
                elif card.upgrade_level == 1:
                    display_str = f"{card.name}+"
                else:
                    display_str = f"{card.name} (level {card.upgrade_level})"

                # Correlate display string to underlying STS2Card
                self.minimized_deck_map[display_str] = card

            # Populate the deck box with card names
            with QSignalBlocker(self.ui.deckComboBox):
                self.ui.deckComboBox.addItems([name for name in self.minimized_deck_map])
            self.ui.deckComboBox.currentIndexChanged.emit(self.ui.deckComboBox.currentIndex())

            # Set the character and ascension in their respective boxes; display character art
            self.display_character(run.character)

            # Display map icons for each floor
            for i, act in enumerate(run.acts):
                for j, floor in enumerate(act.floors):
                    floorDisplayLabel = self.actFloorLabels[i][j]

                    self.display_map_icon(floor.type, floor.subtype, floorDisplayLabel)
        else:
            history_str = f"Could not find run file {run_file}"

        self.ui.outputConsoleTextEdit.setPlainText(history_str)

    def display_item(self, file: str, target: QLabel, hover_text: str = "", fallback_str: str = ""):
        target.clear()
        pixmap = QPixmap(file)

        if not pixmap.isNull():
            scaled_pixmap = pixmap.scaled(
                target.size(),
                Qt.KeepAspectRatio,
                Qt.SmoothTransformation,
            )
            target.setPixmap(scaled_pixmap)
            target.setToolTip(hover_text)
        else:
            if fallback_str:
                target.setWordWrap(True)
                target.setAlignment(Qt.AlignmentFlag.AlignCenter)
                target.setText(fallback_str)

    def display_character(self, character: str):
        character_name = character.lower()

        if character_name == "all":
            asset_file = f"assets/sts2_official/derived/characters/{character_name}"
        else:
            asset_file = f"{self.art_assets_directory}/characters/{character_name}"

        self. display_item(asset_file, self.ui.characterDisplayLabel, character)

    def display_selected_relic(self, relic: str):
        relic_name = relic.replace(" ", "_").lower()
        asset_file = f"{self.art_assets_directory}/relics/{relic_name}"

        self.display_item(asset_file, self.ui.relicDisplayLabel, relic)

    def display_selected_card(self, card_display_name: str, run: utils.sts2_data.STS2Run,
                              minimized_deck_map: dict[str, utils.sts2_data.STS2Card]):
        character = run.character
        card = minimized_deck_map[card_display_name]
        card_file_name = card.name.replace(" ", "_").lower()

        # Handle special cases where the card name doesn't directly correspond to the file name
        # Add character name to card if it's a basic "strike" or "defend" card
        if card_file_name in ["strike", "defend"]:
            card_file_name += f"_{character.lower()}"
        # Handle "Mad Science", a card crafted during a run with many variants
        elif card_file_name in ["mad_science"]:
            for special_property in card.special_properties:
                card_file_name += f"_{special_property}"

        # Find the right card art asset depending on the upgrade value
        asset_dir = f"{self.art_assets_directory}/cards"
        if card.upgrade_level == 0:
            asset_file = f"{asset_dir}/{card_file_name}"
        elif card.upgrade_level == 1:
            asset_file = f"{asset_dir}/{card_file_name}_plus"
        else:
            if card.upgrade_level < 6:
                asset_file = f"{asset_dir}/{card_file_name}_plus{card.upgrade_level}"
            else:
                asset_file = f"{asset_dir}/{card_file_name}_plus6"

        # Display the card
        self.display_item(asset_file, self.ui.cardDisplayLabel, card_display_name, "This card may have been removed from the game.")

    def display_map_icon(self, floor_type: str, floor_subtype: str, label: QLabel):
        display_name = f"{floor_type} ({floor_subtype})" if floor_subtype else f"{floor_type}"
        floor_type = floor_type.replace(" ", "")

        if floor_type == "Ancient":
            ancient_name = floor_subtype.replace(" ", "")
            icon_file = f"assets/wiki.gg/run_history_icons/ancients/StS2_Icon{ancient_name}"
        elif floor_type == "Boss":
            boss_name = floor_subtype.replace(" ", "")
            icon_file = f"assets/wiki.gg/run_history_icons/bosses/StS2_Icon_{boss_name}Boss"
        else:
            icon_file = f"assets/wiki.gg/map_icons/StS2_Map-{floor_type}"

            # For ? rooms, ignore the "Unknown" string
            if floor_type == "Unknown":
                display_name = f"{floor_subtype}"

        self.display_item(icon_file, label, display_name)

def debug_print(str=""):
    if debug_mode:
        print(str)


def main() -> int:
    # Create unique appid to tell Windows to change taskbar icon
    if sys.platform == "win32":
        appid = "ngc6027d.SlayTheSpire2StatsAnalyzer"
        ctypes.windll.shell32.SetCurrentProcessExplicitAppUserModelID(appid)

    # Launch GUI
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
