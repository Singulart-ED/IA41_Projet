import numpy as np
import math
import time

from model.game_board import GameBoard
from model.rules import Rules
 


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


    def start_game(self,player1, player2) :

        self.__set_player(player1, True) 
        self.__set_player(player2, False) 

        # Début de la partie
        print("La partie commence !!")

        self.__add_one_move()

        # # Place les 4 pions de chaque joueur
        # if self.first_part_of_the_game() is True :
        #     return True

        
        # if self.second_part_of_the_game() is True :
        #     return True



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

        # else :
        #     return self.first_part_human_play()


    def first_part_ai_play(self, player_id) :

        if self._player1.get_id() == player_id :
            return int(self._player1._next_state_place_pawn(self._gameboard))
        else :
            return int(self._player2._next_state_place_pawn(self._gameboard))


        
    def second_part_call_play(self, player_type, player_id) :

        if player_type == "Ai" :
            return self.second_part_ai_play(player_id)

        # else :
        #     return self.second_part_human_play()


    def second_part_ai_play(self, player_id) :

        from_element = 0
        to_element = 0

        if self._player1.get_id() == player_id :
            from_element, to_element = self._player1._next_state_move_pawn(self._gameboard)
        else :
            from_element, to_element = self._player2._next_state_move_pawn(self._gameboard)

        return int(from_element), int(to_element)
    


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





# Version Console ------------------------------------

    # def first_part_human_play(self) :

    #     return self.ask_player_emplacement()

    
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





    # def second_part_human_play(self) :

    #     # while True :
    #     #     print("From")

    #     #     from_element = self.ask_player_emplacement()

    #     #     if self._rules.check_own_pawn(self._gameboard, from_element, self.playing_player().get_id()) and self._rules.check_if_pawn_can_move(self._gameboard ,from_element) :
    #     #         break
        
    #     # while True :
    #     # print("To")

    #     #     to_element = self.ask_player_emplacement()

    #     #     if self._rules.check_if_empty(self._gameboard, to_element) and self._rules.check_if_move_is_valid(self._gameboard, from_element, to_element) :
    #     #         break

    #     print("Déplacer le pion de la case")
    #     from_element = self.ask_player_emplacement()

    #     print("Vers la case")
    #     to_element = self.ask_player_emplacement()

    #     return from_element, to_element

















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



