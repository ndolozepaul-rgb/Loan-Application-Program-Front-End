from PyQt6.QtWidgets import QWidget,QApplication,QLabel,QMainWindow,QLineEdit,QPushButton,QComboBox,QCheckBox,QVBoxLayout
from PyQt6.QtCore import Qt
import sys

class Person:
    def __init__(self):
        self.__userTitle = None
        self.__userFirstName = None
        self.__userMiddleName = None
        self.__userLastName = None
        self.__birthDate = None
        self.__birthMonth = None
        self.__birthYeah = None
        self.__userGender = None
    def __setUserFullName(self):
        if self.__userMiddleName == None:
            return self.__userTitle+" "+self.__userFirstName+" "+self.__userLastName
        else:
            return self.__userTitle+" "+self.__userFirstName+" "+self.__userMiddleName+" "+self.__userLastName

    def __setDateOfBirth(self):
        return self.__birthDate+"/"+self.__birthMonth+"/"+self.__birthYeah
    
    def displayUserInfomation(self):
        full_name = self.__setUserFullName()
        date_of_birth = self.__setDateOfBirth()

        print(f"{full_name} \n {date_of_birth} \n {self.__userGender}")

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("School Application")

        self._label_one = QLabel("University Application")
        self.__font = self._label_one.font()
        self.__font.setPointSize(14)
        self._label_one.setFont(self.__font)
        

        self._title_combo = QComboBox()
        self._title_combo.addItems(["Mr","Mrs","Ms","Prof","Dr","Adv"])
        self._title_combo.currentTextChanged.connect(self.__setUserTitle)

        self._entry_one = QLineEdit()
        self._entry_one.setPlaceholderText("First Name")
        self._entry_one.textChanged(self.__setFirstName)

        self._entry_two = QLineEdit()
        self._entry_two.setPlaceholderText("Middle Name")
        self._entry_two.textChanged.connect(self.__setUserMiddleName)

        self._entry_three = QLineEdit()
        self._entry_three.setPlaceholderText("Last Name")
        self._entry_three.textChanged.connect(self.__setUserLastName)
        
        # User data of birth
        self._date = QComboBox()
        self._date.setPlaceholderText("Date")
        self._date.addItems(["1","2","3","4","5","6","7","8","9","10","11","12","13","14","15","16","17","18","19","20","21","22","23","24","25","26","27","28","29","30","31"])
        self._date.currentTextChanged.connect(self.__setBirthDate)
        
        self._month = QComboBox()
        self._month.setPlaceholderText("Month")
        self._month.addItems(["Janaury","February","March","April","May","June","July","August","September","October","November","December"])
        self._month.currentTextChanged.connect(self.__setBirthMonth)
        ["1940","1941","1942","1943","1944","1945","1946","1947","1948","1949","1950","1951","1952","1953","1954","1955","1956","1957","1958","1959","1960","1961","1962","1963","1964","1965","1966","1967","1968","1969","1970","1971","1972","1973","1974","1975","1976","1977","1978","1979","1980","1981","1982","1983","1984","1985","1986","1987","1988","1989","1990","1991","1992","1993","1994","1995","1996","1997","1998","1999","2000","2001","2002","2003","2004","2005","2006","2007","2008","2009","2010","2011","2012","2013","2014","2015","2016","2017","2018","2019","2020","2021","2022","2023","2024","2025","2026"]
        self._year = QComboBox()
        self._month.setPlaceholderText("Year")
        self._month.addItems()
        self._month.currentTextChanged.connect(self.__setBirthYear)

        # User Gender
        self._gender = QComboBox()
        self._gender.setPlaceholderText("Gender Identified with")
        self._gender.currentTextChanged(self.__setUserGender)

        self._checkBox = QCheckBox("Social Security Beneficiary")
        self._checkBox.setCheckState(Qt.CheckState.Checked)
        self._checkBox.checkStateChanged.connect(self.__addToBeneficiaryList)
        # Button sumbits documents

        self._button = QPushButton("Submit")
        self._button.setFixedHeight(3)
        self._button.setFixedWidth(5)
        self._button.setStyleSheet("""QPushButton {background-color: orange; color: white} QPushButton:pressed {background-color: orange color: white}""")
        self._button.clicked.connect(self.submitDocuments)

        self._layout = QVBoxLayout()
        self._layout.addWidget(self._title_combo)
        self._layout.addWidget(self._entry_one)
        self._layout.addWidget(self._entry_two)
        self._layout.addWidget(self._entry_three)
        self._layout.addWidget(self._date)
        self._layout.addWidget(self._month)
        self._layout.addWidget(self._year)
        self._layout.addWidget(self._gender)
        self._layout.addWidget(self._checkBox)

        self._central = QWidget()
        self._central.setLayout(self._layout)

        self.setCentralWidget(self._central)

        self.__isBeneficiary = False

    def __setUserTitle(self,s):
        user = Person()

        user.__userTitle = s

    def __setFirstName(self,a):
        userA = Person()

        userA.__userFirstName = a

    def __setUserMiddleName(self,b):
        userB = Person()

        userB.__userMiddleName = b

    def __setUserLastName(self,c):
        userC = Person()

        userC.__userLastName = c

    def __setBirthDate(self,d):
        userD = Person()

        userD.__birthDate = d

    def __setBirthMonth(self,f):
        userF = Person()

        userF.__birthMonth = f

    def __setBirthYear(self,e):
        userE = Person()

        userE.__birthYeah = e

    def __setUserGender(self,g):
        userG = Person()

        userG.__userGender = g

    def __addToBeneficiaryList(self,h):
        self.__isBeneficiary = True

    def submitDocuments(self):
        print("Loading..... \n Please Wait!")

        user = Person()
        user.displayUserInfomation()

def main():
    app = QApplication(sys.argv)

    mainWindow = Window()
    mainWindow.show()

    app.exec()

if __name__ == "__main__":
    main()