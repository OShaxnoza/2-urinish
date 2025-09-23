from PyQt5.QtWidgets import QWidget, QApplication, QPushButton, QLabel, QLineEdit, QVBoxLayout, QMessageBox, \
    QRadioButton, QButtonGroup, QComboBox
import json

class RoyhatOyna(QWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.setWindowTitle("Ro'yxatdan o'tish")
        self.resize(600, 450)

        self.ism = QLabel("Ism:", parent=self)
        self.ism.move(20, 20)
        self.yoz1 = QLineEdit("",parent=self)
        self.yoz1.move(150, 20)
        self.yoz1.resize(200,25)

        self.sharf = QLabel("Sharf:", parent=self)
        self.sharf.move(20, 60)
        self.yoz2 = QLineEdit("", parent=self)
        self.yoz2.move(150, 60)
        self.yoz2.resize(200, 25)

        self.yosh = QLabel("Yosh:", parent=self)
        self.yosh.move(20, 100)
        self.yoz3 = QLineEdit("", parent=self)
        self.yoz3.move(150, 100)
        self.yoz3.resize(200, 25)

        self.jins = QLabel("Jins:", parent=self)
        self.jins.move(20, 140)

        self.erkak = QRadioButton("Erkak", parent=self)
        self.erkak.move(150, 140)

        self.ayol = QRadioButton("Ayol", parent=self)
        self.ayol.move(220, 140)

        self.jinss = QButtonGroup(self)
        self.jinss.addButton(self.erkak)
        self.jinss.addButton(self.ayol)


        self.manzil = QLabel("Manzil:", parent=self)
        self.manzil.move(20, 180)
        self.yoz4 = QLineEdit("",parent=self)
        self.yoz4.move(150, 180)
        self.yoz4.resize(200, 25)


        self.tel = QLabel("Telefon raqami:", parent=self)
        self.tel.move(20, 220)
        self.yoz5 = QLineEdit("", parent=self)
        self.yoz5.move(150, 220)
        self.yoz5.resize(200, 25)

        self.fakultet = QLabel("Fakulteti:", parent=self)
        self.fakultet.move(20, 260)
        self.yoz6 = QLineEdit("", parent=self)
        self.yoz6.move(150, 260)
        self.yoz6.resize(200, 25)


        self.kurs = QLabel("Kurs:", parent=self)
        self.kurs.move(20, 300)
        self.combo = QComboBox()
        self.combo.addItems(["1","2","3","4"])
        self.combo.move(150, 300)
        self.yoz7.resize(200, 25)



def yangi_royhat():
    royhat_oyna = RoyhatOyna()
    royhat_oyna.show()
    yangi_royhat.royhat_oyna = royhat_oyna




app=QApplication([])
oyna=QWidget()
oyna.setWindowTitle("Login")
oyna.resize(500,390)

vbox = QVBoxLayout()

ism = QLabel("Username:",parent=oyna)

yozing = QLineEdit("",parent=oyna)
yozing.setPlaceholderText("Enter username ")

parol = QLabel("Password: ",parent=oyna)

yozing2 = QLineEdit("",parent=oyna)

bos = QPushButton(text = "Sign in",parent=oyna)

bos2 = QPushButton(text = "Ro'yhatdan o'tish", parent=oyna)


vbox.addWidget(ism)
vbox.addWidget(yozing)
vbox.addWidget(parol)
vbox.addWidget(yozing2)
vbox.addWidget(bos)
vbox.addWidget(bos2)


def tekshirish():
    username = yozing.text().strip()
    password = yozing2.text().strip()
    try:
        with open("username", "r") as f:
            data = json.load(f)
    except:
        QMessageBox.critical(oyna,"Xato","username fayili topilmadi")


    for user in data:
        if user.get("username") == username and user.get("password") == password:
            QMessageBox.information(oyna, "Xabar", "Login muvaffaqiyatli!")
            return

    QMessageBox.critical(oyna, "Xatolik", "Username yoki Password noto'g'ri! ")


bos.clicked.connect(tekshirish)
bos2.clicked.connect(yangi_royhat)
oyna.setLayout(vbox)
oyna.show()
app.exec_()






































































