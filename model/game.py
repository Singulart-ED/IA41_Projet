import numpy as np
from game_board import GameBoard
from rules import Rules
from player import Player
from ai import Ai
from british_museum import British_museum
 


class Game: 

    def __init__(self):

        # À remettre en double _ 
        self._gameboard = GameBoard()
        self._player1 = None
        self._player2 = None
        self._rules = Rules()

        # À remettre en double _ 

        self.__move = 0




    def __add_one_move(self) :
        self.__move+=1


    def get_number_of_move(self) :
        return self.__move

    
    def __set_player(self, player, bool) :

        if bool is True :
            self._player1 = player
        else :
            self._player2 = player


    # Soit je lance une partie et je donne les joueur en paramètres
    # Soit je lance une partie sans paramètre et on me demande pour les 2 joueurs qui joue

    def start_game(self,player1=None, player2=None) :

        # Partie qui vérifie si player 1 et 2 sont données en paramètre

        if player1 is None :
            # demander qui joue ? Player ou Ai ?

            pass
        
        else :
            self.__set_player(player1, True) 

            # self.player1 = British_museum()
            # print(self.player1.get_name())
        
        if player2 is None :
            pass
            # demander qui joue ? Player ou Ai ?

            # self.player2 = British_museum()

        else :
            self.__set_player(player2, False) 


        # Début de la partie

        print(self._player1.get_name())
        print(self._player2.get_name())




        print("La partie commence !!")

        self.first_part_of_the_game()

        
        # Place les 4 pions de chaque joueur




    def first_part_of_the_game(self) :

        while self._gameboard.get_number_of_pawns() != 8 :

            print(game._gameboard.get_copy_of_gameBoard())

            self.__add_one_move()

            print(f"Move : {self.get_number_of_move()}")
            
            print("Joueur 1")
            
            self.first_part_call_play(self._player1.get_type(), 1)


            # Check win condition

            # if self.actual_number_of_pawns >= 7 :
            #     if self.check_win_condition(last_move) is True :
            #         print(f"Move : {self.move}")
            #         self.show_board()
            #         print("Joueur 1")
            #         print("GAGNÉ !!!!!!!!!!!!!")
            #         return True



            print(game._gameboard.get_copy_of_gameBoard())

            self.__add_one_move()

            print(f"Move : {self.get_number_of_move()}")
            
            print("Joueur 2")

            self.first_part_call_play(self._player2.get_type(), 2)
            # Check win condition


            # if self.actual_number_of_pawns >= 7 :
            #     if self.check_win_condition(last_move) is True :
            #         print(f"Move : {self.move}")
            #         self.show_board()
            #         print("Joueur 1")
            #         print("GAGNÉ !!!!!!!!!!!!!")
            #         return True
        
        print(game._gameboard.get_copy_of_gameBoard())

        print("Tous les pions ont été placés")


    def first_part_call_play(self, player_type, player_number) :

        if player_type == "Ai" :
            self.first_part_ai_play(player_number)

        else :
            self.first_part_human_play(player_number)



    # Utiliser les vérification de rules 
    # Faire en sorte de boucler tant que la valeur n'est pas bonne 
    # !!!!!!!!!!!!!!!!!!!!!!!!
    def first_part_ai_play(self, player_number) :

        if player_number == 1 :
            emplacement = int(self._player1._next_state_place_pawn(self._gameboard))

            # authorize_place_pawn(gameboard, player1_id, player2_id, element, id):

            if self._rules.authorize_place_pawn(self._gameboard, self._player1.get_id(), self._player2.get_id(), emplacement, self._player1.get_id()) :
                self._gameboard.set_element_in_gameboard(emplacement, self._player1.get_id())
        
        else :
            emplacement = int(self._player2._next_state_place_pawn(self._gameboard))

            if self._rules.authorize_place_pawn(self._gameboard, self._player2.get_id(), self._player1.get_id(), emplacement, self._player2.get_id()) :
                self._gameboard.set_element_in_gameboard(emplacement, self._player2.get_id())

    

    def first_part_human_play(self, player_id) :
        pass

        # while True :
        #     emplacement = self.ask_player_emplacement()

        #     if self.check_if_empty(emplacement) :
        #         self.player1.place_pawns(emplacement)
        #         self.actual_number_of_pawns+=1
        #         break 

        # return emplacement
        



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





# player1 = Player()
# player2 = Player()
# ai1 = Ai()
ai2 = British_museum()
ai3 = British_museum()

# print(player1.get_id())
# print(player1.get_type())

# print(game._gameboard.get_copy_of_gameBoard())
game.start_game(ai2, ai3)
# print(game._player1.get_name())
# print(game._player2)
# print(ai2.get_id())

# print(ai2._next_state_place_pawn(game.gameboard))
# print(ai2._next_state_move_pawn(game.gameboard))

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
