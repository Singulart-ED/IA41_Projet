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

        player1_value = 0
        player2_value = 0
        
        player1_value = self.pawns_evaluation_for_a_player(gameboard, self.get_id())

        all_id_in_gameboard = gameboard.get_all_id_in_gameboard()

        if np.size(all_id_in_gameboard) > 1 :
            
            player2_id = 0
            index = np.where(all_id_in_gameboard != self.get_id())
            player2_id = all_id_in_gameboard[index][0]

            if player2_id != 0 :
                player2_value = self.pawns_evaluation_for_a_player(gameboard, player2_id)

        # print("")
        # print(f"Player 1 : {player1_value}")
        # print(f"Player 2 : {player2_value}")
        # print(f"Résulat : {player1_value - player2_value}")
        # print("")

        return player1_value - player2_value




    # Faire une fonction qui vérifie 1 joueurs et qui renvoie sa valeur
    # La fonction prend en paramètre l'id du joueur qui se fait calculer
    def pawns_evaluation_for_a_player(self, gameboard : GameBoard, player_id) :

        # Prend un gameboard et me renvoie la valeur de l'évaluation pour un joueur
        # Il faut un minimum un pion 
        # Regarder le nombre d'id dans le gameboard


        # Configuration	Score
        # 1 pion IA, 0 adversaire	+1
        # 2 pions IA, 0 adversaire	+10
        # 3 pions IA, 0 adversaire	+100
        # 4 pions IA	+100 000
        # 1 pion adversaire, 0 IA	-1
        # 2 pions adversaire, 0 IA	-10
        # 3 pions adversaire, 0 IA	-100
        # 4 pions adversaire	-100 000

        # Mobilité supplémentaire de l'IA	+1 par déplacement
        # Mobilité supplémentaire de l'adversaire	-1 par déplacement

        # Pour chaque formation :
        # 1. Vérifier si elle contient au moins un pion adverse. Si oui, elle ne peut plus être complétée par ton joueur.
        # 2. Compter le nombre de pions de ton joueur présents dans cette formation.
        # 3. Attribuer un score selon ce nombre.

        player_value = 0

        number_of_pawns = gameboard.get_number_of_pawns_of_a_player(player_id)

        if number_of_pawns > 0 :
            location_of_all_pawns = gameboard.get_location_of_all_pawns_of_a_player(player_id)

            player_value += self.check_rows_for_points(gameboard, location_of_all_pawns, player_id)
            player_value += self.check_columns_for_points(gameboard, location_of_all_pawns, player_id)
            player_value += self.check_diagonals_for_points(gameboard, location_of_all_pawns, player_id)
            player_value += self.check_squares_for_points(gameboard, location_of_all_pawns, player_id)
            player_value += self.calculs_point_for_mobility(gameboard, location_of_all_pawns)

        return player_value

    
    def calculs_point_for_mobility(self, gameboard : GameBoard, location_of_all_pawns) :
        player_value = 0

        for i in range(np.size(location_of_all_pawns)) :

            array_of_mobility = self.next_state_for_a_pawn(gameboard, location_of_all_pawns[i])

            player_value += int(np.size(array_of_mobility) / 2) # divise par 2 car il me compte les valeurs dans les sous tableaux

        return player_value


# Formation	Nombre de possibilités
# Alignements horizontaux de 4 cases 10 OK
# Alignements verticaux de 4 cases	10 OK
# Alignements diagonaux de 4 cases	8 OK
# Carrés de 2 × 2	16  OK
# Total	44

    
    def check_rows_for_points(self, gameboard: GameBoard, array_of_pawns_adress, player_id) :

        player_value = 0

        if np.any((array_of_pawns_adress >= 1) & (array_of_pawns_adress <= 5)) :
            array_of_5 = gameboard.get_a_row_from_gameboard(0)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)
        
        if np.any((array_of_pawns_adress >= 6) & (array_of_pawns_adress <= 10)) :
            array_of_5 = gameboard.get_a_row_from_gameboard(1)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)

        if np.any((array_of_pawns_adress >= 11) & (array_of_pawns_adress <= 15)) :
            array_of_5 = gameboard.get_a_row_from_gameboard(2)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)

        if np.any((array_of_pawns_adress >= 16) & (array_of_pawns_adress <= 20)) :
            array_of_5 = gameboard.get_a_row_from_gameboard(3)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)

        if np.any((array_of_pawns_adress >= 21) & (array_of_pawns_adress <= 25)) :
            array_of_5 = gameboard.get_a_row_from_gameboard(4)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)

        return player_value


    def check_columns_for_points(self, gameboard: GameBoard, array_of_pawns_adress, player_id) :

        player_value = 0

        emplacement = [1, 6, 11, 16, 21]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement)
        if np.any(array_of_bool) :
            array_of_5 = gameboard.get_a_column_from_gameboard(0)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)

        
        emplacement = [2, 7, 12, 17, 22]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement)
        if np.any(array_of_bool) :
            array_of_5 = gameboard.get_a_column_from_gameboard(1)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)


        emplacement = [3, 8, 13, 18, 23]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement)
        if np.any(array_of_bool) :   
            array_of_5 = gameboard.get_a_column_from_gameboard(2)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)


        emplacement = [4, 9, 14, 19, 24]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement)
        if np.any(array_of_bool) :   
            array_of_5 = gameboard.get_a_column_from_gameboard(3)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)


        emplacement = [5, 10, 15, 20, 25]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement)
        if np.any(array_of_bool) :   
            array_of_5 = gameboard.get_a_column_from_gameboard(4)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)

        return player_value


    def check_diagonals_for_points(self, gameboard: GameBoard, array_of_pawns_adress, player_id) :

        player_value = 0

        # top left diagonals 

        emplacement1 = [2, 8, 14, 20]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement1)
        if np.any(array_of_bool) :
            x, y = gameboard.element_to_coordinates(2)
            array_of_4 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
            player_value += self.return_points_in_a_array(array_of_4, player_id)


        emplacement2 = [1, 7, 13, 19, 25]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement2)
        if np.any(array_of_bool) :
            x, y = gameboard.element_to_coordinates(1)
            array_of_5 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)


        emplacement3 = [6, 12, 18, 24]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement3)
        if np.any(array_of_bool) :
            x, y = gameboard.element_to_coordinates(6)
            array_of_4 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
            player_value += self.return_points_in_a_array(array_of_4, player_id)


        # top right diagonals 
        emplacement4 = [4, 8, 12, 16]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement4)
        if np.any(array_of_bool) :
            x, y = gameboard.element_to_coordinates(4)
            array_of_4 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
            player_value += self.return_points_in_a_array(array_of_4, player_id)
            
        emplacement5 = [5, 9, 13, 17, 21]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement5)
        if np.any(array_of_bool) :
            x, y = gameboard.element_to_coordinates(5)
            array_of_5 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
            player_value += self.take_array_of_5_return_points(array_of_5, player_id)


        emplacement6 = [10, 14, 18, 22]
        array_of_bool = np.isin(array_of_pawns_adress, emplacement6)
        if np.any(array_of_bool) :
            x, y = gameboard.element_to_coordinates(10)
            array_of_4 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
            player_value += self.return_points_in_a_array(array_of_4, player_id)

        return player_value


    def check_squares_for_points(self, gameboard: GameBoard, array_of_pawns_adress, player_id) :
        player_value = 0
        
        # Première rangée (lignes 1 et 2)
        emplacement1 = [1, 2, 6, 7]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement1, player_id)

        emplacement2 = [2, 3, 7, 8]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement2, player_id)

        emplacement3 = [3, 4, 8, 9]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement3, player_id)

        emplacement4 = [4, 5, 9, 10]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement4, player_id)

        # Deuxième rangée (lignes 2 et 3)
        emplacement5 = [6, 7, 11, 12]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement5, player_id)

        emplacement6 = [7, 8, 12, 13]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement6, player_id)

        emplacement7 = [8, 9, 13, 14]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement7, player_id)

        emplacement8 = [9, 10, 14, 15]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement8, player_id)

        # Troisième rangée (lignes 3 et 4)
        emplacement9 = [11, 12, 16, 17]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement9, player_id)

        emplacement10 = [12, 13, 17, 18]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement10, player_id)

        emplacement11 = [13, 14, 18, 19]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement11, player_id)

        emplacement12 = [14, 15, 19, 20]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement12, player_id)

        # Quatrième rangée (lignes 4 et 5)
        emplacement13 = [16, 17, 21, 22]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement13, player_id)

        emplacement14 = [17, 18, 22, 23]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement14, player_id)

        emplacement15 = [18, 19, 23, 24]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement15, player_id)

        emplacement16 = [19, 20, 24, 25]
        player_value += self.take_emplacement_return_value_if_contain_adress_of_pawn(gameboard, array_of_pawns_adress, emplacement16, player_id)

        return player_value


    def take_emplacement_return_value_if_contain_adress_of_pawn(self, gameboard : GameBoard, array_of_pawns_adress, emplacement, player_id):
        player_value = 0

        array_of_bool = np.isin(array_of_pawns_adress, emplacement)
        if np.any(array_of_bool) :
            
            array_of_4 = np.empty((4), dtype='int16')
            array_of_4[0] = gameboard.get_element_from_element(emplacement[0])
            array_of_4[1] = gameboard.get_element_from_element(emplacement[1])
            array_of_4[2] = gameboard.get_element_from_element(emplacement[2])
            array_of_4[3] = gameboard.get_element_from_element(emplacement[3])

            player_value += self.return_points_in_a_array(array_of_4, player_id)

        return player_value

    
    def take_array_of_5_return_points(self, array_of_5, player_id):
        player_value = 0

        new_array1, new_array2 = self.split_array_of_5_into_2_array_of_4(array_of_5)
        player_value += self.return_points_in_a_array(new_array1, player_id)
        player_value += self.return_points_in_a_array(new_array2, player_id)

        return player_value


    def split_array_of_5_into_2_array_of_4(self, array_of_5) :
        indices1 = [0, 1, 2, 3]
        indices2 = [1, 2, 3, 4]
        new_array1 = np.take(array_of_5, indices1)
        new_array2 = np.take(array_of_5, indices2)

        return new_array1, new_array2


    # Ne prend que des tableaux de 4 valeurs

    # # LE PROBLEME C'EST QUE ÇA COMPARE EN FONCTION DE SELF.GET_ID ALORS QUE POUR PLAYER2 C'EST PAS POSSIBLE
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    # !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    def return_points_in_a_array(self, array_of_paws, player_id) :

        # Configuration	Score
        # 1 pion IA, 0 adversaire	+1
        # 2 pions IA, 0 adversaire	+10
        # 3 pions IA, 0 adversaire	+100
        # 4 pions IA	+100 000

        # Vérifier si elle contient au moins un pion adverse. Si oui, elle ne peut plus être complétée par ton joueur.

        player_value = 0
        count = 0

        array_of_bool = np.isin(array_of_paws, player_id)
        if np.any(array_of_bool) :

            unique_elements, counts = np.unique(array_of_paws, return_counts=True)

            if not (np.any(~np.isin(unique_elements, [0, player_id])))  :

                for i in range(np.size(unique_elements)) :

                    if unique_elements[i] == player_id :
                        count = counts[i]

            if count == 1 :
                player_value = 1
            elif count == 2 :
                player_value = 10
            elif count == 3 :
                player_value = 100
            elif count == 4 :
                player_value = 100_000

        return player_value












# ############################################################ V2 ############################################################


#     def pawns_evaluationV2(self, gameboard : GameBoard) :

#         player1_value = 0
#         player2_value = 0

#         player1_id = self.get_id()

#         all_id_in_gameboard = gameboard.get_all_id_in_gameboard()

#         player2_id = 99

#         if np.size(all_id_in_gameboard) > 1 :
            
#             player2_id = 0
#             index = np.where(all_id_in_gameboard != player1_id)
#             player2_id = all_id_in_gameboard[index][0]

#         all_win_condition_array = self.get_all_wins_condition_array(gameboard)
#         # print(all_win_condition_array)
#         # print(np.size(all_win_condition_array)/4)

#         for array in all_win_condition_array :

#             player1, player2 = self.return_points_in_a_arrayV2(array, player1_id, player2_id)
#             # print(f"Player 1 : {player1}")
#             # print(f"Player 2 : {player2}")

#             player1_value += player1
#             player2_value += player2

#         # print("")
#         # print(f"Player 1 : {player1_value}")
#         # print(f"Player 2 : {player2_value}")
#         # print(f"Résulat : {player1_value - player2_value}")
#         # print("")

#         # print(player1_id)
#         # print(player2_id)
#         # print(all_id_in_gameboard)


#         return player1_value - player2_value




#     def get_all_wins_condition_array(self, gameboard: GameBoard) :

#         all_rows = self.get_win_condition_rows(gameboard)
#         all_columns = self.get_win_condition_columns(gameboard)
#         all_diagonals = self.get_win_condition_diagonals(gameboard)
#         all_squares = self.get_win_condition_squares(gameboard)

#         # # print(all_rows)
#         # print(np.size(all_rows)/4)
#         # # print(all_columns)
#         # print(np.size(all_columns)/4)
#         # # print(all_diagonals)
#         # print(np.size(all_diagonals)/4)
#         # # print(all_squares)
#         # print(np.size(all_squares)/4)
        
#         array_1 = np.concatenate((all_rows, all_columns), axis=0)
#         array_2 = np.concatenate((all_diagonals, all_squares), axis=0)
#         all_wins_condition_array = np.concatenate((array_1, array_2), axis=0)

#         # print(all_wins_condition_array)
#         # print(np.size(all_wins_condition_array)/4)


#         return all_wins_condition_array


#     def get_win_condition_rows(self, gameboard: GameBoard):
#         array_of_rows = []

#         for i in range(5) :
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(gameboard.get_a_row_from_gameboard(i))
#             array_of_rows.append(two_array_of_4[0])
#             array_of_rows.append(two_array_of_4[1])

#         return np.array(array_of_rows, dtype="int16")


#     def get_win_condition_columns(self, gameboard: GameBoard) :
#         array_of_columns = []

#         for i in range(5) :
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(gameboard.get_a_column_from_gameboard(i))
#             array_of_columns.append(two_array_of_4[0])
#             array_of_columns.append(two_array_of_4[1])

#         return np.array(array_of_columns, dtype="int16")



#     def get_win_condition_diagonals(self, gameboard: GameBoard) :
#         array_of_diagonals = []

#         #   Top Left
#         x, y = gameboard.element_to_coordinates(2)
#         array_of_4 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
#         array_of_diagonals.append(array_of_4)


#         x, y = gameboard.element_to_coordinates(1)
#         array_of_5 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
#         two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#         array_of_diagonals.append(two_array_of_4[0])
#         array_of_diagonals.append(two_array_of_4[1])

#         x, y = gameboard.element_to_coordinates(6)
#         array_of_4 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
#         array_of_diagonals.append(array_of_4)


#         #   Top Right
#         x, y = gameboard.element_to_coordinates(4)
#         array_of_4 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
#         array_of_diagonals.append(array_of_4)
        
#         x, y = gameboard.element_to_coordinates(5)
#         array_of_5 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
#         two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#         array_of_diagonals.append(two_array_of_4[0])
#         array_of_diagonals.append(two_array_of_4[1])

#         x, y = gameboard.element_to_coordinates(10)
#         array_of_4 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
#         array_of_diagonals.append(array_of_4)

#         return np.array(array_of_diagonals, dtype="int16")



#     def get_win_condition_squares(self, gameboard: GameBoard) :
#         array_of_squares = []

#         for i in range(19) :

#             if i == 4 or i == 9 or i == 14 :
#                 continue

#             array_of_4 = np.empty((4), dtype='int16')

#             array_of_4[0] = gameboard.get_element_from_element(i+1)
#             array_of_4[1] = gameboard.get_element_from_element(i+2)
#             array_of_4[2] = gameboard.get_element_from_element(i+6)
#             array_of_4[3] = gameboard.get_element_from_element(i+7)
#             array_of_squares.append(array_of_4)

#         return np.array(array_of_squares, dtype="int16")
    


#     def return_points_in_a_arrayV2(self, array_of_paws, player1_id, player2_id) :

#             player1_value = 0
#             player2_value = 0
#             player_value = 0

#             count = 0

#             bool_player1 = np.any(np.isin(array_of_paws, player1_id))
#             bool_player2 = np.any(np.isin(array_of_paws, player2_id))

#             if not (bool_player1 and bool_player2) :
#                 if bool_player1 or bool_player2 :

#                     unique_elements, counts = np.unique(array_of_paws, return_counts=True)

#                     for i in range(np.size(unique_elements)) :

#                         if unique_elements[i] == player1_id or unique_elements[i] == player2_id :
#                             count = counts[i]


#                     if count == 1 :
#                         player_value = 1
#                     elif count == 2 :
#                         player_value = 10
#                     elif count == 3 :
#                         player_value = 100
#                     elif count == 4 :
#                         player_value = 100_000

#                     if bool_player1 :
#                         player1_value = player_value
#                     else :
#                         player2_value = player_value

#             return player1_value, player2_value















# ############################################################ V3 ############################################################


#     def pawns_evaluationV3(self, gameboard : GameBoard) :

#         player1_value = 0
#         player2_value = 0

#         player1_id = self.get_id()

#         all_id_in_gameboard = gameboard.get_all_id_in_gameboard()

#         player2_id = 99

#         if np.size(all_id_in_gameboard) > 1 :
            
#             player2_id = 0
#             index = np.where(all_id_in_gameboard != player1_id)
#             player2_id = all_id_in_gameboard[index][0]



#         array_of_all_pawns_player1 = gameboard.get_location_of_all_pawns_of_a_player(player1_id)
#         array_of_all_pawns_player2 = gameboard.get_location_of_all_pawns_of_a_player(player2_id)

#         array_of_pawns_adress = np.concatenate((array_of_all_pawns_player1, array_of_all_pawns_player2), axis=0)

#         all_win_condition_array = self.get_all_wins_condition_arrayV3(gameboard, array_of_pawns_adress)
#         # print(all_win_condition_array)
#         # print(np.size(all_win_condition_array)/4)

#         for array in all_win_condition_array :

#             player1, player2 = self.return_points_in_a_arrayV2(array, player1_id, player2_id)
#             # print(f"Player 1 : {player1}")
#             # print(f"Player 2 : {player2}")

#             player1_value += player1
#             player2_value += player2

#         player1_value += self.calculs_point_for_mobility(gameboard, array_of_all_pawns_player1)
#         player2_value += self.calculs_point_for_mobility(gameboard, array_of_all_pawns_player2)
    
#         print("")
#         print(f"Player 1 : {player1_value}")
#         print(f"Player 2 : {player2_value}")
#         print(f"Résulat : {player1_value - player2_value}")
#         print("")

#         # print(player1_id)
#         # print(player2_id)
#         # print(all_id_in_gameboard)


   

#         return player1_value - player2_value



#     def get_all_wins_condition_arrayV3(self, gameboard: GameBoard, array_of_pawns_adress) :

#         all_rows = self.get_win_condition_rowsV3(gameboard, array_of_pawns_adress)
#         all_columns = self.get_win_condition_columnsV3(gameboard, array_of_pawns_adress)
#         all_diagonals = self.get_win_condition_diagonalsV3(gameboard, array_of_pawns_adress)
#         all_squares = self.get_win_condition_squaresV3(gameboard, array_of_pawns_adress)

#         # print(all_rows)
#         print(np.size(all_rows)/4)
#         # print(all_columns)
#         print(np.size(all_columns)/4)
#         # print(all_diagonals)
#         print(np.size(all_diagonals)/4)
#         # print(all_squares)
#         print(np.size(all_squares)/4)
        
#         array_1 = np.concatenate((all_rows, all_columns), axis=0)
#         array_2 = np.concatenate((all_diagonals, all_squares), axis=0)
#         all_wins_condition_array = np.concatenate((array_1, array_2), axis=0)

#         # print(all_wins_condition_array)
#         # print(np.size(all_wins_condition_array)/4)


#         return all_wins_condition_array


#     def get_win_condition_rowsV3(self, gameboard: GameBoard, array_of_pawns_adress):
#         array_of_rows = []

#         if np.any((array_of_pawns_adress >= 1) & (array_of_pawns_adress <= 5)) :
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(gameboard.get_a_row_from_gameboard(0))
#             array_of_rows.append(two_array_of_4[0])
#             array_of_rows.append(two_array_of_4[1])
        
#         if np.any((array_of_pawns_adress >= 6) & (array_of_pawns_adress <= 10)) :
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(gameboard.get_a_row_from_gameboard(1))
#             array_of_rows.append(two_array_of_4[0])
#             array_of_rows.append(two_array_of_4[1])

#         if np.any((array_of_pawns_adress >= 11) & (array_of_pawns_adress <= 15)) :
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(gameboard.get_a_row_from_gameboard(2))
#             array_of_rows.append(two_array_of_4[0])
#             array_of_rows.append(two_array_of_4[1])

#         if np.any((array_of_pawns_adress >= 16) & (array_of_pawns_adress <= 20)) :
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(gameboard.get_a_row_from_gameboard(3))
#             array_of_rows.append(two_array_of_4[0])
#             array_of_rows.append(two_array_of_4[1])

#         if np.any((array_of_pawns_adress >= 21) & (array_of_pawns_adress <= 25)) :
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(gameboard.get_a_row_from_gameboard(4))
#             array_of_rows.append(two_array_of_4[0])
#             array_of_rows.append(two_array_of_4[1])

#         return np.array(array_of_rows, dtype="int16")


#     def get_win_condition_columnsV3(self, gameboard: GameBoard, array_of_pawns_adress) :

#         array_of_columns = []


#         emplacement = [1, 6, 11, 16, 21]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement)
#         if np.any(array_of_bool) :
#             array_of_5 = gameboard.get_a_column_from_gameboard(0)
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#             array_of_columns.append(two_array_of_4[0])
#             array_of_columns.append(two_array_of_4[1])


        
#         emplacement = [2, 7, 12, 17, 22]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement)
#         if np.any(array_of_bool) :
#             array_of_5 = gameboard.get_a_column_from_gameboard(1)
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#             array_of_columns.append(two_array_of_4[0])
#             array_of_columns.append(two_array_of_4[1])

#         emplacement = [3, 8, 13, 18, 23]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement)
#         if np.any(array_of_bool) :   
#             array_of_5 = gameboard.get_a_column_from_gameboard(2)
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#             array_of_columns.append(two_array_of_4[0])
#             array_of_columns.append(two_array_of_4[1])

#         emplacement = [4, 9, 14, 19, 24]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement)
#         if np.any(array_of_bool) :   
#             array_of_5 = gameboard.get_a_column_from_gameboard(3)
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#             array_of_columns.append(two_array_of_4[0])
#             array_of_columns.append(two_array_of_4[1])

#         emplacement = [5, 10, 15, 20, 25]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement)
#         if np.any(array_of_bool) :   
#             array_of_5 = gameboard.get_a_column_from_gameboard(4)
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#             array_of_columns.append(two_array_of_4[0])
#             array_of_columns.append(two_array_of_4[1])


#         return np.array(array_of_columns, dtype="int16")



#     def get_win_condition_diagonalsV3(self, gameboard: GameBoard, array_of_pawns_adress) :
#         array_of_diagonals = []

#         emplacement1 = [2, 8, 14, 20]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement1)
#         if np.any(array_of_bool) :
#             x, y = gameboard.element_to_coordinates(2)
#             array_of_4 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
#             array_of_diagonals.append(array_of_4)


#         emplacement2 = [1, 7, 13, 19, 25]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement2)
#         if np.any(array_of_bool) :
#             x, y = gameboard.element_to_coordinates(1)
#             array_of_5 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#             array_of_diagonals.append(two_array_of_4[0])
#             array_of_diagonals.append(two_array_of_4[1])


#         emplacement3 = [6, 12, 18, 24]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement3)
#         if np.any(array_of_bool) :
#             x, y = gameboard.element_to_coordinates(6)
#             array_of_4 = gameboard.get_top_left_diagonal_from_gameboard(x, y)
#             array_of_diagonals.append(array_of_4)


#         # top right diagonals 
#         emplacement4 = [4, 8, 12, 16]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement4)
#         if np.any(array_of_bool) :
#             x, y = gameboard.element_to_coordinates(4)
#             array_of_4 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
#             array_of_diagonals.append(array_of_4)
            
#         emplacement5 = [5, 9, 13, 17, 21]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement5)
#         if np.any(array_of_bool) :
#             x, y = gameboard.element_to_coordinates(5)
#             array_of_5 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
#             two_array_of_4 = self.split_array_of_5_into_2_array_of_4(array_of_5)
#             array_of_diagonals.append(two_array_of_4[0])
#             array_of_diagonals.append(two_array_of_4[1])


#         emplacement6 = [10, 14, 18, 22]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement6)
#         if np.any(array_of_bool) :
#             x, y = gameboard.element_to_coordinates(10)
#             array_of_4 = gameboard.get_top_right_diagonal_from_gameboard(x, y)
#             array_of_diagonals.append(array_of_4)


#         return np.array(array_of_diagonals, dtype="int16")



#     def get_win_condition_squaresV3(self, gameboard: GameBoard, array_of_pawns_adress) :
#         array_of_squares = []


#         # Première rangée (lignes 1 et 2)
#         emplacement1 = [1, 2, 6, 7]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement1)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement1)
#             array_of_squares.append(array_of_4)


#         emplacement2 = [2, 3, 7, 8]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement2)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement2)
#             array_of_squares.append(array_of_4)

#         emplacement3 = [3, 4, 8, 9]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement3)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement3)
#             array_of_squares.append(array_of_4)


#         emplacement4 = [4, 5, 9, 10]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement4)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement4)
#             array_of_squares.append(array_of_4)

                
#         # Deuxième rangée (lignes 2 et 3)
#         emplacement5 = [6, 7, 11, 12]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement5)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement5)
#             array_of_squares.append(array_of_4)


#         emplacement6 = [7, 8, 12, 13]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement6)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement6)
#             array_of_squares.append(array_of_4)


#         emplacement7 = [8, 9, 13, 14]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement7)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement7)
#             array_of_squares.append(array_of_4)


#         emplacement8 = [9, 10, 14, 15]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement8)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement8)
#             array_of_squares.append(array_of_4)


#         # Troisième rangée (lignes 3 et 4)
#         emplacement9 = [11, 12, 16, 17]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement9)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement9)
#             array_of_squares.append(array_of_4)


#         emplacement10 = [12, 13, 17, 18]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement10)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement10)
#             array_of_squares.append(array_of_4)


#         emplacement11 = [13, 14, 18, 19]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement11)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement11)
#             array_of_squares.append(array_of_4)


#         emplacement12 = [14, 15, 19, 20]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement12)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement12)
#             array_of_squares.append(array_of_4)



#         # Quatrième rangée (lignes 4 et 5)
#         emplacement13 = [16, 17, 21, 22]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement13)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement13)
#             array_of_squares.append(array_of_4)


#         emplacement14 = [17, 18, 22, 23]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement14)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement14)
#             array_of_squares.append(array_of_4)


#         emplacement15 = [18, 19, 23, 24]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement15)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement15)
#             array_of_squares.append(array_of_4)


#         emplacement16 = [19, 20, 24, 25]
#         array_of_bool = np.isin(array_of_pawns_adress, emplacement16)
#         if np.any(array_of_bool) :
#             array_of_4 = self.take_square_return_arrayV3(gameboard, emplacement16)
#             array_of_squares.append(array_of_4)

#         return np.array(array_of_squares, dtype="int16")
    

#     def take_square_return_arrayV3(self, gameboard : GameBoard, squares):

#         array_of_4 = np.empty((4), dtype='int16')

#         array_of_4[0] = gameboard.get_element_from_element(squares[0])
#         array_of_4[1] = gameboard.get_element_from_element(squares[1])
#         array_of_4[2] = gameboard.get_element_from_element(squares[2])
#         array_of_4[3] = gameboard.get_element_from_element(squares[3])

#         return array_of_4



#     def return_points_in_a_arrayV2(self, array_of_paws, player1_id, player2_id) :

#             player1_value = 0
#             player2_value = 0
#             player_value = 0

#             count = 0

#             bool_player1 = np.any(np.isin(array_of_paws, player1_id))
#             bool_player2 = np.any(np.isin(array_of_paws, player2_id))

#             if not (bool_player1 and bool_player2) :
#                 if bool_player1 or bool_player2 :

#                     unique_elements, counts = np.unique(array_of_paws, return_counts=True)

#                     for i in range(np.size(unique_elements)) :

#                         if unique_elements[i] == player1_id or unique_elements[i] == player2_id :
#                             count = counts[i]


#                     if count == 1 :
#                         player_value = 1
#                     elif count == 2 :
#                         player_value = 10
#                     elif count == 3 :
#                         player_value = 100
#                     elif count == 4 :
#                         player_value = 100_000

#                     if bool_player1 :
#                         player1_value = player_value
#                     else :
#                         player2_value = player_value

#             return player1_value, player2_value


























# ai = Ai()


# print(ai.return_points_in_a_arrayV2([0,0,0,0], 1, 2))

# bool_player1 = False
# bool_player2 = True

# if not (bool_player1 and bool_player2) :
#     if bool_player1 or bool_player2 :
#         print("oui")

# print(ai.split_array_of_5_into_2_array_of_4([1, 10, 15, 20, 25]))
# ai.check_columns_for_points([1, 2, 4, 5])

# a = np.array([1, 2,10])

# ai.check_rows_for_points("", a)


# index = [np.where(a == 9)]

# new_a = np.delete(a, index)

# print(new_a)
# # Output: [1, 2, 5, 6, 8, 9]




