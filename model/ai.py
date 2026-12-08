import numpy as np
from player import Player






# Pour rules et gameboard pour l'instant j'importe tout mais une fois que j'ai finis
# il faudra que j'importe seulement les fonctions que j'utilise afin de limiter et éviter les utilisation de fonction que l'ia ne devrais pas avoir accès

from game_board import GameBoard
from rules import Rules


class Ai:

    compteur_id = 0  

    def __init__(self):
        
        Ai.compteur_id += 2
        
        self._id = self.compteur_id
        self._type = "Ai"


    def get_type(self):
        return self._type


    def get_id(self):
        return self._id


    def _next_state_place_pawn(self, id) : 
          pass


    def _next_state_move_pawn(self, id) : 
        pass


    # Prend un emplacement et retourne un tableau avec [emplacement, possible déplacement]
    def next_state_for_a_pawn(self, gameboard : GameBoard, rules : Rules, element):

        arrayOfNextState = np.empty((0, 2), dtype='int16')

        x,y = gameboard.element_to_coordinates(element)

        if 0 <= x <= 4 and 0 <= y+1 <= 4 :
            if (gameboard.get_element_from_coordinates(x, y + 1) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x, y + 1)]], axis=0)
                # print(x, y+1)
        
        if 0 <= x <= 4 and 0 <= y-1 <= 4 :
            if (gameboard.get_element_from_coordinates(x, y - 1) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x, y - 1)]], axis=0)
                # print(x, y-1)

        if 0 <= x+1 <= 4 and 0 <= y <= 4 :
            if (gameboard.get_element_from_coordinates(x + 1, y) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x + 1, y)]], axis=0)
                # print(x+1, y)

        if 0 <= x-1 <= 4 and 0 <= y <= 4 :
            if (gameboard.get_element_from_coordinates(x - 1, y) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x - 1, y)]], axis=0)
                # print(x-1, y)

        if 0 <= x+1 <= 4 and 0 <= y+1 <= 4 :
            if (gameboard.get_element_from_coordinates(x + 1, y + 1) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x + 1, y + 1)]], axis=0)
                # print(x+1, y+1)
            
        if 0 <= x+1 <= 4 and 0 <= y-1 <= 4 :
            if (gameboard.get_element_from_coordinates(x + 1, y - 1) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x + 1, y - 1)]], axis=0)
                # print(x+1, y-1)
        
        if 0 <= x-1 <= 4 and 0 <= y+1 <= 4 :
            if (gameboard.get_element_from_coordinates(x - 1, y + 1) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x - 1, y + 1)]], axis=0)
                # print(x-1, y+1)
        
        if 0 <= x-1 <= 4 and 0 <= y-1 <= 4 :
            if (gameboard.get_element_from_coordinates(x - 1, y - 1) == 0) :
                arrayOfNextState = np.append(arrayOfNextState, [[element, gameboard.coordinates_to_element(x - 1, y - 1)]], axis=0)
                # print(x-1, y-1)
        return arrayOfNextState

