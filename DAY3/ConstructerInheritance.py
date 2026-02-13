class Parent:
    def __init__(self):
        print("Parent Constructor")
        
class Child(Parent):
    def __init__(self):
        print("Child Constructor")
    pass

obj=Child()  #default constructor- a constructor that is automatically created when we create a class