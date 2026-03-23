from PyQt5.QtWidgets import QApplication,QMainWindow,QPushButton,QLabel
import sys

class Mywindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(200,200,300,300)
        self.setWindowTitle("My Window")
        self.initUI()


    def initUI(self):
        self.lable=QLabel(self)
        self.lable.setText("0")
        self.lable.move(50,50) 

        self.b1=QPushButton(self)
        self.b1.setText("6") 
        self.b1.clicked.connect(self.clicked)

        


    def clicked(self):
        self.lable.setText("6")  

    def update(self):
        self.lable.adjustSize()    

app=QApplication(sys.argv)
win=Mywindow()
win.show()
sys.exit(app.exec_())

Mywindow()