from PyQt5.QtWidgets import QWidget, QApplication, QPushButton, QLabel, QLineEdit, QVBoxLayout, QMessageBox, \
    QRadioButton, QButtonGroup, QComboBox

app = QApplication([])
oyna = QWidget()
oyna.setWindowTitle("")
oyna.resize(500,390)

vbox = QVBoxLayout()

user = QLabel("Username: ",parent=oyna)

yozing = QLineEdit("",parent=oyna)
yozing.setPlaceholderText("Enter username")

pasword = QLabel("Password: ",parent=oyna)
