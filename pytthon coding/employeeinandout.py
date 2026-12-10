class Employee:
    def __init__(self):
        print("Employee created")
    def __del__(self):
        print("Employee deleted")
def Create_obj():
    print("Making object...")
    obj=Employee()
    print("Destroying object...")
    return obj



print("Calling Create_obj() function...")
obj=Create_obj()
print("Program end...")