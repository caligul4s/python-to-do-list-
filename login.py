from PyQt5.QtWidgets import (
    QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel, QMessageBox, QComboBox
)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPalette, QColor

class LoginScreen(QWidget):
    def __init__(self, stacked_widget):
        super().__init__()
        self.stacked_widget = stacked_widget

        self.setAutoFillBackground(True)
        palette = QPalette()
        palette.setColor(QPalette.Window, QColor(30, 30, 30))  # fondo principal
        palette.setColor(QPalette.WindowText, Qt.white)
        self.setPalette(palette)

        self.setStyleSheet("""
            QLineEdit {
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
            QLabel {
                color: #f0f0f0;
            }
        """)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setAlignment(Qt.AlignCenter)

        self.titulo = QLabel("🔐 Bienvenido")
        self.titulo.setFont(QFont("Segoe UI", 18, QFont.Bold))
        self.titulo.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.titulo)

        self.usuario = QLineEdit()
        self.usuario.setPlaceholderText("Usuario")
        layout.addWidget(self.usuario)

        self.contrasena = QLineEdit()
        self.contrasena.setPlaceholderText("Contraseña")
        self.contrasena.setEchoMode(QLineEdit.Password)
        layout.addWidget(self.contrasena)

        self.boton_login = QPushButton("Iniciar sesión")
        self.boton_login.clicked.connect(self.verificar_login)
        layout.addWidget(self.boton_login)


        self.setLayout(layout)

    def verificar_login(self):
        user = self.usuario.text().strip()
        password = self.contrasena.text().strip()

        if not user or not password:
            QMessageBox.warning(self, "Campos vacíos", "Por favor, completa ambos campos.")
            return

        if user == "admin" and password == "duvan":
            self.stacked_widget.setCurrentIndex(1)
        else:
            QMessageBox.critical(self, "Acceso denegado", "Usuario o contraseña incorrectos.")
