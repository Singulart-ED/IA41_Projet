import numpy as np
import time

########################################################################
########################################################################
########################################################################

# Partie test 


# Pour Calculer le temps d'itération
# average_time = 0
# for _ in range(repeats):
# 	start_time = time.perf_counter() #Timer Debut

# 	for x in arr:
# 		for y in x:
# 			print("I")

# 	end_time = time.perf_counter() ##Timer Fin    
# 	average_time += end_time - start_time

# print(f"Temps total : {average_time:.6f} secondes")



# arr = np.array([0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]) # Temps total : 0.007072 secondes Un tableau normal est environ 2 fois plus rapide.
        # for x in arr:
        #     print("I")


# Création du plateau vide
# gameBoard = np.array([[0, 0, 0, 0, 0], 
#                 [0, 0, 0, 0, 0], 
#                 [0, 0, 0, 0, 0], 
#                 [0, 0, 0, 0, 0], 
#                 [0, 0, 0, 0, 0]]) # Temps total : 0.016867 secondes



# Pour tester de remplir le plateau
# for x in range(25):
# 	y = x + 1
# 	game.place_pawns(y)
# 	game.show_board()



		# # liste des points à check 
		# self.gameBoard[x][y+1] # à droite 
		# self.gameBoard[x][y-1] # à gauche
		# self.gameBoard[x+1][y] # en haut 
		# self.gameBoard[x-1][y] # en bas
		# self.gameBoard[x+1][y+1] # en haut à droite 
		# self.gameBoard[x+1][y-1] # en haut à gauche 
		# self.gameBoard[x-1][y+1] # en bas à droite 
		# self.gameBoard[x-1][y-1] # en bas à gauche 



# # Pour une diagonale 
# # Si x ou y == 0 ou 4 on stop
# x+1 y-1
# x-1 y+1
# # Pour l'autre diagonale
# # Si x ou y == 0 ou 4 on stop
# x+1 y+1
# x-1 y-1


# def join_game(self, player) :
# 	if self.number_of_players < self.max_number_of_players :
# 		if self.player1 is None :
# 			self.player1 = player
# 			self.number_of_players+=1
# 		else :
# 			self.player2 = player
# 			self.number_of_players+=1
# 	else :
# 		print("Nombre de joueur max atteint")




		# 	(self.gameBoard[x][y+1] == 0 and 0 <= x <= 4 and 0 <= y+1 <= 4) or # à droite 
		# 	(self.gameBoard[x][y-1] == 0 and 0 <= x <= 4 and 0 <= y-1 <= 4) or # à gauche
		# 	(self.gameBoard[x+1][y] == 0 and 0 <= x+1 <= 4 and 0 <= y <= 4) or # en haut 
		# 	(self.gameBoard[x-1][y] == 0 and 0 <= x-1 <= 4 and 0 <= y <= 4) or # en bas
		# 	(self.gameBoard[x+1][y+1] == 0 and 0 <= x+1 <= 4 and 0 <= y+1 <= 4) or # en haut à droite 
		# 	(self.gameBoard[x+1][y-1] == 0 and 0 <= x+1 <= 4 and 0 <= y-1 <= 4) or # en haut à gauche 
		# 	(self.gameBoard[x-1][y+1] == 0 and 0 <= x-1 <= 4 and 0 <= y+1 <= 4) or # en bas à droite
		# 	(self.gameBoard[x-1][y-1] == 0 and 0 <= x-1 <= 4 and 0 <= y-1 <= 4) # en bas à gauche 
		# ) :

# Partie test 

########################################################################
########################################################################
########################################################################


class Game:
	def __init__(self):
		self.max_number_of_pawns = 8
		self.actual_number_of_pawns = 0
		self.player1 = AI() # AI() ou Player()
		self.player1_color = "black"
		self.player1_number_of_pawns_placed = 0
		self.player2 = AI()
		self.player2_color = "red"
		self.player2_number_of_pawns_placed = 0
		self.max_number_of_pawns_per_player = 4
		self.move = 0
		self.gameBoard = np.array([[0, 0, 0, 0, 0], 
                [0, 0, 0, 0, 0], 
                [0, 0, 0, 0, 0], 
                [0, 0, 0, 0, 0], 
                [0, 0, 0, 0, 0]])


	def start(self) :

		print("La partie commence !!")

		print(isinstance(self.player1, AI))
		print(isinstance(self.player2, AI))
		
		last_move = 0

		# Place les 4 pions de chaque joueur

		while self.actual_number_of_pawns != 8 :
		
			self.move+=1
			print(f"Move : {self.move}")
			
			self.show_board()
			# Joueur 1
			print("Joueur 1")

			if isinstance(self.player1, AI) :
				emplacement = int(self.next_state_british_museum(self.player1.id))
				self.player1.place_pawns(emplacement)
				self.actual_number_of_pawns+=1
				last_move = emplacement

			else :
				while True :
					emplacement = self.ask_player_emplacement()

					if self.check_if_empty(emplacement) :
						self.player1.place_pawns(emplacement)
						self.actual_number_of_pawns+=1
						last_move = emplacement
						break

			self.show_board()


			if self.actual_number_of_pawns >= 7 :
				if self.check_win_condition(last_move) is True :
					print("Joueur 1")
					print("GAGNÉ !!!!!!!!!!!!!")
					return True

			self.move+=1
			print(f"Move : {self.move}")


			self.show_board()
			# Joueur 2
			print("Joueur 2")

			if isinstance(self.player2, AI) :
				emplacement = int(self.next_state_british_museum(self.player2.id))
				self.player2.place_pawns(emplacement)
				self.actual_number_of_pawns+=1
				last_move = emplacement
			else : 
				while True :
					emplacement = self.ask_player_emplacement()

					if self.check_if_empty(emplacement) :
						self.player2.place_pawns(emplacement)
						self.actual_number_of_pawns+=1
						last_move = emplacement
						break

			self.show_board()

			if self.actual_number_of_pawns >= 7 :
				if self.check_win_condition(last_move) is True :
					print("Joueur 2")
					print("GAGNÉ !!!!!!!!!!!!!")
					return True



		# Une fois que les 8 pions ont été placés

		# Mettre  Pour les IA les checks pour vérifier que leurs mouves sont valides !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

		while True :

			self.move+=1
			print(f"Move : {self.move}")

			from_element = 0
			to_element = 0


			self.show_board()
			# Joueur 1
			print("Joueur 1")

			if isinstance(self.player1, AI) :
				emplacement = self.next_state_british_museum(self.player1.id)
				print(emplacement)
				print(emplacement[0])
				print(emplacement[1])

				from_element = int(emplacement[0])
				to_element = int(emplacement[1])

				print(f"From : {from_element}, To : {to_element}")
			
				last_move = to_element

			else :
				while True :
					print("From")

					from_element = self.ask_player_emplacement()

					if self.check_own_pawn(from_element, self.player1.id) and self.check_if_pawn_can_move(from_element) :
						break
				
				while True :
					print("Joueur 1")
					print("To")

					to_element = self.ask_player_emplacement()

					if self.check_if_empty(to_element) and self.check_if_move_is_valid(from_element, to_element) :
						last_move = to_element
						break

			self.player1.move_pawns(from_element,to_element)

			if self.check_win_condition(last_move) is True :
				print(f"Move : {self.move}")
				self.show_board()
				print("Joueur 1")
				print("GAGNÉ !!!!!!!!!!!!!")
				return True


			

			self.move+=1
			print(f"Move : {self.move}")

			from_element = 0
			to_element = 0

			self.show_board()
			# Joueur 1
			print("Joueur 2")

			if isinstance(self.player2, AI) :
				emplacement = self.next_state_british_museum(self.player2.id)
				print(emplacement)
				print(emplacement[0])
				print(emplacement[1])

				from_element = int(emplacement[0])
				to_element = int(emplacement[1])

				print(f"From : {from_element}, To : {to_element}")
			
				last_move = to_element

			else :
				while True :
					print("From")

					from_element = self.ask_player_emplacement()

					if self.check_own_pawn(from_element, self.player2.id) and self.check_if_pawn_can_move(from_element) :
						break
				
				while True :
					print("Joueur 2")
					print("To")

					to_element = self.ask_player_emplacement()

					if self.check_if_empty(to_element) and self.check_if_move_is_valid(from_element, to_element) :
						last_move = to_element
						break

			self.player2.move_pawns(from_element,to_element)


			if self.check_win_condition(last_move) is True :
				print(f"Move : {self.move}")
				self.show_board()
				print("Joueur 2")
				print("GAGNÉ !!!!!!!!!!!!!")
				return True




	def check_if_pawn_can_move(self,element) :

		x,y = self.element_to_coordinates(element)

		if 0 <= x <= 4 and 0 <= y+1 <= 4 :
			if (self.gameBoard[x][y+1] == 0) :
				# print(x, y+1)
				return True
		
		if 0 <= x <= 4 and 0 <= y-1 <= 4 :
			if (self.gameBoard[x][y-1] == 0) :
				# print(x, y-1)
				return True

		if 0 <= x+1 <= 4 and 0 <= y <= 4 :
			if (self.gameBoard[x+1][y] == 0) :
				# print(x+1, y)
				return True

		if 0 <= x-1 <= 4 and 0 <= y <= 4 :
			if (self.gameBoard[x-1][y] == 0) :
				# print(x-1, y)
				return True

		if 0 <= x+1 <= 4 and 0 <= y+1 <= 4 :
			if (self.gameBoard[x+1][y+1] == 0) :
				# print(x+1, y+1)
				return True
			
		if 0 <= x+1 <= 4 and 0 <= y-1 <= 4 :
			if (self.gameBoard[x+1][y-1] == 0) :
				# print(x+1, y-1)
				return True
		
		if 0 <= x-1 <= 4 and 0 <= y+1 <= 4 :
			if (self.gameBoard[x-1][y+1] == 0) :
				# print(x-1, y+1)
				return True
		
		if 0 <= x-1 <= 4 and 0 <= y-1 <= 4 :
			if (self.gameBoard[x-1][y-1] == 0) :
				# print(x-1, y-1)
				return True

		print("Pion non déplaçable")
		return False

	def check_own_pawn(self,element,id) :
		x,y = self.element_to_coordinates(element)
		if self.gameBoard[x][y] == id :
			return True
		else :
			return False

	def ask_player_emplacement(self) :
		while True:
			userInput = input('Entrez une case entre 1 et 25 : ')
			try:
				value = int(userInput)
				if self.check_if_element_is_valid(value) :
					break
			except ValueError:
				print("Case non valide")
		return value


	def element_to_coordinates(self, element) :
		match element:
			case 1 :
				return 0,0
			case 2 :
				return 0,1
			case 3 :
				return 0,2
			case 4 :
				return 0,3
			case 5 :
				return 0,4
			case 6 :
				return 1,0
			case 7 :
				return 1,1
			case 8 :
				return 1,2
			case 9 :
				return 1,3
			case 10 :
				return 1,4
			case 11 :
				return 2,0
			case 12 :
				return 2,1
			case 13 :
				return 2,2
			case 14 :
				return 2,3
			case 15 :
				return 2,4
			case 16 :
				return 3,0
			case 17 :
				return 3,1
			case 18 :
				return 3,2
			case 19 :
				return 3,3
			case 20 :
				return 3,4
			case 21 :
				return 4,0
			case 22 :
				return 4,1
			case 23 :
				return 4,2
			case 24 :
				return 4,3
			case 25 :
				return 4,4

	
	def coordinates_to_element(self, element) :
		match element:
			case (0,0) :
				return 1
			case (0,1) :
				return 2 
			case (0,2):
				return 3
			case (0, 3):
				return 4
			case (0, 4):
				return 5
			case (1, 0):
				return 6
			case (1, 1):
				return 7
			case (1, 2):
				return 8
			case (1, 3):
				return 9
			case (1, 4):
				return 10
			case (2, 0):
				return 11
			case (2, 1):
				return 12
			case (2, 2):
				return 13
			case (2, 3):
				return 14
			case (2, 4):
				return 15
			case (3, 0):
				return 16
			case (3, 1):
				return 17
			case (3, 2):
				return 18
			case (3, 3):
				return 19
			case (3, 4):
				return 20
			case (4, 0):
				return 21
			case (4, 1):
				return 22
			case (4, 2):
				return 23
			case (4, 3):
				return 24
			case (4, 4):
				return 25

		
	def show_board(self):
		print("------------")
		for rows in self.gameBoard:
			print(rows)
		print("------------")

	def place_pawns(self, element, id):
		if self.player1.id == id or self.player2.id == id :
			if self.check_if_element_is_valid(element) :
				if self.actual_number_of_pawns < self.max_number_of_pawns :
					if self.check_if_empty(element) :
						if self.player1.id == id and self.player1_number_of_pawns_placed < self.max_number_of_pawns_per_player :
							x,y = self.element_to_coordinates(element)
							self.gameBoard[x][y] = id
							self.player1_number_of_pawns_placed+=1

						if self.player2.id == id and self.player2_number_of_pawns_placed < self.max_number_of_pawns_per_player :
							x,y = self.element_to_coordinates(element)
							self.gameBoard[x][y] = id
							self.player2_number_of_pawns_placed+=1
					else :
						print("Un pion est déjà sur cette case")
				else :
					print("Nombre de pions max atteint")
		else :
			print("Joueur non valide")

	def check_if_empty(self, element):
		x,y = self.element_to_coordinates(element)
		if self.gameBoard[x][y] == 0 :
			return True
		else :
			return False

	def check_if_element_is_valid(self, element) :
		if isinstance(element, int):
			if (element >= 1 and element <= 25 and element ):
				return True
			else:
				print("Element non valide, element entre 1 et 25")
				return False
		else:
			print("Element non valide, element doit être de type int")
			return False

	def move_pawns(self, from_element, to_element, id):
		if self.check_if_element_is_valid(from_element) and self.check_if_element_is_valid(to_element) :
			if self.check_if_move_is_valid(from_element, to_element) :
				if self.check_pawns_id(from_element, id) :
					if self.check_if_empty(to_element) :
						x,y = self.element_to_coordinates(to_element)
						self.gameBoard[x][y] = id
						x,y = self.element_to_coordinates(from_element)
						self.gameBoard[x][y] = 0
					else :
						print("Un pion est déjà sur cette case")
				else :
					print("Ce pion ne t'appartiens pas")
			else :
				print("Déplacement impossible, seules les cases autour du pion sont autorisées.")

	def check_pawns_id(self, element, id):
		x,y = self.element_to_coordinates(element)
		if self.gameBoard[x][y] == id :
			return True
		else :
			return False

	def check_if_move_is_valid(self, from_element, to_element):
		x,y = self.element_to_coordinates(from_element)
		a,b = self.element_to_coordinates(to_element)
		
		# liste des points à check 
		if ( 
			x == a and y+1 == b or # à droite 
			x == a and y-1 == b or # à gauche
			x+1 == a and y == b or # en haut
			x-1 == a and y == b or # en bas
			x+1 == a and y+1 == b or # en haut à droite 
			x+1 == a and y-1 == b or # en haut à gauche 
			x-1 == a and y+1 == b or # en bas à droite 
			x-1 == a and y-1 == b    # en bas à gauche 
		) :
			return True
		return False


# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
	# Vérifier uniquement autour du dernier pion joué
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

	def check_win_condition(self, to_element):
		x,y = self.element_to_coordinates(to_element)
		return (
			self.check_in_a_row_win_condition(x) or
			self.check_in_a_column_win_condition(y) or
			self.check_in_diagonal_win_condition(x,y) or
			self.check_in_square_win_condition(x,y)
		)


	def check_in_a_row_win_condition(self, x) :
		unique_elements, counts = np.unique(self.gameBoard[x], return_counts=True)
		index = np.where(counts == 4)[0]
		counter = 0
		lastValue = 0
		if index.size > 0 and unique_elements[index[0]] != 0 :
			for i in range(5) :
				if self.gameBoard[x][i] != 0 and self.gameBoard[x][i] in unique_elements :
					if i == 0 :
						lastValue = self.gameBoard[x][i]
						counter+=1
					if i != 0 :
						if lastValue != self.gameBoard[x][i] :
							counter = 0
						lastValue = self.gameBoard[x][i]
						counter+=1
					if counter == 4 :
						return True
				else :
					counter = 0
		return False

	def check_in_a_column_win_condition(self, y) :
		column =  np.array([0, 0, 0, 0, 0])
		for i in range(5):
			column[i] = self.gameBoard[i][y]
		unique_elements, counts = np.unique(column, return_counts=True)
		index = np.where(counts == 4)[0]
		counter = 0
		lastValue = 0
		if index.size > 0 and unique_elements[index[0]] != 0 :
			for i in range(5) :
				if column[i] != 0 and column[i]  in unique_elements :
					if i == 0 :
						lastValue = column[i] 
						counter+=1
					if i != 0 :
						if lastValue != column[i]  :
							counter = 0
						lastValue = column[i] 
						counter+=1
					if counter == 4 :
						return True
				else :
					counter = 0
		return False

	def check_in_diagonal_win_condition(self, x, y) :
		diagonal1 =  np.array([], dtype='int16')
		diagonal2 =  np.array([], dtype='int16')
		xDiag1 = x
		yDiag1 = y
		while True:
			if xDiag1 == 0 or yDiag1 == 0 :
				break
			xDiag1-=1
			yDiag1-=1
		for _ in range(5):
			diagonal1 = np.append(diagonal1, self.gameBoard[xDiag1][yDiag1])
			xDiag1+=1
			yDiag1+=1
			if xDiag1 == 5 or yDiag1 == 5 :
				break

		xDiag2 = x
		yDiag2 = y
		while True:
			if xDiag2 == 4 or yDiag2 == 0 :
				break
			xDiag2+=1
			yDiag2-=1
		for _ in range(5):
			diagonal2 = np.append(diagonal2, self.gameBoard[xDiag2][yDiag2])
			xDiag2-=1
			yDiag2+=1
			if xDiag2 == -1 or yDiag2 == 5 :
				break

		for y in range(2) :
			if y == 0 :
				diagonals = diagonal1
			else :
				diagonals = diagonal2

			if np.size(diagonals) < 4 :
				continue

			unique_elements, counts = np.unique(diagonals, return_counts=True)
			index = np.where(counts == 4)[0]
			counter = 0
			lastValue = 0
			if index.size > 0 and unique_elements[index[0]] != 0 :
				for i in range(5) :
					if diagonals[i] != 0 and diagonals[i]  in unique_elements :
						if i == 0 :
							lastValue = diagonals[i] 
							counter+=1
						if i != 0 :
							if lastValue != diagonals[i]  :
								counter = 0
							lastValue = diagonals[i] 
							counter+=1
						if counter == 4 :
							return True
					else :
						counter = 0
		return False
		
	def check_in_square_win_condition(self, x, y) :

		square1 =  np.array([], dtype='int16')
		square2 =  np.array([], dtype='int16')
		square3 =  np.array([], dtype='int16')
		square4 =  np.array([], dtype='int16')

		# print(f"x : {x}, y : {y}")
		
		# Square 1
		# x y
		# x y+1
		# x-1 y+1
		# x-1 y
		square1 = np.append(square1, self.gameBoard[x][y])
		if x-1 >= 0 and y+1 <= 4 :
			square1 = np.append(square1, self.gameBoard[x][y+1])
			square1 = np.append(square1, self.gameBoard[x-1][y+1])
			square1 = np.append(square1, self.gameBoard[x-1][y])

		# Square 2
		# x y
		# x-1 y
		# x-1 y-1
		# x y-1
		square2 = np.append(square2, self.gameBoard[x][y])
		if x-1 >= 0 and y-1 >= 0 :
			square2 = np.append(square2, self.gameBoard[x-1][y])
			square2 = np.append(square2, self.gameBoard[x-1][y-1])
			square2 = np.append(square2, self.gameBoard[x][y-1])

		# Square 3
		# x y
		# x y-1
		# x+1 y-1
		# x+1 y
		square3 = np.append(square3, self.gameBoard[x][y])
		if x+1 <= 4 and y-1 >= 0 :
			square3 = np.append(square3, self.gameBoard[x][y-1])
			square3 = np.append(square3, self.gameBoard[x+1][y-1])
			square3 = np.append(square3, self.gameBoard[x+1][y])

		# Square 4
		# x y
		# x+1 y
		# x+1 y+1
		# x y+1
		square4 = np.append(square4, self.gameBoard[x][y])
		if x+1 <= 4 and y+1 <= 4 :
			square4 = np.append(square4, self.gameBoard[x+1][y])
			square4 = np.append(square4, self.gameBoard[x+1][y+1])
			square4 = np.append(square4, self.gameBoard[x][y+1])



		for y in range(4) :
			if y == 0 :
				squares = square1
			elif y == 1 :
				squares = square2
			elif y == 2 :
				squares = square3
			else :
				squares = square4

			if np.size(squares) < 4 :
				continue

			unique_elements, counts = np.unique(squares, return_counts=True)
			index = np.where(counts == 4)[0]
			if index.size > 0 and unique_elements[index[0]] != 0 :
				return True
		return False


	def return_element_from_coordinates(self, x, y) :
		return self.gameBoard[x][y]



	# Retourne les prochains états possibles
	# prendre l'emplacement de tous les pions d'un joueur en fonction de l'id
	# Pour chaque emplacement ajouter au tableau des nextState
	def next_state_british_museum(self, id):

		# Placement des pions
		# Renvoie une valeur choisie au hasard parmi toutes les cases vides
		if self.actual_number_of_pawns != 8 :
			arrayOfEmptyPlacement = self.all_empty_placement()
			return np.random.choice(arrayOfEmptyPlacement)
		# Déplacement des pions
		# Renvoie une valeur choisie au hasard parmi tous les déplacement possibles
		else :
			arrayOfNextStates = np.empty((0,2), dtype='int16')

			for x in self.location_of_all_pawns_of_a_player(id) :
				for state in self.next_state_for_a_pawn(x):
					arrayOfNextStates = np.append(arrayOfNextStates, [state], axis=0)

			randomIndex = np.random.randint(len(arrayOfNextStates), size=1)

			return arrayOfNextStates[randomIndex][0]
		


	def all_empty_placement(self):
		arrayOfEmptyPlacement = np.empty((0), dtype='int16')

		for x in range(self.gameBoard.shape[0]):
			for y in range(self.gameBoard.shape[1]):
				if self.gameBoard[x, y] == 0 :
					arrayOfEmptyPlacement = np.append(arrayOfEmptyPlacement, self.coordinates_to_element([x, y]))
		return arrayOfEmptyPlacement



	def location_of_all_pawns_of_a_player(self, id):
		arrayOfLocation = np.empty((0), dtype='int16')

		for x in range(self.gameBoard.shape[0]):
			for y in range(self.gameBoard.shape[1]):
				if self.gameBoard[x, y] == id :
					arrayOfLocation = np.append(arrayOfLocation, self.coordinates_to_element([x, y]))

		return arrayOfLocation



	# Prend un emplacement et retour un tableau avec [emplacement, possible déplacement]
	def next_state_for_a_pawn(self, element):

		arrayOfNextState = np.empty((0, 2), dtype='int16')

		x,y = self.element_to_coordinates(element)

		if 0 <= x <= 4 and 0 <= y+1 <= 4 :
			if (self.gameBoard[x][y+1] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x, y + 1])]], axis=0)
				# print(x, y+1)
		
		if 0 <= x <= 4 and 0 <= y-1 <= 4 :
			if (self.gameBoard[x][y-1] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x, y - 1])]], axis=0)
				# print(x, y-1)

		if 0 <= x+1 <= 4 and 0 <= y <= 4 :
			if (self.gameBoard[x+1][y] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x + 1, y])]], axis=0)
				# print(x+1, y)

		if 0 <= x-1 <= 4 and 0 <= y <= 4 :
			if (self.gameBoard[x-1][y] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x - 1, y])]], axis=0)
				# print(x-1, y)

		if 0 <= x+1 <= 4 and 0 <= y+1 <= 4 :
			if (self.gameBoard[x+1][y+1] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x + 1, y + 1])]], axis=0)
				# print(x+1, y+1)
			
		if 0 <= x+1 <= 4 and 0 <= y-1 <= 4 :
			if (self.gameBoard[x+1][y-1] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x + 1, y - 1])]], axis=0)
				# print(x+1, y-1)
		
		if 0 <= x-1 <= 4 and 0 <= y+1 <= 4 :
			if (self.gameBoard[x-1][y+1] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x - 1, y + 1])]], axis=0)
				# print(x-1, y+1)
		
		if 0 <= x-1 <= 4 and 0 <= y-1 <= 4 :
			if (self.gameBoard[x-1][y-1] == 0) :
				arrayOfNextState = np.append(arrayOfNextState, [[element, self.coordinates_to_element([x - 1, y - 1])]], axis=0)
				# print(x-1, y-1)
		return arrayOfNextState

			

# Quand je serai sur la partie IA, mettre une méthode qui demande si le joueur est une IA ou un Joueur
# Si la réponse est IA, demander le niveau de difficulté
class Player:

	compteur_id = 0  

	def __init__(self):
		Player.compteur_id += 1
		self.id = Player.compteur_id

	def place_pawns(self, element):
		game.place_pawns(element, self.id)

	def move_pawns(self, from_element, to_element):
		game.move_pawns(from_element, to_element, self.id)

class AI(Player):
	
	def __init__(self):
		super().__init__()
		





# p1 = Player()
# print(p1.id)
# ai1 = AI()
# print(ai1.id)


game = Game()
game.start()