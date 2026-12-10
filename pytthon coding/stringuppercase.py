class IOString():
    def __init__(self):
        self.qwerty=""
    def getString(self):
        self.qwerty=input("Enter String :")
    def printString(self):
        print("Result is:",self.qwerty.upper())
qwerty=IOString()
qwerty.getString()
qwerty.printString()