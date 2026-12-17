class MyClass:
    __privateVar=27
    def __privMeth(self):
        print("I am in the class MyClass")
    def hello(self):
        print("Private variable value:",MyClass.__privateVar)
foo=MyClass()
foo.hello()
foo.__privMeth