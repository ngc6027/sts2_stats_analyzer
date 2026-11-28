import sys
import getpass
from pathlib import Path

from PySide6.QtWidgets import QApplication, QMainWindow

from sts2_stats_ui import Ui_MainWindow
import utils.sts2_data

debug_mode = True

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        character_select_options = ["Any", "Ironclad", "Silent", "Regent", "Necrobinder", "Defect", "Fool"]
        self.ui.characterSelectComboBox.clear()
        self.ui.characterSelectComboBox.addItems(character_select_options)
        self.ui.characterSelectComboBox.currentIndexChanged.connect(self.on_char_select_index_changed)

        ascension_select_options = ["Any"]
        ascension_select_options.extend([str(i) for i in range(11)])
        self.ui.ascensionSelectComboBox.clear()
        self.ui.ascensionSelectComboBox.addItems(ascension_select_options)

        self.ui.outputConsoleTextEdit.setReadOnly(True)

    def on_char_select_index_changed(self):
        self.ui.outputConsoleTextEdit.setPlainText(f"Hello {self.ui.characterSelectComboBox.currentText()}!")


def debug_print(str=""):
    if debug_mode:
        print(str)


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
    all_runs = utils.sts2_data.load_runs(default_dir)

    # TODO

    # Launch GUI
    app = QApplication()
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    sys.exit(main())
