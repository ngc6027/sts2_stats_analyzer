import sys
import getpass
from pathlib import Path

from PySide6.QtWidgets import QApplication, QMainWindow

from sts2_stats_ui import Ui_MainWindow
import utils.sts2_data

debug_mode = True

class MainWindow(QMainWindow):
    def __init__(self):
        # Initialize the UI
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        # Populate the character select options
        character_select_options = ["All"] + utils.sts2_data.STS2Characters
        self.ui.characterSelectComboBox.clear()
        self.ui.characterSelectComboBox.addItems(character_select_options)
        self.ui.characterSelectComboBox.currentIndexChanged.connect(self.on_any_query_changed)

        # Populate the ascension options
        ascension_select_options = ["All"] + [str(i) for i in utils.sts2_data.STS2Ascensions]
        self.ui.ascensionSelectComboBox.clear()
        self.ui.ascensionSelectComboBox.addItems(ascension_select_options)
        self.ui.ascensionSelectComboBox.currentIndexChanged.connect(self.on_any_query_changed)

        # Populate the query options
        query_select_options = ["Win Rate", "Pick Rate"]
        self.ui.queryComboBox.clear()
        self.ui.queryComboBox.addItems(query_select_options)
        self.ui.queryComboBox.currentIndexChanged.connect(self.on_any_query_changed)

        # Load runs from the default directory
        self.load_runs()

        # Initialize the output box
        self.ui.outputConsoleTextEdit.setReadOnly(True)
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

    def on_any_query_changed(self):
        character = self.ui.characterSelectComboBox.currentText()
        ascension = self.ui.ascensionSelectComboBox.currentText()
        query = self.ui.queryComboBox.currentText()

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


def debug_print(str=""):
    if debug_mode:
        print(str)


def main() -> int:
    # Launch GUI
    app = QApplication()
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
