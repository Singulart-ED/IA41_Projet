# from game_board import GameBoard


class Rules: 
    def __init__(self):
        self.__max_number_of_pawns = 8 
        self.__max_number_of_pawns_per_player = 4
        self.__player1_color = "black"
        self.__player2_color = "red"

    def check_if_empty(self, element):
        x,y = self.element_to_coordinates(element)
        if self.gameBoard[x][y] == 0 :
            return True
        else :
            return False