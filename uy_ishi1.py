import json
from PyQt5.QtWidgets import QWidget, QApplication, QPushButton, QLabel, QLineEdit, QVBoxLayout, QMessageBox, QFormLayout
from docx import Document

class Resume(QWidget):
    def __init__(self, *args ,**kwargs):
        super().__init__(*args,**kwargs)

        self.setWindowTitle("Resume Form")
        self.resize(400,300)

        form_layout = QFormLayout()

        self.namee = QLineEdit(self)
        self.surnamee = QLineEdit(self)
        self.agee = QLineEdit(self)
        self.phonee = QLineEdit(self)
        self.emaill = QLineEdit(self)
        self.educationn = QLineEdit(self)
        self.experiencee = QLineEdit(self)

        form_layout.addRow("Name",self.namee)
        form_layout.addRow("Surname",self.surnamee)
        form_layout.addRow("Age",self.agee)
        form_layout.addRow("Phone",self.phonee)
        form_layout.addRow("Email",self.emaill)
        form_layout.addRow("Education",self.educationn)
        form_layout.addRow("Experience",self.experiencee)


        self.save_btn = QPushButton("Save", self)
        self.save_btn.clicked.connect(self.save_data)

        self.export_btn = QPushButton("Export Word",self)
        self.export_btn.clicked.connect(self.export_word)



        vbox = QVBoxLayout()
        vbox.addLayout(form_layout)
        vbox.addWidget(self.save_btn)
        vbox.addWidget(self.export_btn)

        self.setLayout(vbox)

    def get_data(self):
        return {
            "name": self.namee.text(),
            "surname": self.surnamee.text(),
            "age": self.agee.text(),
            "phone": self.phonee.text(),
            "email": self.emaill.text(),
            "education": self.educationn.text(),
            "experience": self.experiencee.text()
        }

    def save_data(self):
        data =self.get_data()

        try:
            with open("resume","r") as f:
                resumes = json.load(f)
        except:
            resumes = []

        resumes.append(data)

        with open("resume", "w") as f:
            json.dump(resumes,f,indent=4)

        QMessageBox.information(self, "Muvaffaqiyatli","Ma'lumot Json fayilga saqlandi!")

    def export_word(self):
        data = self.get_data()
        doc = Document()

        doc.add_heading("Resume",level=1)
        for key,value in data.items():
            doc.add_paragraph(f"{key.capitalize()}: {value}")

        doc.save("resume.docx")
        QMessageBox.information(self,"Muvaffaqiyatli","Ma'lumotlar Word faylga eksport qilindi!")



class YangiParol(QWidget):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, *kwargs)

        self.vbox = QVBoxLayout()

        self.setWindowTitle("Register")
        self.resize(400, 250)

        self.username = QLineEdit(self)
        self.username.setPlaceholderText("New Login")

        self.password= QLineEdit(self)
        self.password.setPlaceholderText("New Password")

        self.op = QPushButton("Register",self)
        self.op.clicked.connect(self.register_user)

        self.vbox.addWidget(QLabel("Register",self))
        self.vbox.addWidget(self.username)
        self.vbox.addWidget(self.password)
        self.vbox.addWidget(self.op)

        self.setLayout(self.vbox)

    def register_user(self):
        username = self.username.text().strip()
        password = self.password.text().strip()

        try:
            with open("username", "r") as f:
                data = json.load(f)
        except:
            data = []

        for user in data:
            if user["username"] == username:
                QMessageBox.critical(self, "Xatolik", "Bunday lo'gin mavjud!")
                return

        data.append({"username": username, "password": password})

        with open("username", "w") as f:
            json.dump(data, f)

        QMessageBox.information(self, "Muvaffaqiyatli", "Ro'yhatdan o'ttingiz!")
        self.close()


class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login")
        self.resize(400, 250)

        self.vbox = QVBoxLayout()

        self.nom = QLabel("Login", self)

        self.yozing = QLineEdit("", self)
        self.yozing.setPlaceholderText("Enter username")

        self.yozing2 = QLineEdit("", self)
        self.yozing2.setPlaceholderText("Enter password")


        self.bos1 = QPushButton("Sign in", self)
        self.bos1.clicked.connect(self.check_login)

        self.bos2 = QPushButton("Register", self)
        self.bos2.clicked.connect(self.open_register)

        self.vbox.addWidget(self.nom)
        self.vbox.addWidget(self.yozing)
        self.vbox.addWidget(self.yozing2)
        self.vbox.addWidget(self.bos1)
        self.vbox.addWidget(self.bos2)

        self.setLayout(self.vbox)

    def check_login(self):
        username = self.yozing.text().strip()
        password = self.yozing2.text().strip()
        try:
            with open("username", "r") as f:
                data = json.load(f)
        except:
            QMessageBox.critical(self, "Xato", "username fayili topilmadi")
            return


        for user in data:
            if user.get("username") == username and user.get("password") == password:
                QMessageBox.information(self, "Xabar", "Login muvaffaqiyatli!")
                self.reg_window = Resume()
                self.reg_window.show()
                return

        QMessageBox.critical(self, "Xatolik", "Username yoki Login noto'g'ri!")

    def open_register(self):
        self.reg_window = YangiParol()
        self.reg_window.show()


app = QApplication([])
oyna = LoginWindow()
oyna.show()
app.exec_()




































