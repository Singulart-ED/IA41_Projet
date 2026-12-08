#Pour mon prochain projet de dev :
    # Faire des tests unitaires
    # Faire un diagramme de classe avant de commencer pour réfléchir à l'architecture
    # Ne pas attendre avant de refactoriser




from abc import ABCMeta, abstractmethod  
import numpy as np
 



# MVC

# Controler : a besoin du model et de la view
class ControlDisplay: 
    def __init__(self):
        pass



# View : a besoin du model
class Display: 
    def __init__(self):
        pass



########################################
# Partie Model


# Faire en sorte d'éviter de réecrire 20 fois la même fonction
# par exemple vérifié qu'un int soit en 1 et 25
# vérifier la valeur d'un emplacement 

class Game: 
    def __init__(self):
        gameboard = self.GameBoard
        pass
 
    # à mettre dans un autre fichier 
    class GameBoard:
        def __init__(self):
            pass

 
class Rules: 
    def __init__(self):
        self._max_number_of_pawns = 8 #le _ est pour signifier privé car python n'a pas le concept de privé public
        pass

class Player: 
    def __init__(self):
        pass



class Ai(Player, metaclass=ABCMeta): 
    def __init__(self):
        super().__init__()
        pass

    @abstractmethod  
    def next_state(self):  
        # Message d'erreur.  
        raise NotImplementedError("Impossible de retourner les états d'une IA générique") 


class British_Museum(Ai): 
    def __init__(self):
        super().__init__()
        pass

    def next_state(self): 
        pass



