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
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QLabel, QMainWindow,
    QMenuBar, QPlainTextEdit, QSizePolicy, QStatusBar,
    QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(495, 250)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.outputConsoleTextEdit = QPlainTextEdit(self.centralwidget)
        self.outputConsoleTextEdit.setObjectName(u"outputConsoleTextEdit")
        self.outputConsoleTextEdit.setGeometry(QRect(220, 10, 256, 192))
        self.verticalLayoutWidget = QWidget(self.centralwidget)
        self.verticalLayoutWidget.setObjectName(u"verticalLayoutWidget")
        self.verticalLayoutWidget.setGeometry(QRect(10, 20, 111, 41))
        self.characterSelectLayout = QVBoxLayout(self.verticalLayoutWidget)
        self.characterSelectLayout.setObjectName(u"characterSelectLayout")
        self.characterSelectLayout.setContentsMargins(0, 0, 0, 0)
        self.characterSelectLabel = QLabel(self.verticalLayoutWidget)
        self.characterSelectLabel.setObjectName(u"characterSelectLabel")

        self.characterSelectLayout.addWidget(self.characterSelectLabel)

        self.characterSelectComboBox = QComboBox(self.verticalLayoutWidget)
        self.characterSelectComboBox.setObjectName(u"characterSelectComboBox")

        self.characterSelectLayout.addWidget(self.characterSelectComboBox)

        self.verticalLayoutWidget_2 = QWidget(self.centralwidget)
        self.verticalLayoutWidget_2.setObjectName(u"verticalLayoutWidget_2")
        self.verticalLayoutWidget_2.setGeometry(QRect(120, 20, 71, 41))
        self.ascensionSelectLayout = QVBoxLayout(self.verticalLayoutWidget_2)
        self.ascensionSelectLayout.setObjectName(u"ascensionSelectLayout")
        self.ascensionSelectLayout.setContentsMargins(0, 0, 0, 0)
        self.ascensionSelectLabel = QLabel(self.verticalLayoutWidget_2)
        self.ascensionSelectLabel.setObjectName(u"ascensionSelectLabel")

        self.ascensionSelectLayout.addWidget(self.ascensionSelectLabel)

        self.ascensionSelectComboBox = QComboBox(self.verticalLayoutWidget_2)
        self.ascensionSelectComboBox.setObjectName(u"ascensionSelectComboBox")

        self.ascensionSelectLayout.addWidget(self.ascensionSelectComboBox)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 495, 21))
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Slay the Spire 2 Stats Analyzer", None))
        self.characterSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Character", None))
        self.ascensionSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Ascension", None))
    # retranslateUi

