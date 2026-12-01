# Slay the Spire 2 Stats Analyzer

## Running the GUI
- Install requirements.txt dependencies
- Obtain official game art by running the [Spire Codex Art Exporter mod](https://steamcommunity.com/sharedfiles/filedetails/?id=3776092288) and saving the assets on your computer
    - By default, the art assets directory is set to `assets\sts2_official\export.lnk`. You can either link `export.lnk` to where you saved the assets or you can select File->Set Art Assets Directory after starting the GUI.
- Run the main program from the command line, e.g. `py .\sts2_stats_analyzer_gui.py`
- Select File->Set Art Assets Directory and select the folder you used with the art exporter mod

## Editing and Building the GUI
- UI file can be opened and edited with Qt Designer
- The ui.py file is generated from the UI file with `pyside6-uic.exe .\sts2_stats_analyzer_gui.ui -o sts2_stats_ui.py`

## Attributions
Official game art was obtained via in-game rendering with the [Spire Codex Art Exporter mod](https://spire-codex.com/exporter). As noted on the [Steam Workshop page for the mod](https://steamcommunity.com/sharedfiles/filedetails/?id=3776092288), all art belongs to Mega Crit, the makers of Slay the Spire 2. I claim no ownership and will remove the art from this project if asked.

Art not obtained via in-game rendering was obtained from [Slay the Spire 2's wiki.gg page](https://slaythespire.wiki.gg/wiki/Slay_the_Spire_2:Main).
