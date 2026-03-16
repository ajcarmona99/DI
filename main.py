from PySide6.QtWidgets import QApplication
from app.task import TaskApp
from app.notes import NotesApp

app = QApplication()

tasks = TaskApp()
tasks.show()

notes = NotesApp()
notes.show()

app.exec()