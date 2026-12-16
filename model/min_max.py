import numpy as np
import math

from ai import Ai
from game_board import GameBoard
from rules import Rules


rules = Rules()



# ###
#     # Tests d'améliorations

#     # def min_max_with_alpha_betaV2(self, position, depth, alpha, beta, maximizingPlayer, array_of_state=None) :


#         # POINT D'AMELIORATION !!!!!!!! :
#         # Faire en sorte de trouver un autre moyen de vérifier si une partie est finie pour éviter de passer par cette fonction à chaque fois
#         # print(position.get_copy_of_gameBoard())


#         # POINT D'AMELIORATION !!!!!!!! :
#         # Refaire ma fonction eval en mieux qui prendra 2 fois moins de temps
#         if array_of_state is not None :
#             # print(array_of_state)
#             # print(array_of_state[1])
#             if depth == 0 or rules.check_win_condition(position, array_of_state[1]) :
#                 return self.pawns_evaluation(position)  # retourne l'évaluation de la position
#         else : 
#             if depth == 0 :
#                 return self.pawns_evaluation(position)  # retourne l'évaluation de la position
    
    
#         if maximizingPlayer : # Max Evaluation
#             maxEval = -math.inf

#             arrayOfNextStates = self.return_all_possible_move_for_a_player(position, self.get_id())

#             array_of_child = self.create_child(position, self.get_id(), arrayOfNextStates)

#             for i, child in enumerate(array_of_child):
#                 eval = self.min_max_with_alpha_betaV2(child, depth - 1, alpha, beta, False, arrayOfNextStates[i])
#                 maxEval = max(maxEval, eval)
#                 alpha = max(alpha, eval)
#                 if beta <= alpha :
#                     break
#             return maxEval
    
#         else : # Min Evaluation
#             minEval = math.inf

#             # comment tu fais pour récupérer l'id de player2 en début de partie quand il a pas joué ?
#             # Je vais en avoir besoin pour prédir ces mouvement ?

#             all_id_in_gameboard = position.get_all_id_in_gameboard()
#             player2_id = 100

#             if np.size(all_id_in_gameboard) > 1 :
                
#                 player2_id = 0
                
#                 index = np.where(all_id_in_gameboard != self.get_id())
#                 player2_id = all_id_in_gameboard[index][0]
    
#             arrayOfNextStates = self.return_all_possible_move_for_a_player(position, player2_id)

#             array_of_child = self.create_child(position, player2_id, arrayOfNextStates)


#             for i, child in enumerate(array_of_child):
#                 eval = self.min_max_with_alpha_betaV2(child, depth - 1, alpha, beta, True, arrayOfNextStates[i])
#                 minEval = min(minEval, eval)
#                 beta = min(beta, eval)
#                 if beta <= alpha :
#                     break

#             return minEval


#     # def min_max_with_alpha_betaV3(self, position, depth, alpha, beta, maximizingPlayer) :
    
#     #     # POINT D'AMELIORATION !!!!!!!! :
#     #     # Faire en sorte de trouver un autre moyen de vérifier si une partie est finie pour éviter de passer par cette fonction à chaque fois
#     #     print(position.get_copy_of_gameBoard())
#     #     eval_position = self.pawns_evaluationV2(position) 


#     #     # POINT D'AMELIORATION !!!!!!!! :
#     #     # Refaire ma fonction eval en mieux qui prendra 2 fois moins de temps

#     #     if depth == 0 or eval_position <= -95_000 or eval_position >= 95_000 :
#     #         return eval_position # retourne l'évaluation de la position
    
    
#     #     if maximizingPlayer : # Max Evaluation
#     #         maxEval = -math.inf

#     #         arrayOfNextStates = self.return_all_possible_move_for_a_player(position, self.get_id())

#     #         array_of_child = self.create_child(position, self.get_id(), arrayOfNextStates)

#     #         for child in array_of_child :
#     #             eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, False)
#     #             maxEval = max(maxEval, eval)
#     #             alpha = max(alpha, eval)
#     #             if beta <= alpha :
#     #                 break
#     #         return maxEval
    
#     #     else : # Min Evaluation
#     #         minEval = math.inf

#     #         # comment tu fais pour récupérer l'id de player2 en début de partie quand il a pas joué ?
#     #         # Je vais en avoir besoin pour prédir ces mouvement ?

#     #         all_id_in_gameboard = position.get_all_id_in_gameboard()
#     #         player2_id = 100

#     #         if np.size(all_id_in_gameboard) > 1 :
                
#     #             player2_id = 0
                
#     #             index = np.where(all_id_in_gameboard != self.get_id())
#     #             player2_id = all_id_in_gameboard[index][0]
    
#     #         arrayOfNextStates = self.return_all_possible_move_for_a_player(position, player2_id)

#     #         array_of_child = self.create_child(position, player2_id, arrayOfNextStates)

#     #         for child in array_of_child :
#     #             eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, True)
#     #             minEval = min(minEval, eval)
#     #             beta = min(beta, eval)
#     #             if beta <= alpha :
#     #                 break

#     #         return minEval



        
#     # def min_max_with_alpha_betaV4(self, position, depth, alpha, beta, maximizingPlayer) :
    
#     #     # POINT D'AMELIORATION !!!!!!!! :
#     #     # Faire en sorte de trouver un autre moyen de vérifier si une partie est finie pour éviter de passer par cette fonction à chaque fois
#     #     print(position.get_copy_of_gameBoard())
#     #     eval_position = self.pawns_evaluationV3(position) 


#     #     # POINT D'AMELIORATION !!!!!!!! :
#     #     # Refaire ma fonction eval en mieux qui prendra 2 fois moins de temps

#     #     if depth == 0 or eval_position <= -95_000 or eval_position >= 95_000 :
#     #         return eval_position # retourne l'évaluation de la position
    
    
#     #     if maximizingPlayer : # Max Evaluation
#     #         maxEval = -math.inf

#     #         arrayOfNextStates = self.return_all_possible_move_for_a_player(position, self.get_id())

#     #         array_of_child = self.create_child(position, self.get_id(), arrayOfNextStates)

#     #         for child in array_of_child :
#     #             eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, False)
#     #             maxEval = max(maxEval, eval)
#     #             alpha = max(alpha, eval)
#     #             if beta <= alpha :
#     #                 break
#     #         return maxEval
    
#     #     else : # Min Evaluation
#     #         minEval = math.inf

#     #         # comment tu fais pour récupérer l'id de player2 en début de partie quand il a pas joué ?
#     #         # Je vais en avoir besoin pour prédir ces mouvement ?

#     #         all_id_in_gameboard = position.get_all_id_in_gameboard()
#     #         player2_id = 100

#     #         if np.size(all_id_in_gameboard) > 1 :
                
#     #             player2_id = 0
                
#     #             index = np.where(all_id_in_gameboard != self.get_id())
#     #             player2_id = all_id_in_gameboard[index][0]
    
#     #         arrayOfNextStates = self.return_all_possible_move_for_a_player(position, player2_id)

#     #         array_of_child = self.create_child(position, player2_id, arrayOfNextStates)

#     #         for child in array_of_child :
#     #             eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, True)
#     #             minEval = min(minEval, eval)
#     #             beta = min(beta, eval)
#     #             if beta <= alpha :
#     #                 break

#     #         return minEval






#     # def min_max_with_alpha_betaV5(self, position, depth, alpha, beta, maximizingPlayer, array_of_state=None) :


#     #     # POINT D'AMELIORATION !!!!!!!! :
#     #     # Faire en sorte de trouver un autre moyen de vérifier si une partie est finie pour éviter de passer par cette fonction à chaque fois
#     #     # print(position.get_copy_of_gameBoard())


#     #     # POINT D'AMELIORATION !!!!!!!! :
#     #     # Refaire ma fonction eval en mieux qui prendra 2 fois moins de temps
#     #     if array_of_state is not None :
#     #         # print(array_of_state)
#     #         # print(array_of_state[1])
#     #         if depth == 0 or rules.check_win_condition(position, array_of_state[1]) :
#     #             return self.pawns_evaluationV3(position)  # retourne l'évaluation de la position
#     #     else : 
#     #         if depth == 0 :
#     #             return self.pawns_evaluationV3(position)  # retourne l'évaluation de la position
    
    
#     #     if maximizingPlayer : # Max Evaluation
#     #         maxEval = -math.inf

#     #         arrayOfNextStates = self.return_all_possible_move_for_a_player(position, self.get_id())

#     #         array_of_child = self.create_child(position, self.get_id(), arrayOfNextStates)

#     #         for i, child in enumerate(array_of_child):
#     #             eval = self.min_max_with_alpha_betaV2(child, depth - 1, alpha, beta, False, arrayOfNextStates[i])
#     #             maxEval = max(maxEval, eval)
#     #             alpha = max(alpha, eval)
#     #             if beta <= alpha :
#     #                 break
#     #         return maxEval
    
#     #     else : # Min Evaluation
#     #         minEval = math.inf

#     #         # comment tu fais pour récupérer l'id de player2 en début de partie quand il a pas joué ?
#     #         # Je vais en avoir besoin pour prédir ces mouvement ?

#     #         all_id_in_gameboard = position.get_all_id_in_gameboard()
#     #         player2_id = 100

#     #         if np.size(all_id_in_gameboard) > 1 :
                
#     #             player2_id = 0
                
#     #             index = np.where(all_id_in_gameboard != self.get_id())
#     #             player2_id = all_id_in_gameboard[index][0]
    
#     #         arrayOfNextStates = self.return_all_possible_move_for_a_player(position, player2_id)

#     #         array_of_child = self.create_child(position, player2_id, arrayOfNextStates)


#     #         for i, child in enumerate(array_of_child):
#     #             eval = self.min_max_with_alpha_betaV2(child, depth - 1, alpha, beta, True, arrayOfNextStates[i])
#     #             minEval = min(minEval, eval)
#     #             beta = min(beta, eval)
#     #             if beta <= alpha :
#     #                 break

#     #         return minEval

# ###

class Min_max(Ai): 
    def __init__(self):
        super().__init__()

        self.index = 0

        self.__name = "Min_max" 



    def get_name(self): 
        return self.__name


    def _next_state_place_pawn(self, gameboard : GameBoard) : 
        self.pawns_evaluation(gameboard)

    def _next_state_move_pawn(self, gameboard : GameBoard) : 
        self.pawns_evaluation(gameboard)
    


    # Essayer de trier les move qui ont le plus de chance d'être les meilleurs en premier pour alpha_beta car ça permettra de skip tous les moins bons 
    # depth = profondeur de l'arbre
    # position = position actuelle dans la partie / en gros le gameboard
    # maximizingPlayer = boolean pour savoir quel joueur joue

    # alpha = Chaque noeud MAX modifie l'alpha valeur, qui est la valeur de son meilleur successeur trouvé jusqu'à présent.
    # On initialise alpha à -inf

    # beta = Chaque noeud MIN modifie la beta valeur, qui est la valeur de son pire successeur trouvé jusqu'à présent.
    # On initialise beta à +inf


    # each child of position = gameboard enfant ayant un move d'avance
    # Faire une fonction qui envoie tous les enfant ? réutiliser la fonction self.next_state_for_a_pawn(gameboard, pawn) de AI

    # Réfléchir à comment garder la trace du chemin à parcourir pour arriver à la meilleur position
    # - Faire une autre paramètre ? un tableau contenant tous les déplacement de pions pour y arriver 
    # - Faire un paramètre qui garde le score de position pour vérifier si la position est game over ? 

    # Comment vérigame over in position ?

    # !!!!!!!!!!!!!!!! position doit être un objet de type gameboard pour pouvoir utiliser la fonction pawns_evaluation !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

    def min_max_with_alpha_beta(self, position, depth, alpha, beta, maximizingPlayer) :

        self.index +=1 
        print(f"index : {self.index}")
        # POINT D'AMELIORATION !!!!!!!! :
        # Faire en sorte de trouver un autre moyen de vérifier si une partie est finie pour éviter de passer par cette fonction à chaque fois
        print(position.get_copy_of_gameBoard())
        eval_position = self.pawns_evaluation(position) 


        # POINT D'AMELIORATION !!!!!!!! :
        # Refaire ma fonction eval en mieux qui prendra 2 fois moins de temps

        if depth == 0 or eval_position <= -95_000 or eval_position >= 95_000 :
            return eval_position # retourne l'évaluation de la position
    
    
        if maximizingPlayer : # Max Evaluation
            maxEval = -math.inf

            arrayOfNextStates = self.return_all_possible_move_for_a_player(position, self.get_id())

            array_of_child = self.create_child(position, self.get_id(), arrayOfNextStates)

            for child in array_of_child :
                eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, False)
                maxEval = max(maxEval, eval)
                alpha = max(alpha, eval)
                if beta <= alpha :
                    break
            return maxEval
    
        else : # Min Evaluation
            minEval = math.inf

            # comment tu fais pour récupérer l'id de player2 en début de partie quand il a pas joué ?
            # Je vais en avoir besoin pour prédir ces mouvement ?

            all_id_in_gameboard = position.get_all_id_in_gameboard()
            player2_id = 100

            if np.size(all_id_in_gameboard) > 1 :
                
                player2_id = 0
                
                index = np.where(all_id_in_gameboard != self.get_id())
                player2_id = all_id_in_gameboard[index][0]
    
            arrayOfNextStates = self.return_all_possible_move_for_a_player(position, player2_id)

            array_of_child = self.create_child(position, player2_id, arrayOfNextStates)

            for child in array_of_child :
                eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, True)
                minEval = min(minEval, eval)
                beta = min(beta, eval)
                if beta <= alpha :
                    break

            return minEval


# # Pour trouver l'id de player2 avec gameboard


 
    def return_all_possible_move_for_a_player(self, gameboard : GameBoard, player_id) :
        arrayOfNextStates = np.empty((0,2), dtype='int16')

        for location_of_a_pawn in gameboard.get_location_of_all_pawns_of_a_player(player_id) :
            for state in self.next_state_for_a_pawn(gameboard, location_of_a_pawn):
                arrayOfNextStates = np.append(arrayOfNextStates, [state], axis=0)

        return arrayOfNextStates

#     # Créer d'autres gameboards ayant les déplacement de arrayOfNextStates à partir du gameboard de base
    def create_child(self, base_gameboard : GameBoard, player_id, arrayOfNextStates) :

        array_of_gameboard = []

        
        for state in arrayOfNextStates :

            from_element = state[0]
            to_element = state[1]

            child_gameboard = GameBoard()
            copy_base_gameboard = base_gameboard.get_copy_of_gameBoard()

            child_gameboard.set_all_gameBoard(copy_base_gameboard)

            child_gameboard.set_element_in_gameboard(from_element, 0)
            child_gameboard.set_element_in_gameboard(to_element, player_id)

            array_of_gameboard.append(child_gameboard)

        return array_of_gameboard










# initial call

# minimax(currentPosition, 1, -math.inf, math.inf, true)

# minimax(currentPosition, 3, -math.inf, math.inf, true)


