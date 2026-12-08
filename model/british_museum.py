from ai import Ai
from game_board import GameBoard
from rules import Rules



class British_museum(Ai): 
    def __init__(self):
        super().__init__()

        self.__name = "British_Museum" 



    def get_name(self): 
        return self.__name




a = Ai()
print(a.get_id())

b = British_museum()
print(b.get_id())
print(b.get_name())


        # print(self.next_state_for_a_pawn(gameboard, rules, 5))
