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
        MainWindow.resize(824, 609)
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
        self.gridLayoutWidget = QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(10, 10, 191, 121))
        self.queryLayout = QGridLayout(self.gridLayoutWidget)
        self.queryLayout.setObjectName(u"queryLayout")
        self.queryLayout.setContentsMargins(0, 0, 0, 0)
        self.characterSelectComboBox = QComboBox(self.gridLayoutWidget)
        self.characterSelectComboBox.setObjectName(u"characterSelectComboBox")

        self.queryLayout.addWidget(self.characterSelectComboBox, 0, 1, 1, 1)

        self.ascensionSelectComboBox = QComboBox(self.gridLayoutWidget)
        self.ascensionSelectComboBox.setObjectName(u"ascensionSelectComboBox")

        self.queryLayout.addWidget(self.ascensionSelectComboBox, 1, 1, 1, 1)

        self.ascensionSelectLabel = QLabel(self.gridLayoutWidget)
        self.ascensionSelectLabel.setObjectName(u"ascensionSelectLabel")

        self.queryLayout.addWidget(self.ascensionSelectLabel, 1, 0, 1, 1)

        self.queryLabel = QLabel(self.gridLayoutWidget)
        self.queryLabel.setObjectName(u"queryLabel")

        self.queryLayout.addWidget(self.queryLabel, 2, 0, 1, 1)

        self.characterSelectLabel = QLabel(self.gridLayoutWidget)
        self.characterSelectLabel.setObjectName(u"characterSelectLabel")

        self.queryLayout.addWidget(self.characterSelectLabel, 0, 0, 1, 1)

        self.queryComboBox = QComboBox(self.gridLayoutWidget)
        self.queryComboBox.setObjectName(u"queryComboBox")

        self.queryLayout.addWidget(self.queryComboBox, 2, 1, 1, 1)

        self.runSelectLabel = QLabel(self.gridLayoutWidget)
        self.runSelectLabel.setObjectName(u"runSelectLabel")

        self.queryLayout.addWidget(self.runSelectLabel, 3, 0, 1, 1)

        self.runSelectComboBox = QComboBox(self.gridLayoutWidget)
        self.runSelectComboBox.setObjectName(u"runSelectComboBox")

        self.queryLayout.addWidget(self.runSelectComboBox, 3, 1, 1, 1)

        self.queryLayout.setColumnStretch(1, 1)
        self.characterDisplayLabel = QLabel(self.centralwidget)
        self.characterDisplayLabel.setObjectName(u"characterDisplayLabel")
        self.characterDisplayLabel.setGeometry(QRect(220, 20, 151, 251))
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
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 824, 21))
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
        self.ascensionSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Ascension", None))
        self.queryLabel.setText(QCoreApplication.translate("MainWindow", u"Query", None))
        self.characterSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Character", None))
        self.runSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Run", None))
        self.characterDisplayLabel.setText("")
        self.deckLabel.setText(QCoreApplication.translate("MainWindow", u"Deck", None))
        self.relicsLabel.setText(QCoreApplication.translate("MainWindow", u"Relics", None))
        self.relicDisplayLabel.setText("")
        self.cardDisplayLabel.setText("")
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

