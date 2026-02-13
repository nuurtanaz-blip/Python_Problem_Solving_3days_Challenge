#Private,Public,Proctected
#Python do not have these keywords

class Atria:
    def _inint_(self):
        self.name="Ayesha" #public variable
        self.__age=20  #private variable
        self.gender="Male" #proctected variable
        
# MAIN
a=Atria()
print(a.name)
print(a.__age)