from abc import ABC, abstractmethod

class animal(ABC):
    
    #metodos abstractos
    @abstractmethod
    def hacer_sonido(self):
        pass