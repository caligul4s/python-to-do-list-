from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt

class EstadisticasWindow(QWidget):
    def __init__(self, tareas):
        super().__init__()
        self.setWindowTitle("📊 Estadísticas de Productividad")
        self.setGeometry(1000, 400, 400, 300)

        layout = QVBoxLayout()
        layout.setSpacing(15)

        total = len(tareas)
        completadas = sum(1 for t in tareas if t["completada"])
        pendientes = total - completadas

        alta = sum(1 for t in tareas if t.get("prioridad") == "Alta")
        media = sum(1 for t in tareas if t.get("prioridad") == "Media")
        baja = sum(1 for t in tareas if t.get("prioridad") == "Baja")

        def etiqueta(texto):
            label = QLabel(texto)
            label.setFont(QFont("Segoe UI", 12))
            label.setAlignment(Qt.AlignLeft)
            return label

        layout.addWidget(etiqueta(f"📌 Total de tareas: {total}"))
        layout.addWidget(etiqueta(f"✅ Completadas: {completadas}"))
        layout.addWidget(etiqueta(f"🕓 Pendientes: {pendientes}"))
        layout.addWidget(etiqueta(f"🔴 Alta prioridad: {alta}"))
        layout.addWidget(etiqueta(f"🟡 Media prioridad: {media}"))
        layout.addWidget(etiqueta(f"🟢 Baja prioridad: {baja}"))

        self.setLayout(layout)
