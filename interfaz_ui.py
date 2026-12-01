# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'intento5.ui'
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
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QListWidget, QListWidgetItem,
    QMainWindow, QMenu, QMenuBar, QPushButton,
    QSizePolicy, QSpinBox, QStatusBar, QTableWidget,
    QTableWidgetItem, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1147, 894)
        MainWindow.setStyleSheet(u"background-color: rgb(192, 191, 188);\n"
"border-color: rgb(119, 118, 123);\n"
"selection-color: rgb(255, 255, 255);")
        self.actionAbrir_CSV = QAction(MainWindow)
        self.actionAbrir_CSV.setObjectName(u"actionAbrir_CSV")
        self.actionCerrar = QAction(MainWindow)
        self.actionCerrar.setObjectName(u"actionCerrar")
        self.actionCerrar_2 = QAction(MainWindow)
        self.actionCerrar_2.setObjectName(u"actionCerrar_2")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayoutWidget = QWidget(self.centralwidget)
        self.horizontalLayoutWidget.setObjectName(u"horizontalLayoutWidget")
        self.horizontalLayoutWidget.setGeometry(QRect(19, 20, 351, 251))
        self.horizontalLayout = QHBoxLayout(self.horizontalLayoutWidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
        self.widget_5 = QWidget(self.horizontalLayoutWidget)
        self.widget_5.setObjectName(u"widget_5")
        self.widget_5.setStyleSheet(u"QWidget#widget_5{\n"
"\n"
"	background-color: rgb(192, 191, 188);\n"
"    border: 1px solid #696363;\n"
"}")
        self.boton_analizar = QPushButton(self.widget_5)
        self.boton_analizar.setObjectName(u"boton_analizar")
        self.boton_analizar.setGeometry(QRect(40, 210, 271, 26))
        self.boton_analizar.setStyleSheet(u"color: rgb(36, 31, 49);")
        self.layoutWidget = QWidget(self.widget_5)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(10, 90, 331, 29))
        self.horizontalLayout_6 = QHBoxLayout(self.layoutWidget)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(0, 0, 0, 0)
        self.label_3 = QLabel(self.layoutWidget)
        self.label_3.setObjectName(u"label_3")
        self.label_3.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_6.addWidget(self.label_3)

        self.spinBox = QSpinBox(self.layoutWidget)
        self.spinBox.setObjectName(u"spinBox")
        self.spinBox.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_6.addWidget(self.spinBox)

        self.layoutWidget1 = QWidget(self.widget_5)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(10, 170, 331, 29))
        self.horizontalLayout_7 = QHBoxLayout(self.layoutWidget1)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.label = QLabel(self.layoutWidget1)
        self.label.setObjectName(u"label")
        self.label.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_7.addWidget(self.label)

        self.spinBox_2 = QSpinBox(self.layoutWidget1)
        self.spinBox_2.setObjectName(u"spinBox_2")
        self.spinBox_2.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_7.addWidget(self.spinBox_2)

        self.layoutWidget2 = QWidget(self.widget_5)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(10, 50, 331, 29))
        self.horizontalLayout_8 = QHBoxLayout(self.layoutWidget2)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label_4 = QLabel(self.layoutWidget2)
        self.label_4.setObjectName(u"label_4")
        self.label_4.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_8.addWidget(self.label_4)

        self.spinBox_3 = QSpinBox(self.layoutWidget2)
        self.spinBox_3.setObjectName(u"spinBox_3")
        self.spinBox_3.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_8.addWidget(self.spinBox_3)

        self.layoutWidget3 = QWidget(self.widget_5)
        self.layoutWidget3.setObjectName(u"layoutWidget3")
        self.layoutWidget3.setGeometry(QRect(10, 130, 331, 29))
        self.horizontalLayout_9 = QHBoxLayout(self.layoutWidget3)
        self.horizontalLayout_9.setObjectName(u"horizontalLayout_9")
        self.horizontalLayout_9.setContentsMargins(0, 0, 0, 0)
        self.label_2 = QLabel(self.layoutWidget3)
        self.label_2.setObjectName(u"label_2")
        self.label_2.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_9.addWidget(self.label_2)

        self.spinBox_4 = QSpinBox(self.layoutWidget3)
        self.spinBox_4.setObjectName(u"spinBox_4")
        self.spinBox_4.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_9.addWidget(self.spinBox_4)

        #self.layoutWidget4.raise_()
        #self.layoutWidget4.raise_()
        #self.layoutWidget4.raise_()
        #self.layoutWidget4.raise_()
        self.boton_analizar.raise_()

        self.horizontalLayout.addWidget(self.widget_5)

        self.horizontalLayoutWidget_3 = QWidget(self.centralwidget)
        self.horizontalLayoutWidget_3.setObjectName(u"horizontalLayoutWidget_3")
        self.horizontalLayoutWidget_3.setGeometry(QRect(20, 290, 351, 81))
        self.horizontalLayout_3 = QHBoxLayout(self.horizontalLayoutWidget_3)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.widget_6 = QWidget(self.horizontalLayoutWidget_3)
        self.widget_6.setObjectName(u"widget_6")
        self.widget_6.setStyleSheet(u"QWidget#widget_6 {\n"
"\n"
"	background-color: rgb(192, 191, 188);\n"
"    border: 1px solid #696363;\n"
"}")
        self.horizontalLayout_5 = QHBoxLayout(self.widget_6)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.menu_troncal = QComboBox(self.widget_6)
        self.menu_troncal.setObjectName(u"menu_troncal")
        self.menu_troncal.setStyleSheet(u"color: rgb(36, 31, 49);")

        self.horizontalLayout_5.addWidget(self.menu_troncal)


        self.horizontalLayout_3.addWidget(self.widget_6)

        self.label_6 = QLabel(self.centralwidget)
        self.label_6.setObjectName(u"label_6")
        self.label_6.setGeometry(QRect(40, 280, 121, 21))
        self.label_6.setStyleSheet(u"color: rgb(36, 31, 49);")
        self.horizontalLayoutWidget_2 = QWidget(self.centralwidget)
        self.horizontalLayoutWidget_2.setObjectName(u"horizontalLayoutWidget_2")
        self.horizontalLayoutWidget_2.setGeometry(QRect(15, 390, 351, 421))
        self.horizontalLayout_2 = QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.widget_7 = QWidget(self.horizontalLayoutWidget_2)
        self.widget_7.setObjectName(u"widget_7")
        self.widget_7.setStyleSheet(u"QWidget#widget_7 {\n"
"    \n"
"	\n"
"	\n"
"	\n"
"	background-color: rgb(192, 191, 188);\n"
"    border: 1px solid #696363;\n"
"}")
        self.horizontalLayout_4 = QHBoxLayout(self.widget_7)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.label_5 = QLabel(self.widget_7)
        self.label_5.setObjectName(u"label_5")
        self.label_5.setStyleSheet(u"color: rgb(36, 31, 49);\n"
"background-color: rgb(222, 221, 218);\n"
"font: 500 13pt \"Ubuntu Sans\";")

        self.verticalLayout.addWidget(self.label_5)

        self.lista_problemas = QListWidget(self.widget_7)
        self.lista_problemas.setObjectName(u"lista_problemas")
        self.lista_problemas.setStyleSheet(u"background-color: rgb(222, 221, 218);\n"
"color: rgb(36, 31, 49);")

        self.verticalLayout.addWidget(self.lista_problemas)


        self.horizontalLayout_4.addLayout(self.verticalLayout)


        self.horizontalLayout_2.addWidget(self.widget_7)

        self.label_7 = QLabel(self.centralwidget)
        self.label_7.setObjectName(u"label_7")
        self.label_7.setGeometry(QRect(40, 380, 61, 21))
        self.label_7.setStyleSheet(u"color: rgb(36, 31, 49);")
        self.verticalLayoutWidget_4 = QWidget(self.centralwidget)
        self.verticalLayoutWidget_4.setObjectName(u"verticalLayoutWidget_4")
        self.verticalLayoutWidget_4.setGeometry(QRect(390, 670, 701, 151))
        self.verticalLayout_4 = QVBoxLayout(self.verticalLayoutWidget_4)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.verticalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.widget_4 = QWidget(self.verticalLayoutWidget_4)
        self.widget_4.setObjectName(u"widget_4")
        self.widget_4.setStyleSheet(u"QWidget#widget_4 {\n"
"\n"
"	background-color: rgb(192, 191, 188);\n"
"    border: 1px solid #696363;\n"
"}")
        self.tabla = QTableWidget(self.widget_4)
        if (self.tabla.columnCount() < 5):
            self.tabla.setColumnCount(5)
        if (self.tabla.rowCount() < 3):
            self.tabla.setRowCount(3)
        self.tabla.setObjectName(u"tabla")
        self.tabla.setGeometry(QRect(10, 10, 681, 131))
        self.tabla.setStyleSheet(u"background-color: rgb(222, 221, 218);\n"
"color: rgb(36, 31, 49);")
        self.tabla.setWordWrap(True)
        self.tabla.setCornerButtonEnabled(True)
        self.tabla.setRowCount(3)
        self.tabla.setColumnCount(5)

        self.verticalLayout_4.addWidget(self.widget_4)

        self.label_8 = QLabel(self.centralwidget)
        self.label_8.setObjectName(u"label_8")
        self.label_8.setGeometry(QRect(420, 660, 141, 21))
        self.label_8.setStyleSheet(u"color: rgb(36, 31, 49);")
        self.layoutWidget4 = QWidget(self.centralwidget)
        self.layoutWidget4.setObjectName(u"layoutWidget4")
        self.layoutWidget4.setGeometry(QRect(382, 20, 721, 631))
        self.layout_graficos = QVBoxLayout(self.layoutWidget4)
        self.layout_graficos.setSpacing(9)
        self.layout_graficos.setObjectName(u"layout_graficos")
        self.layout_graficos.setContentsMargins(0, 0, 0, 0)
        self.cont_lat = QWidget(self.layoutWidget4)
        self.cont_lat.setObjectName(u"cont_lat")
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.cont_lat.sizePolicy().hasHeightForWidth())
        self.cont_lat.setSizePolicy(sizePolicy)
        self.cont_lat.setStyleSheet(u"QWidget#cont_lat {\n"
"\n"
"	background-color: rgb(192, 191, 188);\n"
"    border: 1px solid #696363;\n"
"}")

        self.layout_graficos.addWidget(self.cont_lat)

        self.cont_perdida = QWidget(self.layoutWidget4)
        self.cont_perdida.setObjectName(u"cont_perdida")
        sizePolicy.setHeightForWidth(self.cont_perdida.sizePolicy().hasHeightForWidth())
        self.cont_perdida.setSizePolicy(sizePolicy)
        self.cont_perdida.setStyleSheet(u"QWidget#cont_perdida {\n"
"\n"
"	background-color: rgb(192, 191, 188);\n"
"    border: 1px solid #696363;\n"
"}")

        self.layout_graficos.addWidget(self.cont_perdida)

        self.cont_llamadas = QWidget(self.layoutWidget4)
        self.cont_llamadas.setObjectName(u"cont_llamadas")
        sizePolicy.setHeightForWidth(self.cont_llamadas.sizePolicy().hasHeightForWidth())
        self.cont_llamadas.setSizePolicy(sizePolicy)
        self.cont_llamadas.setStyleSheet(u"QWidget#cont_llamadas {\n"
"\n"
"	background-color: rgb(192, 191, 188);\n"
"    border: 1px solid #696363;\n"
"}")

        self.layout_graficos.addWidget(self.cont_llamadas)

        self.line = QFrame(self.centralwidget)
        self.line.setObjectName(u"line")
        self.line.setGeometry(QRect(-100, 830, 1261, 20))
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)
        self.line_2 = QFrame(self.centralwidget)
        self.line_2.setObjectName(u"line_2")
        self.line_2.setGeometry(QRect(-50, -10, 1261, 20))
        self.line_2.setFrameShape(QFrame.Shape.HLine)
        self.line_2.setFrameShadow(QFrame.Shadow.Sunken)
        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 1147, 23))
        self.menuarchivo = QMenu(self.menubar)
        self.menuarchivo.setObjectName(u"menuarchivo")
        self.menuAyuda = QMenu(self.menubar)
        self.menuAyuda.setObjectName(u"menuAyuda")
        MainWindow.setMenuBar(self.menubar)

        self.menubar.addAction(self.menuarchivo.menuAction())
        self.menubar.addAction(self.menuAyuda.menuAction())
        self.menuarchivo.addAction(self.actionAbrir_CSV)
        self.menuarchivo.addSeparator()
        self.menuarchivo.addAction(self.actionCerrar_2)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.actionAbrir_CSV.setText(QCoreApplication.translate("MainWindow", u"Abrir CSV...", None))
        self.actionCerrar.setText(QCoreApplication.translate("MainWindow", u"Cerrar", None))
        self.actionCerrar_2.setText(QCoreApplication.translate("MainWindow", u"Cerrar", None))
        self.boton_analizar.setText(QCoreApplication.translate("MainWindow", u"Analizar", None))
        self.label_3.setText(QCoreApplication.translate("MainWindow", u"Umbral jitter (ms)", None))
        self.label.setText(QCoreApplication.translate("MainWindow", u"Ventana prom. m\u00f3vil", None))
        self.label_4.setText(QCoreApplication.translate("MainWindow", u"Umbral latencia (ms)", None))
        self.label_2.setText(QCoreApplication.translate("MainWindow", u"Umbral p\u00e9rdida (%)", None))
        self.label_6.setText(QCoreApplication.translate("MainWindow", u"Troncal a graficar", None))
        self.label_5.setText(QCoreApplication.translate("MainWindow", u"Analisis de troncales", None))
        self.label_7.setText(QCoreApplication.translate("MainWindow", u"Informe", None))
        self.label_8.setText(QCoreApplication.translate("MainWindow", u"Resumen por troncal", None))
        self.menuarchivo.setTitle(QCoreApplication.translate("MainWindow", u"Archivo", None))
        self.menuAyuda.setTitle(QCoreApplication.translate("MainWindow", u"Ayuda", None))
    # retranslateUi

