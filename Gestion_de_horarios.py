#Proyecto de gestion de horarios de carrera

import os
os.environ["QT_QPA_PLATFORMTHEME"] = "generic"



import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QStackedWidget, QWidget, QVBoxLayout,
    QLabel, QComboBox, QPushButton, QTableWidget, QTableWidgetItem,
)

CARRERAS = ["Ingeniería en Producción", "Ingeniería en Computación",
            "Administración de Empresas"]
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado"]
HORA_INICIO, HORA_FIN = 7, 21


class PantallaCarrera(QWidget):
    def __init__(self, al_continuar):
        super().__init__()
        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("¿A qué carrera perteneces?"))
        self.combo = QComboBox()
        self.combo.addItems(CARRERAS)
        layout.addWidget(self.combo)
        boton = QPushButton("Continuar")
        boton.clicked.connect(lambda: al_continuar(self.combo.currentText()))
        layout.addWidget(boton)


class PantallaHorario(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        horas = [f"{h}:00" for h in range(HORA_INICIO, HORA_FIN)]
        self.tabla = QTableWidget(len(horas), len(DIAS))
        self.tabla.setHorizontalHeaderLabels(DIAS)
        self.tabla.setVerticalHeaderLabels(horas)
        layout.addWidget(self.tabla)

    def poner_bloque(self, dia, inicio, fin, texto):
        for h in range(inicio, fin):
            self.tabla.setItem(h - HORA_INICIO, dia, QTableWidgetItem(texto))


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de horarios TEC Limón")
        self.pantallas = QStackedWidget()
        self.setCentralWidget(self.pantallas)

        self.p_carrera = PantallaCarrera(self.elegir_carrera)
        self.p_horario = PantallaHorario()
        self.pantallas.addWidget(self.p_carrera)   # índice 0
        self.pantallas.addWidget(self.p_horario)   # índice 1

    def elegir_carrera(self, carrera):
        self.carrera = carrera
        self.p_horario.poner_bloque(0, 7, 9, "Cálculo")  # prueba
        self.pantallas.setCurrentIndex(1)


app = QApplication(sys.argv)
ventana = Ventana()
ventana.resize(900, 600)
ventana.show()
sys.exit(app.exec())                                                                                                                                                                                                                                    