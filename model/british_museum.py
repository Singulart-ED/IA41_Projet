import numpy as np

from ai import Ai
from game_board import GameBoard
from rules import Rules



class British_museum(Ai): 
    def __init__(self):
        super().__init__()

        self.__name = "British_Museum" 



    def get_name(self): 
        return self.__name


    def _next_state_place_pawn(self, gameboard : GameBoard) : 
        # Renvoie une valeur choisie au hasard parmi toutes les cases vides
        arrayOfEmptyPlacement = gameboard.get_all_empty_location()
        return np.random.choice(arrayOfEmptyPlacement)


    def _next_state_move_pawn(self, gameboard : GameBoard) : 

        print(gameboard.get_copy_of_gameBoard())
        self.pawns_evaluation(gameboard)
        # Renvoie une valeur choisie au hasard parmi tous les déplacement possibles
        # prendre l'emplacement de tous les pions d'un joueur en fonction de l'id
        # Pour chaque emplacement ajouter au tableau des nextState
        arrayOfNextStates = np.empty((0,2), dtype='int16')

        for location_of_a_pawn in gameboard.get_location_of_all_pawns_of_a_player(self.get_id()) :
            for state in self.next_state_for_a_pawn(gameboard, location_of_a_pawn):
                arrayOfNextStates = np.append(arrayOfNextStates, [state], axis=0)

        randomIndex = np.random.randint(len(arrayOfNextStates), size=1)

        return arrayOfNextStates[randomIndex][0]
    




# a = Ai()
# print(a.get_id())

# b = British_museum()
# print(b.get_id())
# print(b.get_name())


# print(a.next_state_for_a_pawn(gameboard, rules, 5))
