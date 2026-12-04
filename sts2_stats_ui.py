# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'sts2_stats_analyzer_gui.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QLabel,
    QMainWindow, QMenu, QMenuBar, QPlainTextEdit,
    QSizePolicy, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1242, 931)
        icon = QIcon()
        icon.addFile(u"assets/sts2_official/derived/main_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        self.actionLoadRunDirectory = QAction(MainWindow)
        self.actionLoadRunDirectory.setObjectName(u"actionLoadRunDirectory")
        self.actionSetArtAssetsDirectory = QAction(MainWindow)
        self.actionSetArtAssetsDirectory.setObjectName(u"actionSetArtAssetsDirectory")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.outputConsoleTextEdit = QPlainTextEdit(self.centralwidget)
        self.outputConsoleTextEdit.setObjectName(u"outputConsoleTextEdit")
        self.outputConsoleTextEdit.setGeometry(QRect(380, 10, 256, 192))
        self.characterDisplayLabel = QLabel(self.centralwidget)
        self.characterDisplayLabel.setObjectName(u"characterDisplayLabel")
        self.characterDisplayLabel.setGeometry(QRect(80, 210, 261, 321))
        self.runHistoryWidget = QWidget(self.centralwidget)
        self.runHistoryWidget.setObjectName(u"runHistoryWidget")
        self.runHistoryWidget.setGeometry(QRect(390, 220, 411, 351))
        self.gridLayoutWidget_2 = QWidget(self.runHistoryWidget)
        self.gridLayoutWidget_2.setObjectName(u"gridLayoutWidget_2")
        self.gridLayoutWidget_2.setGeometry(QRect(20, 10, 201, 80))
        self.runHistoryLayout = QGridLayout(self.gridLayoutWidget_2)
        self.runHistoryLayout.setObjectName(u"runHistoryLayout")
        self.runHistoryLayout.setContentsMargins(0, 0, 0, 0)
        self.deckLabel = QLabel(self.gridLayoutWidget_2)
        self.deckLabel.setObjectName(u"deckLabel")

        self.runHistoryLayout.addWidget(self.deckLabel, 0, 0, 1, 1)

        self.relicsLabel = QLabel(self.gridLayoutWidget_2)
        self.relicsLabel.setObjectName(u"relicsLabel")

        self.runHistoryLayout.addWidget(self.relicsLabel, 1, 0, 1, 1)

        self.deckComboBox = QComboBox(self.gridLayoutWidget_2)
        self.deckComboBox.setObjectName(u"deckComboBox")

        self.runHistoryLayout.addWidget(self.deckComboBox, 0, 1, 1, 1)

        self.relicsComboBox = QComboBox(self.gridLayoutWidget_2)
        self.relicsComboBox.setObjectName(u"relicsComboBox")

        self.runHistoryLayout.addWidget(self.relicsComboBox, 1, 1, 1, 1)

        self.runHistoryLayout.setColumnStretch(1, 1)
        self.relicDisplayLabel = QLabel(self.runHistoryWidget)
        self.relicDisplayLabel.setObjectName(u"relicDisplayLabel")
        self.relicDisplayLabel.setEnabled(True)
        self.relicDisplayLabel.setGeometry(QRect(270, 170, 100, 100))
        self.cardDisplayLabel = QLabel(self.runHistoryWidget)
        self.cardDisplayLabel.setObjectName(u"cardDisplayLabel")
        self.cardDisplayLabel.setGeometry(QRect(20, 110, 201, 221))
        self.runHistoryFloorWidget = QWidget(self.centralwidget)
        self.runHistoryFloorWidget.setObjectName(u"runHistoryFloorWidget")
        self.runHistoryFloorWidget.setGeometry(QRect(10, 580, 1201, 321))
        self.gridLayoutWidget_3 = QWidget(self.runHistoryFloorWidget)
        self.gridLayoutWidget_3.setObjectName(u"gridLayoutWidget_3")
        self.gridLayoutWidget_3.setGeometry(QRect(0, 0, 1201, 321))
        self.runHistoryFloorLayout = QGridLayout(self.gridLayoutWidget_3)
        self.runHistoryFloorLayout.setObjectName(u"runHistoryFloorLayout")
        self.runHistoryFloorLayout.setContentsMargins(0, 0, 0, 0)
        self.floor45Label = QLabel(self.gridLayoutWidget_3)
        self.floor45Label.setObjectName(u"floor45Label")

        self.runHistoryFloorLayout.addWidget(self.floor45Label, 2, 9, 1, 1)

        self.floor17Label = QLabel(self.gridLayoutWidget_3)
        self.floor17Label.setObjectName(u"floor17Label")

        self.runHistoryFloorLayout.addWidget(self.floor17Label, 0, 16, 1, 1)

        self.floor15Label = QLabel(self.gridLayoutWidget_3)
        self.floor15Label.setObjectName(u"floor15Label")

        self.runHistoryFloorLayout.addWidget(self.floor15Label, 0, 14, 1, 1)

        self.floor16Label = QLabel(self.gridLayoutWidget_3)
        self.floor16Label.setObjectName(u"floor16Label")

        self.runHistoryFloorLayout.addWidget(self.floor16Label, 0, 15, 1, 1)

        self.floor31Label = QLabel(self.gridLayoutWidget_3)
        self.floor31Label.setObjectName(u"floor31Label")

        self.runHistoryFloorLayout.addWidget(self.floor31Label, 1, 13, 1, 1)

        self.floor22Label = QLabel(self.gridLayoutWidget_3)
        self.floor22Label.setObjectName(u"floor22Label")

        self.runHistoryFloorLayout.addWidget(self.floor22Label, 1, 4, 1, 1)

        self.floor20Label = QLabel(self.gridLayoutWidget_3)
        self.floor20Label.setObjectName(u"floor20Label")

        self.runHistoryFloorLayout.addWidget(self.floor20Label, 1, 2, 1, 1)

        self.floor21Label = QLabel(self.gridLayoutWidget_3)
        self.floor21Label.setObjectName(u"floor21Label")

        self.runHistoryFloorLayout.addWidget(self.floor21Label, 1, 3, 1, 1)

        self.floor41Label = QLabel(self.gridLayoutWidget_3)
        self.floor41Label.setObjectName(u"floor41Label")

        self.runHistoryFloorLayout.addWidget(self.floor41Label, 2, 5, 1, 1)

        self.floor42Label = QLabel(self.gridLayoutWidget_3)
        self.floor42Label.setObjectName(u"floor42Label")

        self.runHistoryFloorLayout.addWidget(self.floor42Label, 2, 6, 1, 1)

        self.floor44Label = QLabel(self.gridLayoutWidget_3)
        self.floor44Label.setObjectName(u"floor44Label")

        self.runHistoryFloorLayout.addWidget(self.floor44Label, 2, 8, 1, 1)

        self.floor43Label = QLabel(self.gridLayoutWidget_3)
        self.floor43Label.setObjectName(u"floor43Label")

        self.runHistoryFloorLayout.addWidget(self.floor43Label, 2, 7, 1, 1)

        self.floor40Label = QLabel(self.gridLayoutWidget_3)
        self.floor40Label.setObjectName(u"floor40Label")

        self.runHistoryFloorLayout.addWidget(self.floor40Label, 2, 4, 1, 1)

        self.floor49Label = QLabel(self.gridLayoutWidget_3)
        self.floor49Label.setObjectName(u"floor49Label")

        self.runHistoryFloorLayout.addWidget(self.floor49Label, 2, 13, 1, 1)

        self.floor47Label = QLabel(self.gridLayoutWidget_3)
        self.floor47Label.setObjectName(u"floor47Label")

        self.runHistoryFloorLayout.addWidget(self.floor47Label, 2, 11, 1, 1)

        self.floor46Label = QLabel(self.gridLayoutWidget_3)
        self.floor46Label.setObjectName(u"floor46Label")

        self.runHistoryFloorLayout.addWidget(self.floor46Label, 2, 10, 1, 1)

        self.floor50Label = QLabel(self.gridLayoutWidget_3)
        self.floor50Label.setObjectName(u"floor50Label")

        self.runHistoryFloorLayout.addWidget(self.floor50Label, 2, 14, 1, 1)

        self.floor48Label = QLabel(self.gridLayoutWidget_3)
        self.floor48Label.setObjectName(u"floor48Label")

        self.runHistoryFloorLayout.addWidget(self.floor48Label, 2, 12, 1, 1)

        self.floor38Label = QLabel(self.gridLayoutWidget_3)
        self.floor38Label.setObjectName(u"floor38Label")

        self.runHistoryFloorLayout.addWidget(self.floor38Label, 2, 2, 1, 1)

        self.floor37Label = QLabel(self.gridLayoutWidget_3)
        self.floor37Label.setObjectName(u"floor37Label")

        self.runHistoryFloorLayout.addWidget(self.floor37Label, 2, 1, 1, 1)

        self.floor39Label = QLabel(self.gridLayoutWidget_3)
        self.floor39Label.setObjectName(u"floor39Label")

        self.runHistoryFloorLayout.addWidget(self.floor39Label, 2, 3, 1, 1)

        self.floor25Label = QLabel(self.gridLayoutWidget_3)
        self.floor25Label.setObjectName(u"floor25Label")

        self.runHistoryFloorLayout.addWidget(self.floor25Label, 1, 7, 1, 1)

        self.floor32Label = QLabel(self.gridLayoutWidget_3)
        self.floor32Label.setObjectName(u"floor32Label")

        self.runHistoryFloorLayout.addWidget(self.floor32Label, 1, 14, 1, 1)

        self.floor26Label = QLabel(self.gridLayoutWidget_3)
        self.floor26Label.setObjectName(u"floor26Label")

        self.runHistoryFloorLayout.addWidget(self.floor26Label, 1, 8, 1, 1)

        self.floor27Label = QLabel(self.gridLayoutWidget_3)
        self.floor27Label.setObjectName(u"floor27Label")

        self.runHistoryFloorLayout.addWidget(self.floor27Label, 1, 9, 1, 1)

        self.floor28Label = QLabel(self.gridLayoutWidget_3)
        self.floor28Label.setObjectName(u"floor28Label")

        self.runHistoryFloorLayout.addWidget(self.floor28Label, 1, 10, 1, 1)

        self.floor29Label = QLabel(self.gridLayoutWidget_3)
        self.floor29Label.setObjectName(u"floor29Label")

        self.runHistoryFloorLayout.addWidget(self.floor29Label, 1, 11, 1, 1)

        self.floor30Label = QLabel(self.gridLayoutWidget_3)
        self.floor30Label.setObjectName(u"floor30Label")

        self.runHistoryFloorLayout.addWidget(self.floor30Label, 1, 12, 1, 1)

        self.floor12Label = QLabel(self.gridLayoutWidget_3)
        self.floor12Label.setObjectName(u"floor12Label")

        self.runHistoryFloorLayout.addWidget(self.floor12Label, 0, 11, 1, 1)

        self.floor4Label = QLabel(self.gridLayoutWidget_3)
        self.floor4Label.setObjectName(u"floor4Label")

        self.runHistoryFloorLayout.addWidget(self.floor4Label, 0, 3, 1, 1)

        self.floor1Label = QLabel(self.gridLayoutWidget_3)
        self.floor1Label.setObjectName(u"floor1Label")

        self.runHistoryFloorLayout.addWidget(self.floor1Label, 0, 0, 1, 1)

        self.floor8Label = QLabel(self.gridLayoutWidget_3)
        self.floor8Label.setObjectName(u"floor8Label")

        self.runHistoryFloorLayout.addWidget(self.floor8Label, 0, 7, 1, 1)

        self.floor10Label = QLabel(self.gridLayoutWidget_3)
        self.floor10Label.setObjectName(u"floor10Label")

        self.runHistoryFloorLayout.addWidget(self.floor10Label, 0, 9, 1, 1)

        self.floor11Label = QLabel(self.gridLayoutWidget_3)
        self.floor11Label.setObjectName(u"floor11Label")

        self.runHistoryFloorLayout.addWidget(self.floor11Label, 0, 10, 1, 1)

        self.floor9Label = QLabel(self.gridLayoutWidget_3)
        self.floor9Label.setObjectName(u"floor9Label")

        self.runHistoryFloorLayout.addWidget(self.floor9Label, 0, 8, 1, 1)

        self.floor23Label = QLabel(self.gridLayoutWidget_3)
        self.floor23Label.setObjectName(u"floor23Label")

        self.runHistoryFloorLayout.addWidget(self.floor23Label, 1, 5, 1, 1)

        self.floor7Label = QLabel(self.gridLayoutWidget_3)
        self.floor7Label.setObjectName(u"floor7Label")

        self.runHistoryFloorLayout.addWidget(self.floor7Label, 0, 6, 1, 1)

        self.floor33Label = QLabel(self.gridLayoutWidget_3)
        self.floor33Label.setObjectName(u"floor33Label")

        self.runHistoryFloorLayout.addWidget(self.floor33Label, 1, 15, 1, 1)

        self.floor35Label = QLabel(self.gridLayoutWidget_3)
        self.floor35Label.setObjectName(u"floor35Label")

        self.runHistoryFloorLayout.addWidget(self.floor35Label, 1, 17, 1, 1)

        self.floor34Label = QLabel(self.gridLayoutWidget_3)
        self.floor34Label.setObjectName(u"floor34Label")

        self.runHistoryFloorLayout.addWidget(self.floor34Label, 1, 16, 1, 1)

        self.floor19Label = QLabel(self.gridLayoutWidget_3)
        self.floor19Label.setObjectName(u"floor19Label")

        self.runHistoryFloorLayout.addWidget(self.floor19Label, 1, 1, 1, 1)

        self.floor3Label = QLabel(self.gridLayoutWidget_3)
        self.floor3Label.setObjectName(u"floor3Label")

        self.runHistoryFloorLayout.addWidget(self.floor3Label, 0, 2, 1, 1)

        self.floor18Label = QLabel(self.gridLayoutWidget_3)
        self.floor18Label.setObjectName(u"floor18Label")

        self.runHistoryFloorLayout.addWidget(self.floor18Label, 1, 0, 1, 1)

        self.floor2Label = QLabel(self.gridLayoutWidget_3)
        self.floor2Label.setObjectName(u"floor2Label")

        self.runHistoryFloorLayout.addWidget(self.floor2Label, 0, 1, 1, 1)

        self.floor36Label = QLabel(self.gridLayoutWidget_3)
        self.floor36Label.setObjectName(u"floor36Label")

        self.runHistoryFloorLayout.addWidget(self.floor36Label, 2, 0, 1, 1)

        self.floor13Label = QLabel(self.gridLayoutWidget_3)
        self.floor13Label.setObjectName(u"floor13Label")

        self.runHistoryFloorLayout.addWidget(self.floor13Label, 0, 12, 1, 1)

        self.floor24Label = QLabel(self.gridLayoutWidget_3)
        self.floor24Label.setObjectName(u"floor24Label")

        self.runHistoryFloorLayout.addWidget(self.floor24Label, 1, 6, 1, 1)

        self.floor5Label = QLabel(self.gridLayoutWidget_3)
        self.floor5Label.setObjectName(u"floor5Label")

        self.runHistoryFloorLayout.addWidget(self.floor5Label, 0, 4, 1, 1)

        self.floor6Label = QLabel(self.gridLayoutWidget_3)
        self.floor6Label.setObjectName(u"floor6Label")

        self.runHistoryFloorLayout.addWidget(self.floor6Label, 0, 5, 1, 1)

        self.floor14Label = QLabel(self.gridLayoutWidget_3)
        self.floor14Label.setObjectName(u"floor14Label")

        self.runHistoryFloorLayout.addWidget(self.floor14Label, 0, 13, 1, 1)

        self.floor51Label = QLabel(self.gridLayoutWidget_3)
        self.floor51Label.setObjectName(u"floor51Label")

        self.runHistoryFloorLayout.addWidget(self.floor51Label, 2, 15, 1, 1)

        self.widget = QWidget(self.centralwidget)
        self.widget.setObjectName(u"widget")
        self.widget.setGeometry(QRect(11, 14, 171, 126))
        self.queryLayout = QGridLayout(self.widget)
        self.queryLayout.setObjectName(u"queryLayout")
        self.queryLayout.setContentsMargins(0, 0, 0, 0)
        self.queryComboBox = QComboBox(self.widget)
        self.queryComboBox.setObjectName(u"queryComboBox")

        self.queryLayout.addWidget(self.queryComboBox, 0, 1, 1, 1)

        self.queryLabel = QLabel(self.widget)
        self.queryLabel.setObjectName(u"queryLabel")

        self.queryLayout.addWidget(self.queryLabel, 0, 0, 1, 1)

        self.characterSelectLabel = QLabel(self.widget)
        self.characterSelectLabel.setObjectName(u"characterSelectLabel")

        self.queryLayout.addWidget(self.characterSelectLabel, 1, 0, 1, 1)

        self.characterSelectComboBox = QComboBox(self.widget)
        self.characterSelectComboBox.setObjectName(u"characterSelectComboBox")

        self.queryLayout.addWidget(self.characterSelectComboBox, 1, 1, 1, 1)

        self.ascensionSelectLabel = QLabel(self.widget)
        self.ascensionSelectLabel.setObjectName(u"ascensionSelectLabel")

        self.queryLayout.addWidget(self.ascensionSelectLabel, 2, 0, 1, 1)

        self.runSelectLabel = QLabel(self.widget)
        self.runSelectLabel.setObjectName(u"runSelectLabel")

        self.queryLayout.addWidget(self.runSelectLabel, 4, 0, 1, 1)

        self.runSelectComboBox = QComboBox(self.widget)
        self.runSelectComboBox.setObjectName(u"runSelectComboBox")

        self.queryLayout.addWidget(self.runSelectComboBox, 4, 1, 1, 1)

        self.ascensionSelectComboBox = QComboBox(self.widget)
        self.ascensionSelectComboBox.setObjectName(u"ascensionSelectComboBox")

        self.queryLayout.addWidget(self.ascensionSelectComboBox, 2, 1, 1, 1)

        self.runEndingLabel = QLabel(self.widget)
        self.runEndingLabel.setObjectName(u"runEndingLabel")

        self.queryLayout.addWidget(self.runEndingLabel, 3, 0, 1, 1)

        self.runEndingComboBox = QComboBox(self.widget)
        self.runEndingComboBox.setObjectName(u"runEndingComboBox")

        self.queryLayout.addWidget(self.runEndingComboBox, 3, 1, 1, 1)

        self.queryLayout.setColumnStretch(1, 1)
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1242, 21))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionLoadRunDirectory)
        self.menuFile.addAction(self.actionSetArtAssetsDirectory)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Slay the Spire 2 Stats Analyzer", None))
        self.actionLoadRunDirectory.setText(QCoreApplication.translate("MainWindow", u"Load Run Directory", None))
        self.actionSetArtAssetsDirectory.setText(QCoreApplication.translate("MainWindow", u"Set Art Assets Directory", None))
        self.characterDisplayLabel.setText("")
        self.deckLabel.setText(QCoreApplication.translate("MainWindow", u"Deck", None))
        self.relicsLabel.setText(QCoreApplication.translate("MainWindow", u"Relics", None))
        self.relicDisplayLabel.setText("")
        self.cardDisplayLabel.setText("")
        self.floor45Label.setText("")
        self.floor17Label.setText("")
        self.floor15Label.setText("")
        self.floor16Label.setText("")
        self.floor31Label.setText("")
        self.floor22Label.setText("")
        self.floor20Label.setText("")
        self.floor21Label.setText("")
        self.floor41Label.setText("")
        self.floor42Label.setText("")
        self.floor44Label.setText("")
        self.floor43Label.setText("")
        self.floor40Label.setText("")
        self.floor49Label.setText("")
        self.floor47Label.setText("")
        self.floor46Label.setText("")
        self.floor50Label.setText("")
        self.floor48Label.setText("")
        self.floor38Label.setText("")
        self.floor37Label.setText("")
        self.floor39Label.setText("")
        self.floor25Label.setText("")
        self.floor32Label.setText("")
        self.floor26Label.setText("")
        self.floor27Label.setText("")
        self.floor28Label.setText("")
        self.floor29Label.setText("")
        self.floor30Label.setText("")
        self.floor12Label.setText("")
        self.floor4Label.setText("")
        self.floor1Label.setText("")
        self.floor8Label.setText("")
        self.floor10Label.setText("")
        self.floor11Label.setText("")
        self.floor9Label.setText("")
        self.floor23Label.setText("")
        self.floor7Label.setText("")
        self.floor33Label.setText("")
        self.floor35Label.setText("")
        self.floor34Label.setText("")
        self.floor19Label.setText("")
        self.floor3Label.setText("")
        self.floor18Label.setText("")
        self.floor2Label.setText("")
        self.floor36Label.setText("")
        self.floor13Label.setText("")
        self.floor24Label.setText("")
        self.floor5Label.setText("")
        self.floor6Label.setText("")
        self.floor14Label.setText("")
        self.floor51Label.setText("")
        self.queryLabel.setText(QCoreApplication.translate("MainWindow", u"Query", None))
        self.characterSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Character", None))
        self.ascensionSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Ascension", None))
        self.runSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Run", None))
        self.runEndingLabel.setText(QCoreApplication.translate("MainWindow", u"Ending", None))
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

