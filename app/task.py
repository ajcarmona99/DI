import json

from PySide6.QtWidgets import QWidget, QApplication, QVBoxLayout, QLineEdit, QListWidget, QPushButton


class TaskApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Gestor de tareas")

        layout = QVBoxLayout()
        self.input = QLineEdit()
        self.input.setPlaceholderText("Nueva tarea")

        self.list = QListWidget()

        add_btn = QPushButton("Añadir tarea")
        add_btn.clicked.connect(self.add_task)
        save_btn = QPushButton("Guardar")
        save_btn.clicked.connect(self.save_tasks)

        layout.addWidget(self.input)
        layout.addWidget(self.list)
        layout.addWidget(add_btn)
        layout.addWidget(save_btn)

        self.setLayout(layout)

    def add_task(self):

        task = self.input.text()
        if task:
            self.list.addItem(task)
            self.input.clear()

    def save_tasks(self):
        tasks = [self.list.item(i).text() for i in range(self.list.count())]
        with open("task.json", "w") as f:
            json.dump(tasks, f)


