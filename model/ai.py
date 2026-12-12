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

    # +100_000 points for a move that won the game 

    
    # +5 points * number of empty deplacement around a pawn 


    # +100 points for a move creating three in a row, column, square, or diagonal 
    # +10 points for a move creating two in a row, column, square, or diagonal 
    # +1 point for a move creating one in a row, column, square, or diagonal 
    # +50 si pour chaque pion qui se suivent


    #  Pour la diagonale seulement dans les diagonales de minimum 4 emplacement !!!!!!!!!!!!

    # Prend un gameboard et me renvoie la valeur de l'évaluation pour un joueur
    # Il faut un minimum un pion 
    # Regarder le nombre d'id dans le gameboard
    # faire attention au carré pour ne pas le compter 2 fois

        number_of_pawns = gameboard.get_number_of_pawns_of_a_player(player_id)

        if number_of_pawns > 0 :
            location_of_all_pawns = gameboard.get_location_of_all_pawns_of_a_player(player_id)

        else :
            return 0

    
    def check_rows_for_points(self, gameboard: GameBoard, array_of_pawns_adress) :

        player_value = 0

        if np.any((array_of_pawns_adress >= 1) & (array_of_pawns_adress <= 5)) :
            array = gameboard.get_a_row_from_gameboard(0)
            player_value += self.return_points_in_a_array(array)
        
        if np.any((array_of_pawns_adress >= 6) & (array_of_pawns_adress <= 10)) :
            array = gameboard.get_a_row_from_gameboard(1)
            player_value += self.return_points_in_a_array(array)

        if np.any((array_of_pawns_adress >= 11) & (array_of_pawns_adress <= 15)) :
            array = gameboard.get_a_row_from_gameboard(2)
            player_value += self.return_points_in_a_array(array)

        if np.any((array_of_pawns_adress >= 16) & (array_of_pawns_adress <= 20)) :
            array = gameboard.get_a_row_from_gameboard(3)
            player_value += self.return_points_in_a_array(array)

        if np.any((array_of_pawns_adress >= 21) & (array_of_pawns_adress <= 25)) :
            array = gameboard.get_a_row_from_gameboard(4)
            player_value += self.return_points_in_a_array(array)

        return player_value


    def return_points_in_a_array(self, array_of_paws) :

        player_value = 0
        count = 0
        number = 0
        
        for x in array_of_paws:
            if x == self.get_id() :
                number +=1
                print(x)

        return 1


# ai = Ai()

# a = np.array([1, 2,10])

# ai.check_rows_for_points("", a)





# index = [np.where(a == 9)]

# new_a = np.delete(a, index)

# print(new_a)
# # Output: [1, 2, 5, 6, 8, 9]