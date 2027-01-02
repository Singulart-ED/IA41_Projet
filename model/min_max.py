import numpy as np
import math
import copy

from model.ai import Ai
from model.game_board import GameBoard
from model.rules import Rules


rules = Rules()




class Min_max(Ai): 
    def __init__(self):
        super().__init__()

        self.index = 0

        self.__name = "Min_max" 



    def get_name(self): 
        return self.__name


    def _next_state_place_pawn(self, gameboard : GameBoard) : 

        opponent_id = self._get_opponent_id(gameboard);

        action = self.min_max_with_alpha_beta(gameboard, rules, opponent_id, depth=3)

        if isinstance(action, int) :
            # Phase de placement
            return action

        else:
            # Aucun coup disponible
            print("L'IA ne possède aucun coup possible.")


    def _next_state_move_pawn(self, gameboard : GameBoard) : 

        opponent_id = self._get_opponent_id(gameboard);

        action = self.min_max_with_alpha_beta(gameboard, rules, opponent_id, depth=3)

        if isinstance(action, tuple) :
            # Phase de déplacement
            from_element, to_element = action
            # Vérifier si c'est la bonne structure attendue
            return action

        else:
            # Aucun coup disponible
            print("L'IA ne possède aucun coup possible.")


    def _get_opponent_id(self, gameboard : GameBoard) : 

        player1_id = self.get_id()

        all_id_in_gameboard = gameboard.get_all_id_in_gameboard()

        player2_id = 99

        if np.size(all_id_in_gameboard) > 1 :
            
            player2_id = 0
            index = np.where(all_id_in_gameboard != player1_id)
            player2_id = all_id_in_gameboard[index][0]

        return player2_id

# action = ai.min_max_with_alpha_beta(gameboard, rules, opponent_id, depth=3)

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
    


#     # Essayer de trier les move qui ont le plus de chance d'être les meilleurs en premier pour alpha_beta car ça permettra de skip tous les moins bons 
#     # depth = profondeur de l'arbre
#     # position = position actuelle dans la partie / en gros le gameboard
#     # maximizingPlayer = boolean pour savoir quel joueur joue

#     # alpha = Chaque noeud MAX modifie l'alpha valeur, qui est la valeur de son meilleur successeur trouvé jusqu'à présent.
#     # On initialise alpha à -inf

#     # beta = Chaque noeud MIN modifie la beta valeur, qui est la valeur de son pire successeur trouvé jusqu'à présent.
#     # On initialise beta à +inf


#     # each child of position = gameboard enfant ayant un move d'avance
#     # Faire une fonction qui envoie tous les enfant ? réutiliser la fonction self.next_state_for_a_pawn(gameboard, pawn) de AI

#     # Réfléchir à comment garder la trace du chemin à parcourir pour arriver à la meilleur position
#     # - Faire une autre paramètre ? un tableau contenant tous les déplacement de pions pour y arriver 
#     # - Faire un paramètre qui garde le score de position pour vérifier si la position est game over ? 

#     # Comment vérigame over in position ?

#     # !!!!!!!!!!!!!!!! position doit être un objet de type gameboard pour pouvoir utiliser la fonction pawns_evaluation !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

#     def min_max_with_alpha_beta(self, position, depth, alpha, beta, maximizingPlayer) :

#         self.index +=1 
#         print(f"index : {self.index}")
#         # POINT D'AMELIORATION !!!!!!!! :
#         # Faire en sorte de trouver un autre moyen de vérifier si une partie est finie pour éviter de passer par cette fonction à chaque fois
#         print(position.get_copy_of_gameBoard())
#         eval_position = self.pawns_evaluation(position) 


#         # POINT D'AMELIORATION !!!!!!!! :
#         # Refaire ma fonction eval en mieux qui prendra 2 fois moins de temps

#         if depth == 0 or eval_position <= -95_000 or eval_position >= 95_000 :
#             return eval_position # retourne l'évaluation de la position
    
    
#         if maximizingPlayer : # Max Evaluation
#             maxEval = -math.inf

#             arrayOfNextStates = self.return_all_possible_move_for_a_player(position, self.get_id())

#             array_of_child = self.create_child(position, self.get_id(), arrayOfNextStates)

#             for i, child in enumerate(array_of_child):
#             # for child in array_of_child :
#                 eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, False)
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
#                 eval = self.min_max_with_alpha_beta(child, depth - 1, alpha, beta, True)
#                 minEval = min(minEval, eval)
#                 beta = min(beta, eval)
#                 if beta <= alpha :
#                     break

#             return minEval



#     # Différencier la parite placement des pions de la partie déplacement
#     # Faire 2 fonctions séparées 


 
#     def return_all_possible_move_for_a_player(self, gameboard : GameBoard, player_id) :
#         arrayOfNextStates = np.empty((0,2), dtype='int16')

#         for location_of_a_pawn in gameboard.get_location_of_all_pawns_of_a_player(player_id) :
#             for state in self.next_state_for_a_pawn(gameboard, location_of_a_pawn):
#                 arrayOfNextStates = np.append(arrayOfNextStates, [state], axis=0)

#         return arrayOfNextStates


#     def return_all_possible_placement_for_a_player(self, gameboard : GameBoard, player_id) :
#         arrayOfNextStates = np.empty((0), dtype='int16')

#         for location_of_a_pawn in gameboard.get_location_of_all_pawns_of_a_player(player_id) :
#             for state in self.next_state_for_a_pawn(gameboard, location_of_a_pawn):
#                 arrayOfNextStates = np.append(arrayOfNextStates, [state], axis=0)

#         return arrayOfNextStates



# #     # Créer d'autres gameboards ayant les déplacement de arrayOfNextStates à partir du gameboard de base
#     def create_child(self, base_gameboard : GameBoard, player1_id, player2_id) :

#         arrayOfNextStates = self.return_all_possible_move_for_a_player(base_gameboard, player1_id)

#         array_of_gameboard = []
  

#         for state in arrayOfNextStates :

#             from_element = state[0]
#             to_element = state[1]

#             child_gameboard = GameBoard()
#             copy_base_gameboard = base_gameboard.get_copy_of_gameBoard()

#             child_gameboard.set_all_gameBoard(copy_base_gameboard)

#             child_gameboard.set_element_in_gameboard(from_element, 0)
#             child_gameboard.set_element_in_gameboard(to_element, player_id)

#             array_of_gameboard.append(child_gameboard)

#         return array_of_gameboard






    MAX_PAWNS_PER_PLAYER = 4
    TOTAL_PAWNS = 8

    WIN_THRESHOLD = 95_000
    WIN_SCORE = 100_000

    def min_max_with_alpha_beta(self, position: GameBoard, rules: Rules, opponent_id, depth):
        """
        Retourne le meilleur coup à jouer pour l'IA.

        Phase de placement : retourne un int (case à occuper).
        Phase de déplacement : retourne un tuple (case_depart, case_arrivee).
        """

        # print(position)
        # print(opponent_id)
        # print(depth)

        ai_id = self.get_id()

        if ai_id == opponent_id:
            raise ValueError("L'identifiant de l'adversaire est incorrect.")

        if depth < 1:
            raise ValueError("La profondeur doit être supérieure ou égale à 1.")

        score, best_action = self._minimax(position=position, rules=rules, depth=depth, alpha=-math.inf, beta=math.inf, current_player_id=ai_id, 
        ai_id=ai_id, opponent_id=opponent_id)

        print(score)

        return best_action


    def _minimax(self, position: GameBoard, rules: Rules, depth, alpha, beta, current_player_id, ai_id, opponent_id):
        """
        Fonction récursive Minimax avec élagage alpha-bêta.

        Retourne :
            (score, action)

        L'action correspond au meilleur coup du joueur qui joue
        à ce niveau de l'arbre.
        """

        # Évaluation de la position actuelle
        eval_position = self.pawns_evaluation(position, opponent_id)

        # Vérification des conditions d'arrêt
        if depth == 0:
            return eval_position, None

        if eval_position >= self.WIN_THRESHOLD:
            return eval_position, None

        if eval_position <= -self.WIN_THRESHOLD:
            return eval_position, None

        # Déterminer si c'est à l'IA ou à l'adversaire de jouer
        maximizing_player = current_player_id == ai_id

        # Générer tous les coups possibles pour le joueur actuel
        children = self.create_children(position, current_player_id, opponent_id, ai_id, rules)

        # Aucun coup possible
        if not children:
            if maximizing_player:
                return -self.WIN_SCORE, None
            else:
                return self.WIN_SCORE, None

        # Prochain joueur
        next_player_id = opponent_id if maximizing_player else ai_id

        # -----------------------------------------------
        # MAX : l'IA cherche à maximiser le score
        # -----------------------------------------------

        if maximizing_player:

            max_eval = -math.inf
            best_action = None

            for action, child in children:

                eval_child, _ = self._minimax(position=child, rules=rules, depth=depth - 1, alpha=alpha, beta=beta, current_player_id=next_player_id,
                    ai_id=ai_id, opponent_id=opponent_id)

                if eval_child > max_eval:
                    max_eval = eval_child
                    best_action = action

                alpha = max(alpha, max_eval)

                # Élagage alpha-bêta
                if alpha >= beta:
                    break

            return max_eval, best_action

        # -----------------------------------------------
        # MIN : l'adversaire cherche à minimiser le score
        # -----------------------------------------------

        else:

            min_eval = math.inf
            best_action = None

            for action, child in children:

                # Peut être un problème ici ?
                eval_child, _ = self._minimax(position=child, rules=rules, depth=depth - 1, alpha=alpha, beta=beta, current_player_id=next_player_id,
                    ai_id=ai_id, opponent_id=opponent_id)
                
                if eval_child < min_eval:
                    min_eval = eval_child
                    best_action = action

                beta = min(beta, min_eval)

                # Élagage alpha-bêta
                if alpha >= beta:
                    break

            return min_eval, best_action


    def create_children(self, base_gameboard: GameBoard, player_id, opponent_id, ai_id, rules: Rules):

        children = []

        # Nombre total de pions présents sur le plateau
        total_pawns = (base_gameboard.get_number_of_pawns_of_a_player(ai_id)
            + base_gameboard.get_number_of_pawns_of_a_player(opponent_id))

        # ==============================================
        # PHASE 1 : PLACEMENT DES PIONS
        # ==============================================

        if total_pawns < self.TOTAL_PAWNS:

            # Un joueur ne peut pas placer plus de 4 pions
            if base_gameboard.get_number_of_pawns_of_a_player(player_id) >= self.MAX_PAWNS_PER_PLAYER:
                return children

            # Essayer toutes les cases vides
            for element in base_gameboard.get_all_empty_location():

                element = int(element)

                # Créer une copie indépendante du plateau
                child_gameboard = copy.deepcopy(base_gameboard)

                # Placer le pion du joueur
                child_gameboard.set_element_in_gameboard(element, player_id)

                # L'action est simplement le numéro de la case
                action = element

                children.append((action, child_gameboard))

        # ==============================================
        # PHASE 2 : DÉPLACEMENT DES PIONS
        # ==============================================

        else:

            # Récupérer toutes les positions des pions du joueur
            pawns_locations = base_gameboard.get_location_of_all_pawns_of_a_player(player_id)

            for from_element in pawns_locations:

                from_element = int(from_element)

                # Récupérer tous les déplacements possibles pour ce pion
                possible_moves = self.next_state_for_a_pawn(base_gameboard, from_element)

                for state in possible_moves:

                    from_element_move = int(state[0])
                    to_element = int(state[1])

                    # Vérifier que le déplacement est autorisé
                    if not rules.authorize_move_pawn(base_gameboard, from_element_move, to_element, player_id) :
                        continue

                    # Créer une copie indépendante du plateau
                    child_gameboard = copy.deepcopy(base_gameboard)

                    # Retirer le pion de son ancienne position
                    child_gameboard.set_element_in_gameboard(from_element_move, 0)

                    # Placer le pion à sa nouvelle position
                    child_gameboard.set_element_in_gameboard(to_element, player_id)

                    # L'action contient le départ et l'arrivée
                    action = (from_element_move, to_element)

                    children.append((action, child_gameboard))

        return children






# initial call

# minimax(currentPosition, 1, -math.inf, math.inf, true)

# minimax(currentPosition, 3, -math.inf, math.inf, true)


