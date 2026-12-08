#Proyecto de gestion de horarios de carrera
# Proyecto de gestión de horarios de carrera
import os
os.environ["QT_QPA_PLATFORMTHEME"] = "generic"

import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QStackedWidget, QWidget, QVBoxLayout,
    QLabel, QComboBox, QPushButton, QTableWidget, QTableWidgetItem,
    QListWidget, QListWidgetItem, QMessageBox,QHeaderView, QAbstractItemView, QInputDialog,
)
from PySide6.QtGui import QColor
from PySide6.QtCore import Qt
from Logica import CATALOGO, detectar_choques, acomodar_estudio

CARRERAS = ["Ingeniería en Producción", "Ingeniería en Computación",
            "Administración de Empresas"]
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
HORA_INICIO, HORA_FIN = 7, 23
COLORES = ["#8ecae6", "#ffb703", "#b7e4c7", "#f4a6c0", "#cdb4db", "#ffd6a5"]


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


class PantallaCursos(QWidget):
    def __init__(self, al_generar):
        super().__init__()
        self.al_generar = al_generar
        self.cursos = []
        layout = QVBoxLayout(self)
        self.titulo = QLabel()
        self.lista = QListWidget()
        boton = QPushButton("Generar horario")
        boton.clicked.connect(self.generar)
        layout.addWidget(self.titulo)
        layout.addWidget(self.lista)
        layout.addWidget(boton)

    def cargar(self, carrera):
        self.titulo.setText(f"Marca los cursos que llevas ({carrera})")
        self.cursos = CATALOGO[carrera]
        self.lista.clear()
        for curso in self.cursos:
            item = QListWidgetItem(f'{curso["nombre"]}  ({curso["creditos"]} créditos)')
            item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            item.setCheckState(Qt.CheckState.Unchecked)
            self.lista.addItem(item)

    def generar(self):
        elegidos = [c for i, c in enumerate(self.cursos)
                    if self.lista.item(i).checkState() == Qt.CheckState.Checked]
        if not elegidos:
            QMessageBox.warning(self, "Aviso", "Marca al menos un curso.")
            return
        choques = detectar_choques(elegidos)
        if choques:
            texto = "\n".join(f"{a} choca con {b}" for a, b in choques)
            QMessageBox.warning(self, "Choque de horarios", texto)
            return
        self.al_generar(elegidos)


class PantallaHorario(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        horas = [f"{h}:00" for h in range(HORA_INICIO, HORA_FIN)]
        self.tabla = QTableWidget(len(horas), len(DIAS))
        self.tabla.setHorizontalHeaderLabels(DIAS)
        self.tabla.setVerticalHeaderLabels(horas)
        self.tabla.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.verticalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.tabla.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tabla.setWordWrap(True)
        layout.addWidget(self.tabla)

    def poner(self, dia, hora, texto, color):
        item = QTableWidgetItem(texto)
        item.setBackground(QColor(color))
        item.setForeground(QColor("black"))
        self.tabla.setItem(hora - HORA_INICIO, dia, item)

    def dibujar(self, cursos):
        self.tabla.clearContents()
        color_de = {c["nombre"]: COLORES[i % len(COLORES)]
                    for i, c in enumerate(cursos)}
        for c in cursos:
            for dia, ini, fin in c["sesiones"]:
                for h in range(ini, fin):
                    self.poner(dia, h, c["nombre"], color_de[c["nombre"]])

        # range(len(DIAS)) para que también use el domingo
        bloques, sin_lugar = acomodar_estudio(
            cursos, HORA_INICIO, HORA_FIN, range(len(DIAS)))
        for nombre, dia, hora in bloques:
            self.poner(dia, hora, f"Estudio: {nombre}", color_de[nombre])

        if sin_lugar:
            texto = "\n".join(f"{n}: faltan {h} h" for n, h in sin_lugar.items())
            QMessageBox.information(self, "No cupieron todas las horas", texto)


class Ventana(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de horarios TEC Limón")
        self.pantallas = QStackedWidget()
        self.setCentralWidget(self.pantallas)

        self.p_carrera = PantallaCarrera(self.elegir_carrera)
        self.p_cursos = PantallaCursos(self.mostrar_horario)
        self.p_horario = PantallaHorario()
        for p in (self.p_carrera, self.p_cursos, self.p_horario):
            self.pantallas.addWidget(p)

    def elegir_carrera(self, carrera):
        self.carrera = carrera
        self.p_cursos.cargar(carrera)
        self.pantallas.setCurrentIndex(1)

    def mostrar_horario(self, cursos):
        self.p_horario.dibujar(cursos)
        self.pantallas.setCurrentIndex(2)


# Esto va SIEMPRE al final del archivo
app = QApplication(sys.argv)
ventana = Ventana()
ventana.resize(1000, 700)
ventana.show()
sys.exit(app.exec())


















































                                                                                                                                                                                                                             