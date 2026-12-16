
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