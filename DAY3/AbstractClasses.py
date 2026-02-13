from abc import ABC

class Vechile(ABC):
    @abstractmethod
    def start(self):
        pass
class Car(Vechile):
    def start(self):
        print("vechile is car000")
        
c=Car()
c.start()

        
    
        