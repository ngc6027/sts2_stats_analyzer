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
        MainWindow.resize(654, 454)
        icon = QIcon()
        icon.addFile(u"assets/sts2_official/backgrounds/main_icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        self.actionLoad_Directory = QAction(MainWindow)
        self.actionLoad_Directory.setObjectName(u"actionLoad_Directory")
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

        self.characterDisplayLabel = QLabel(self.centralwidget)
        self.characterDisplayLabel.setObjectName(u"characterDisplayLabel")
        self.characterDisplayLabel.setGeometry(QRect(220, 20, 151, 251))
        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 654, 21))
        self.menuFile = QMenu(self.menubar)
        self.menuFile.setObjectName(u"menuFile")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuFile.menuAction())
        self.menuFile.addAction(self.actionLoad_Directory)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Slay the Spire 2 Stats Analyzer", None))
        self.actionLoad_Directory.setText(QCoreApplication.translate("MainWindow", u"Load Directory", None))
        self.ascensionSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Ascension", None))
        self.queryLabel.setText(QCoreApplication.translate("MainWindow", u"Query", None))
        self.characterSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Character", None))
        self.runSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Run", None))
        self.characterDisplayLabel.setText("")
        self.menuFile.setTitle(QCoreApplication.translate("MainWindow", u"File", None))
    # retranslateUi

