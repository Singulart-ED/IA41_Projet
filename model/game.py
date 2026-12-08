import numpy as np
from game_board import GameBoard
from rules import Rules
from player import Player
from ai import Ai
 


class Game: 
    def __init__(self):
        self.gameboard = GameBoard()
        self.rules = Rules()


    # À modifier, il ne devrait y avoir qu'une seule fonction qui vient de l'objet rule qui vérifie tout et rien d'autre dans l'objet gameBoard    
    # def place_pawns(self, element, id):
    #     if self.player1.id == id or self.player2.id == id :
    #         if self.check_if_element_is_valid(element) :
    #             if self.actual_number_of_pawns < self.max_number_of_pawns :
    #                 if self.check_if_empty(element) :
    #                     if self.player1.id == id and self.player1_number_of_pawns_placed < self.max_number_of_pawns_per_player :
    #                         self.__set_value(element, id)

    #                     if self.player2.id == id and self.player2_number_of_pawns_placed < self.max_number_of_pawns_per_player :
    #                         self.__set_value(element, id)

    #                 else :
    #                     print("Un pion est déjà sur cette case")
    #             else :
    #                 print("Nombre de pions max atteint")
    #     else :
    #         print("Joueur non valide")
 

game = Game()





player1 = Player()
player2 = Player()
ai = Ai()

# print(player1.get_id())
# print(player1.get_type())

print(game.gameboard.get_copy_of_gameBoard())


# print(ai.next_state_for_a_pawn(game.gameboard, game.rules, 5))

# test = game.gameboard.get_gameBoard()
# test[0][0] = 10
# print(test)
# print(game.gameboard.get_gameBoard())

# print(game.rules.check_if_empty(game.gameboard, 1))
# print(game.rules.check_in_a_row_win_condition(game.gameboard, 0))
# print(game.rules.check_in_a_column_win_condition(game.gameboard, 0))
# print(game.rules.check_in_diagonal_win_condition(game.gameboard, 0, 0))
# print(game.rules.check_in_square_win_condition(game.gameboard, 1, 1))
# print(game.rules.check_in_square_win_condition(game.gameboard, 2, 1))
# print(game.rules.check_in_square_win_condition(game.gameboard, 1, 2))
# print(game.rules.check_in_square_win_condition(game.gameboard, 2, 2))
# print(game.rules.check_in_square_win_condition(game.gameboard, 0, 0))
# print(game.rules.check_win_condition(game.gameboard, 7))
# print(game.rules.check_if_element_is_valid(7))
# print(game.rules.check_if_element_is_valid("a"))
# print(game.rules.check_if_element_is_valid(100))
# print(game.rules.check_if_pawn_can_move(game.gameboard, 1))
# print(game.rules.check_if_move_is_valid(game.gameboard, 1,2))
# print(game.rules.check_if_move_is_valid(game.gameboard, 1,6))
# print(game.rules.check_if_move_is_valid(game.gameboard, 1,7))
# print(game.rules.check_if_move_is_valid(game.gameboard, 1,5))
# print(game.rules.check_if_move_is_valid(game.gameboard, 1,21))
# print(game.rules.check_own_pawn(game.gameboard, 1, 1))
# print(game.rules.check_own_pawn(game.gameboard, 1, 0))
# print(game.gameboard.get_number_of_pawns())
# print(game.rules.authorize_place_pawn(game.gameboard, player1, player2, 1, 3))
# print(game.rules.authorize_place_pawn(game.gameboard, player1, player2, 1, 0))
# print(game.rules.authorize_place_pawn(game.gameboard, player1.id, player2.id, 1, player1.id))
# print(game.rules.check_if_2_pawns_have_same_id(game.gameboard, 1, 2, player1.id))

# print(game.rules.authorize_move_pawn(game.gameboard, "a", 2, player1.id))
# print(game.rules.authorize_move_pawn(game.gameboard, 1, 50, player1.id))
# print(game.rules.authorize_move_pawn(game.gameboard, 1, 20, player1.id))
# print(game.rules.authorize_move_pawn(game.gameboard, 2, 3, player2.id))
# print(game.rules.authorize_move_pawn(game.gameboard, 3, 4, player2.id))
# print(game.rules.authorize_move_pawn(game.gameboard, 2, 3, player1.id))
# print(game.rules.authorize_move_pawn(game.gameboard, 3, 4, player1.id))
