from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (QApplication, QWidget, 
                             QPushButton, QLabel, QVBoxLayout)
from instr import *
from second_screen import *
class mainwin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.initUI()
        self.connects()

        self.show()

    def set_appear(self):
        self.setWindowTitle(txt_title)
        self.resize(win_width, win_height)
        self.move(win_x, win_y)
    def initUI(self):
        self.btn_next = QPushButton(txt_next)
        self.hello_text = QLabel(txt_hello)
        self.instrcution = QLabel(txt_instruction)

        self.layout_line = QVBoxLayout()
        self.layout_line.addWidget(self.hello_text, alignment=Qt.AlignCenter)
        self.layout_line.addWidget(self.instrcution, alignment=Qt.AlignCenter)
        self.layout_line.addWidget(self.btn_next, alignment=Qt.AlignCenter)
        self.setLayout(self.layout_line)

    def connects(self):
        self.btn_next.clicked.connect(self.nextWindow)
    def nextWindow(self):
        self.testWindow = TestWin()
        self.hide()



app = QApplication([])
window = mainwin()
app.exec_()