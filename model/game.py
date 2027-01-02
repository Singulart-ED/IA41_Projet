import numpy as np
import math
import time

from model.game_board import GameBoard
from model.rules import Rules
from model.player import Player
from model.ai import Ai
from model.british_museum import British_museum
from model.min_max import Min_max
 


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


    def playing_player(self) :

        if self.get_number_of_move() % 2 != 0 :
            return self._player1
        else :
            return self._player2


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
        print("La partie commence !!")

        self.__add_one_move()

        # # Place les 4 pions de chaque joueur
        # if self.first_part_of_the_game() is True :
        #     return True

        
        # if self.second_part_of_the_game() is True :
        #     return True


    # def first_part_of_the_game(self) :

    # # Tant que pions !=8
    # #   Affiche le Joueur qui doit jouer
    # #   Affiche le tour
    # #   Afficher board
    
    # #   boolPawnPlace = False
    # #   Tant que Joueur n'a pas placé un pion / boolPawnPlace == False
    # #     Joueur doit placer pion
    # #       Check si Joueur est Ai ou Human
    # #         Si humain :
    # #           Demande un emplacement au Joueur
    # #         Si Ai :
    # #           Ai retourne un emplacement
    # #       check si emplacement est authorisé
    # #         Si oui :
    # #           boolPawnPlace = True
    # #           place le pion
    # #           Ajouter un au tour
    # #           Check win condition

    #     while self._gameboard.get_number_of_pawns() != 8 :

    #         print(f"Move : {self.get_number_of_move()}")

    #         if self.get_number_of_move() % 2 != 0 :
    #             print("Tour de joueur 1")
    #         else :
    #             print("Tour de joueur 2")

    #         print(self._gameboard.get_copy_of_gameBoard())

    #         boolPawnPlace = False

    #         playing_player = self.playing_player()

    #         while boolPawnPlace is False :

    #             move = self.first_part_call_play(playing_player.get_type(), playing_player.get_id())

    #             boolAuthorize = self._rules.authorize_place_pawn(self._gameboard, self._player1.get_id(), self._player2.get_id(), move, playing_player.get_id())

    #             if boolAuthorize is True :

    #                 self._gameboard.set_element_in_gameboard(move, playing_player.get_id())
    #                 boolPawnPlace = True

    #                 print(" ")

    #                 print("Pion joué :")
    #                 print(self._gameboard.get_copy_of_gameBoard())

    #                 print(" ")
                    
    #                 if self.use_check_win_condition(move) is True :
    #                     print("Fin de partie")
    #                     return True

    #                 self.__add_one_move()

    #             else:
    #                 print("Emplacement non valide, recommencer")
        
    #     print("Tous les pions ont été placés")
    #     print(" ")


    def use_check_win_condition(self, last_move):

        if self._gameboard.get_number_of_pawns() >= 7 :
            if self._rules.check_win_condition(self._gameboard, last_move) is True :
                print(f"Move : {self.get_number_of_move()}")
                print(self._gameboard.get_copy_of_gameBoard())

                if self.get_number_of_move() % 2 != 0 :
                    print("Joueur 1")
                else :
                    print("Joueur 2")
                    
                print("GAGNÉ !!!!!!!!!!!!!")
                return True


    def first_part_call_play(self, player_type, player_id) :

        if player_type == "Ai" :
            return self.first_part_ai_play(player_id)

        else :
            return self.first_part_human_play()


    def first_part_ai_play(self, player_id) :

        if self._player1.get_id() == player_id :
            return int(self._player1._next_state_place_pawn(self._gameboard))
        else :
            return int(self._player2._next_state_place_pawn(self._gameboard))


    def first_part_human_play(self) :

        return self.ask_player_emplacement()


    # def second_part_of_the_game(self) :

    #     while True :

    #         print(f"Move : {self.get_number_of_move()}")

    #         if self.get_number_of_move() % 2 != 0 :
    #             print("Tour de joueur 1")
    #         else :
    #             print("Tour de joueur 2")

    #         print(self._gameboard.get_copy_of_gameBoard())

    #         boolPawnPlace = False

    #         playing_player = self.playing_player()

    #         while boolPawnPlace is False :

    #             from_element, to_element = self.second_part_call_play(playing_player.get_type(), playing_player.get_id())

    #             boolAuthorize = self._rules.authorize_move_pawn(self._gameboard, from_element, to_element, playing_player.get_id())
                
    #             if boolAuthorize is True :

    #                 self._gameboard.set_element_in_gameboard(from_element, 0)
    #                 self._gameboard.set_element_in_gameboard(to_element, playing_player.get_id())
    #                 boolPawnPlace = True

    #                 print(" ")

    #                 print("Pion joué :")
    #                 print(self._gameboard.get_copy_of_gameBoard())

    #                 print(" ")
                    
    #                 if self.use_check_win_condition(to_element) is True :
    #                     print("Fin de partie")
    #                     return True

    #                 self.__add_one_move()
    #             else:
    #                 print("Emplacement non valide, recommencer")

        
    def second_part_call_play(self, player_type, player_id) :

        if player_type == "Ai" :
            return self.second_part_ai_play(player_id)

        else :
            return self.second_part_human_play()


    def second_part_ai_play(self, player_id) :

        from_element = 0
        to_element = 0

        if self._player1.get_id() == player_id :
            from_element, to_element = self._player1._next_state_move_pawn(self._gameboard)
        else :
            from_element, to_element = self._player2._next_state_move_pawn(self._gameboard)

        return int(from_element), int(to_element)
    

    def second_part_human_play(self) :

        # while True :
        #     print("From")

        #     from_element = self.ask_player_emplacement()

        #     if self._rules.check_own_pawn(self._gameboard, from_element, self.playing_player().get_id()) and self._rules.check_if_pawn_can_move(self._gameboard ,from_element) :
        #         break
        
        # while True :
        # print("To")

        #     to_element = self.ask_player_emplacement()

        #     if self._rules.check_if_empty(self._gameboard, to_element) and self._rules.check_if_move_is_valid(self._gameboard, from_element, to_element) :
        #         break

        print("Déplacer le pion de la case")
        from_element = self.ask_player_emplacement()

        print("Vers la case")
        to_element = self.ask_player_emplacement()

        return from_element, to_element
        

    def ask_player_emplacement(self) :
        while True:
            userInput = input('Entrez une case entre 1 et 25 : ')
            try:
                value = int(userInput)
                if self._rules.check_if_element_is_valid(value) :
                    break
            except ValueError:
                print("Case non valide")
        return value




    def is_first_phase(self):
        return self._gameboard.get_number_of_pawns() < 8
    
    #Phase 1
    def try_place_pawn(self, move):

        # J'ai pas playing_player !!!!!!!!!!
        player = self.playing_player()
        if not self._rules.authorize_place_pawn(self._gameboard, self._player1.get_id(), self._player2.get_id(), move, player.get_id()):
            return "invalid"

        self._gameboard.set_element_in_gameboard(move, player.get_id())
        if self.use_check_win_condition(move):
            return "win"

        self.__add_one_move()
        return "ok"


    #Phase 2
    def try_move_pawn(self, from_element, to_element):
        player = self.playing_player()
        if not self._rules.authorize_move_pawn(self._gameboard, from_element, to_element, player.get_id()):
            return "invalid"

        self._gameboard.set_element_in_gameboard(from_element, 0)
        self._gameboard.set_element_in_gameboard(to_element, player.get_id())
        if self.use_check_win_condition(to_element):
            return "win"

        self.__add_one_move()
        return "ok"




# game = Game()

# player1 = Player()
# # player2 = Player()
# ai1 = Ai()
# # ai2 = British_museum()
# ai3 = British_museum()
# # game.start_game(ai2, ai3)

# # game.start_game(player1, ai3)

# ai4= Min_max()
# ai5= Min_max()
# # game.start_game(ai5, ai4)
# game.start_game(player1, ai4)

# # ai4.

# # print(ai4.get_id())
# # print(player1.get_id())
# print("Original !!!!!!!!")
# print(game._gameboard.get_copy_of_gameBoard())
# print("Original !!!!!!!!")

# action = ai4.min_max_with_alpha_beta(game._gameboard, game._rules, 1, depth=3)
# print(action)
# arrayOfNextStates = ai4.return_all_possible_move_for_a_player(game._gameboard, ai4.get_id())
# print(arrayOfNextStates)

# array = ai4.create_child(game._gameboard, ai4.get_id(), arrayOfNextStates)

# for gameboard in array :
#     print("")
#     print(gameboard.get_copy_of_gameBoard())
#     ai4.pawns_evaluation(gameboard)
#     print("")

# alpha = -math.inf
# beta = math.inf

# Faire le renvoie de la valeur trouvée !!!!!!!!!!!!!!!!!!!!

# action = ai4.min_max_with_alpha_beta(game._gameboard, game._rules, player1.get_id(), depth=3)
# print(action)

# if isinstance(action, int):
#     # Phase de placement
#     game.place_pawn(action)

# elif isinstance(action, tuple):
#     # Phase de déplacement
#     from_element, to_element = action
#     game.move_pawn(from_element, to_element)

# else:
#     # Aucun coup disponible
#     print("L'IA ne possède aucun coup possible.")


# print(ai4.min_max_with_alpha_beta(game._gameboard, 3, alpha, beta, True)) #20s

# rows = ai1.get_win_condition_rows(game._gameboard)

# # print(rows)
# # print(rows[0])

# columns = ai1.get_win_condition_columns(game._gameboard)

# # print(columns)
# # print(columns[0])

# diagonals = ai1.get_win_condition_diagonals(game._gameboard)

# print(diagonals)
# print(diagonals[0])

# squares = ai1.get_win_condition_squares(game._gameboard)
# print(squares)
# print(np.size(squares)/4)


# ai4.pawns_evaluationV3(game._gameboard)

# print(ai1.pawns_evaluationV2(game._gameboard))
# print(ai1.get_id())


# Pour Calculer le temps d'itération
# repeats = 5
# average_time = 0
# for _ in range(repeats):
#     start_time = time.perf_counter() #Timer Debut
#     print(ai4.min_max_with_alpha_beta(game._gameboard, game._rules, player1.get_id(), depth=3)) #29,57s
#     # print(ai4.min_max_with_alpha_beta(game._gameboard, 3, alpha, beta, True)) #20s
#     # print(ai4.min_max_with_alpha_betaV2(game._gameboard, 5, alpha, beta, True))# 13,7s
#     # print(ai4.min_max_with_alpha_betaV5(game._gameboard, 3, alpha, beta, True))# 13,7s
#     # print(ai4.min_max_with_alpha_betaV3(game._gameboard, 4, alpha, beta, True)) #20,1s
#     # print(ai4.min_max_with_alpha_betaV4(game._gameboard, 4, alpha, beta, True)) #19,54s
#     end_time = time.perf_counter() ##Timer Fin    
#     average_time += end_time - start_time

# print(f"Temps total : {average_time:.6f} secondes")


# Sans rien modifier
# 100079
# Méthode 1 : Temps total : 36.523963 secondes / 36.033650 secondes


# En changeant ma façon de vérifier si l'état est final
# 100079
# Méthode 2 : Temps total : 34.410510 secondes / 33.941626 secondes


# En améliorant pawns_evaluationV2 
# 100079
# Méthode 3 : Temps total : 37.235150 secondes / 36.729130 secondes / 35.987122 secondes


# En améliorant pawns_evaluationV3
# 100079
# Méthode 3 : Temps total : 36.572062 secondes / 36.547701 secondes






# array_of_pawn = game._gameboard.get_location_of_all_pawns_of_a_player(ai4.get_id())
# # ai4.check_diagonals_for_points(game._gameboard, array_of_pawn)
# # ai4.check_squares_for_points(game._gameboard, array_of_pawn)
# ai4.pawns_evaluation(game._gameboard)

# print(ai4.check_rows_for_points(game._gameboard, game._gameboard.get_location_of_all_pawns_of_a_player(ai4.get_id())))
# print(ai4.check_columns_for_points(game._gameboard, game._gameboard.get_location_of_all_pawns_of_a_player(ai4.get_id())))

# print(player1.get_id())
# print(player1.get_type())


# print(game._gameboard.get_copy_of_gameBoard())
# game.start_game(player1, ai2)
# game.start_game(player1, player2)
# game.start_game(ai2, player2)
# game.start_game(ai2, ai3)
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
