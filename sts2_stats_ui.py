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
from PySide6.QtWidgets import (QApplication, QComboBox, QGridLayout, QLabel,
    QMainWindow, QMenuBar, QPlainTextEdit, QSizePolicy,
    QStatusBar, QWidget)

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
        self.gridLayoutWidget = QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName(u"gridLayoutWidget")
        self.gridLayoutWidget.setGeometry(QRect(10, 10, 191, 80))
        self.queryLayout = QGridLayout(self.gridLayoutWidget)
        self.queryLayout.setObjectName(u"queryLayout")
        self.queryLayout.setContentsMargins(0, 0, 0, 0)
        self.characterSelectComboBox = QComboBox(self.gridLayoutWidget)
        self.characterSelectComboBox.setObjectName(u"characterSelectComboBox")

        self.queryLayout.addWidget(self.characterSelectComboBox, 0, 1, 1, 1)

        self.ascensionSelectLabel = QLabel(self.gridLayoutWidget)
        self.ascensionSelectLabel.setObjectName(u"ascensionSelectLabel")

        self.queryLayout.addWidget(self.ascensionSelectLabel, 1, 0, 1, 1)

        self.characterSelectLabel = QLabel(self.gridLayoutWidget)
        self.characterSelectLabel.setObjectName(u"characterSelectLabel")

        self.queryLayout.addWidget(self.characterSelectLabel, 0, 0, 1, 1)

        self.ascensionSelectComboBox = QComboBox(self.gridLayoutWidget)
        self.ascensionSelectComboBox.setObjectName(u"ascensionSelectComboBox")

        self.queryLayout.addWidget(self.ascensionSelectComboBox, 1, 1, 1, 1)

        self.queryLabel = QLabel(self.gridLayoutWidget)
        self.queryLabel.setObjectName(u"queryLabel")

        self.queryLayout.addWidget(self.queryLabel, 2, 0, 1, 1)

        self.queryComboBox = QComboBox(self.gridLayoutWidget)
        self.queryComboBox.setObjectName(u"queryComboBox")

        self.queryLayout.addWidget(self.queryComboBox, 2, 1, 1, 1)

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
        self.ascensionSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Ascension", None))
        self.characterSelectLabel.setText(QCoreApplication.translate("MainWindow", u"Character", None))
        self.queryLabel.setText(QCoreApplication.translate("MainWindow", u"Query", None))
    # retranslateUi

