from PySide6.QtWidgets import QWidget, QApplication, QVBoxLayout, QTextEdit, QPushButton


class NotesApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestor de notas")

        layout = QVBoxLayout()

        self.text = QTextEdit()

        save_btn = QPushButton("Guardar nota")
        save_btn.clicked.connect(self.save_note)

        layout.addWidget(self.text)
        layout.addWidget(save_btn)

        self.setLayout(layout)

    def save_note(self):

        content = self.text.toPlainText()

        with open("note.txt", "w") as f:
            f.write(content)


if __name__ == "__main__":
    app = QApplication()
    notas = NotesApp()
    notas.show()
    app.exec()