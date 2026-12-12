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
    def next_state_for_a_pawn(self, gameboard : GameBoard, element):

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


    def pawns_evaluation(self, gameboard : GameBoard) :


    # Regarder le nombre d'id dans la partie et de pion
    # Car je ne vais pas savoir combien de pions il va y avoir

    # regarder pour joueur 1
    # regarder pour joueur2
    # Faire l'un moins l'autre

    # mettre la valeurs de 2 joueur à 0 au début
    # Si 1 id, seul faire son calcule
    # Si 2 id, faire Self=player1 - player2

        
        player1_value = self.pawns_evaluation_for_a_player(self.get_id())
        
        player2_value = 0


        all_id_in_gameboard = gameboard.get_all_id_in_gameboard()

        if np.size(all_id_in_gameboard) > 0 :
            player2_id = 0
            player2_id = [np.where(all_id_in_gameboard != self.get_id())]

            if player2_id != 0 :
                player2_value = self.pawns_evaluation_for_a_player(player2_id)

        return player1_value - player2_value




    # Faire une fonction qui vérifie 1 joueurs et qui renvoie sa valeur
    # La fonction prend en paramètre l'id du joueur qui se fait calculer
    def pawns_evaluation_for_a_player(self, gameboard : GameBoard, player_id) :

    # +2,000 points for a move that won the game 

    # +800 points for a move preventing the opponent from winning the game 

    # +100 points for a move creating three in a row, column, square, or diagonal 

    # +5 points * number of empty deplacement around a pawn 

    # +10 points for a move creating two in a row, column, square, or diagonal 

    # +1 point for a move creating one in a row, column, square, or diagonal 


    #  Pour la diagonale seulement dans les diagonales de minimum 4 emplacement !!!!!!!!!!!!

    # Prend un gameboard et me renvoie la valeur de l'évaluation pour un joueur
    # Il faut un minimum un pion 
    # Regarder le nombre d'id dans le gameboard


        number_of_pawns = gameboard.get_number_of_pawns_of_a_player(player_id)

        if number_of_pawns > 0 :
            location_of_all_pawns = gameboard.get_location_of_all_pawns_of_a_player(player_id)

        else :
            return 0






# a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9])


# index = [np.where(a == 9)]

# new_a = np.delete(a, index)

# print(new_a)
# # Output: [1, 2, 5, 6, 8, 9]