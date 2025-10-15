import sys
import json
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QHBoxLayout,
    QLineEdit, QPushButton, QListWidget, QListWidgetItem,
    QMessageBox, QLabel, QDateEdit, QStackedWidget, QComboBox
)
from PyQt5.QtCore import Qt, QDate
from PyQt5.QtGui import QFont
from login import LoginScreen
from estadisticas import EstadisticasWindow

class TodoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mi Lista de tareitas!")
        self.setGeometry(900, 300, 1200, 1200)

        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e1e;
                color: #f0f0f0;
                font-family: 'Segoe UI';
                font-size: 14px;
            }
            QLineEdit, QDateEdit {
                background-color: #2e2e2e;
                border: 1px solid #555;
                border-radius: 5px;
                padding: 8px;
                color: #f0f0f0;
            }
            QPushButton {
                background-color: #5c6bc0;
                color: white;
                border-radius: 5px;
                padding: 10px;
            }
            QPushButton:hover {
                background-color: #7986cb;
            }
            QListWidget {
                background-color: #2e2e2e;
                border: 1px solid #555;
                border-radius: 5px;
                padding: 5px;
                color: #f0f0f0;
            }
            QLabel {
                color: #f0f0f0;
            }
        """)

        self.layout = QVBoxLayout()
        self.layout.setSpacing(20)
        self.layout.setContentsMargins(40, 40, 40, 40)

        self.titulo = QLabel("Mi Lista de tareitas!")
        self.titulo.setFont(QFont("Segoe UI", 18, QFont.Bold))
        self.titulo.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.titulo)

        self.entrada = QLineEdit()
        self.entrada.setPlaceholderText("Escribe una nueva tarea...")
        self.layout.addWidget(self.entrada)

        self.layout.addWidget(QLabel("Fecha límite:"))
        self.fecha_limite = QDateEdit()
        self.fecha_limite.setCalendarPopup(True)
        self.fecha_limite.setDate(QDate.currentDate())
        self.layout.addWidget(self.fecha_limite)

        self.layout.addWidget(QLabel("Prioridad:"))
        self.prioridad = QComboBox()
        self.prioridad.addItems(["Baja", "Media", "Alta"])
        self.layout.addWidget(self.prioridad)

        self.lista = QListWidget()
        self.layout.addWidget(self.lista)

        self.buscador = QLineEdit()
        self.buscador.setPlaceholderText("Buscar tarea...")
        self.buscador.textChanged.connect(self.buscar_tarea)
        self.layout.addWidget(self.buscador)

        botones = QHBoxLayout()
        self.boton_eliminar = QPushButton("Eliminar seleccionada")
        self.boton_eliminar.clicked.connect(self.eliminar_tarea)
        botones.addWidget(self.boton_eliminar)

        self.boton_guardar = QPushButton("Guardar")
        self.boton_guardar.clicked.connect(self.guardar_tareas)
        botones.addWidget(self.boton_guardar)

        self.boton_cargar = QPushButton("Cargar")
        self.boton_cargar.clicked.connect(self.cargar_tareas)
        botones.addWidget(self.boton_cargar)

        self.boton_estadisticas = QPushButton("📊 Ver Estadísticas")
        self.boton_estadisticas.clicked.connect(self.mostrar_estadisticas)
        botones.addWidget(self.boton_estadisticas)

        self.layout.addLayout(botones)

        self.boton_agregar = QPushButton("Agregar tarea")
        self.boton_agregar.clicked.connect(self.agregar_tarea)
        self.layout.addWidget(self.boton_agregar)

        self.setLayout(self.layout)

    def mostrar_estadisticas(self):
        tareas = []
        for i in range(self.lista.count()):
            item = self.lista.item(i)
            texto_completo = item.text()
            texto = texto_completo.split(" (Fecha:")[0]
            prioridad = texto_completo.split("Prioridad: ")[1].replace("]", "") if "Prioridad:" in texto_completo else "Media"
            tareas.append({
                "texto": texto,
                "prioridad": prioridad,
                "completada": item.checkState() == Qt.Checked
            })
        self.ventana_estadisticas = EstadisticasWindow(tareas)
        self.ventana_estadisticas.show()

    def agregar_tarea(self):
        texto = self.entrada.text()
        fecha = self.fecha_limite.date().toString("dd/MM/yyyy")
        prioridad = self.prioridad.currentText()
        if texto:
            item = QListWidgetItem(f"{texto} (Fecha: {fecha}) [Prioridad: {prioridad}]")
            item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
            item.setCheckState(Qt.Unchecked)
            self.lista.addItem(item)
            self.entrada.clear()
        else:
            QMessageBox.warning(self, "Advertencia", "Escribe una tarea primero")

    def eliminar_tarea(self):
        seleccion = self.lista.currentRow()
        if seleccion >= 0:
            self.lista.takeItem(seleccion)
        else:
            QMessageBox.warning(self, "Advertencia", "Selecciona una tarea para eliminar")

    def guardar_tareas(self):
        tareas = []
        for i in range(self.lista.count()):
            item = self.lista.item(i)
            tareas.append({
                "texto": item.text(),
                "completada": item.checkState() == Qt.Checked
            })
        with open("tareas.json", "w", encoding="utf-8") as f:
            json.dump(tareas, f, indent=4)
        QMessageBox.information(self, "Guardado", "Tareas guardadas correctamente")

    def cargar_tareas(self):
        try:
            with open("tareas.json", "r", encoding="utf-8") as f:
                tareas = json.load(f)
            self.lista.clear()
            for tarea in tareas:
                item = QListWidgetItem(tarea["texto"])
                item.setFlags(item.flags() | Qt.ItemIsUserCheckable)
                item.setCheckState(Qt.Checked if tarea["completada"] else Qt.Unchecked)
                self.lista.addItem(item)
        except FileNotFoundError:
            QMessageBox.warning(self, "Error", "No se encontró el archivo de tareas")

    def buscar_tarea(self, texto):
        for i in range(self.lista.count()):
            item = self.lista.item(i)
            item.setHidden(texto.lower() not in item.text().lower())

if __name__ == "__main__":
    app = QApplication(sys.argv)

    app.setStyleSheet("""
        QWidget {
            background-color: #1e1e1e;
        }
    """)

    stacked_widget = QStackedWidget()
    stacked_widget.setStyleSheet("background-color: #1e1e1e;")

    login = LoginScreen(stacked_widget)
    todo = TodoApp()

    stacked_widget.addWidget(login)
    stacked_widget.addWidget(todo)

    stacked_widget.setFixedSize(1200, 800)
    stacked_widget.show()
    sys.exit(app.exec_())
