import numpy as np

from ai import Ai
from game_board import GameBoard
from rules import Rules



class Min_max(Ai): 
    def __init__(self):
        super().__init__()

        self.__name = "Min_max" 



    def get_name(self): 
        return self.__name


    def _next_state_place_pawn(self, gameboard : GameBoard) : 
        pass

    def _next_state_move_pawn(self, gameboard : GameBoard) : 
        pass
    
