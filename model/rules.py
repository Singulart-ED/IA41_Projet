import numpy as np

from model.game_board import GameBoard

class Rules: 
    def __init__(self):
        self.__max_number_of_pawns = 8 
        self.__max_number_of_pawns_per_player = 4
        self.__player1_color = "black"
        self.__player2_color = "red"

    def check_if_empty(self, gameboard: GameBoard, element):
        if gameboard.get_element_from_element(element) == 0 :
            return True
        else :
            return False


    def check_win_condition(self, gameboard : GameBoard, to_element):
            x,y = gameboard.element_to_coordinates(to_element)
            return (
                self.check_in_a_row_win_condition(gameboard, x) or
                self.check_in_a_column_win_condition(gameboard, y) or
                self.check_in_diagonal_win_condition(gameboard, x, y) or
                self.check_in_square_win_condition(gameboard, x, y)
            )


    def check_in_a_row_win_condition(self, gameboard: GameBoard, x) :
        unique_elements, counts = np.unique(gameboard.get_a_row_from_gameboard(x), return_counts=True)
        index = np.where(counts == 4)[0]
        counter = 0
        lastValue = 0
        if index.size > 0 and unique_elements[index[0]] != 0 :
            for i in range(5) :
                if gameboard.get_element_from_coordinates(x, i) != 0 and gameboard.get_element_from_coordinates(x, i) in unique_elements :
                    if i == 0 :
                        lastValue = gameboard.get_element_from_coordinates(x, i)
                        counter+=1
                    if i != 0 :
                        if lastValue != gameboard.get_element_from_coordinates(x, i) :
                            counter = 0
                        lastValue = gameboard.get_element_from_coordinates(x, i)
                        counter+=1
                    if counter == 4 :
                        return True
                else :
                    counter = 0
        return False

    
    def check_in_a_column_win_condition(self, gameboard: GameBoard, y) :
        column =  np.array([0, 0, 0, 0, 0])
        for i in range(5):
            column[i] = gameboard.get_element_from_coordinates(i, y)
        unique_elements, counts = np.unique(column, return_counts=True)
        index = np.where(counts == 4)[0]
        counter = 0
        lastValue = 0
        if index.size > 0 and unique_elements[index[0]] != 0 :
            for i in range(5) :
                if column[i] != 0 and column[i] in unique_elements :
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


    def check_in_diagonal_win_condition(self, gameboard: GameBoard, x, y) :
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
            diagonal1 = np.append(diagonal1, gameboard.get_element_from_coordinates(xDiag1, yDiag1))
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
            diagonal2 = np.append(diagonal2, gameboard.get_element_from_coordinates(xDiag2, yDiag2))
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


    def check_in_square_win_condition(self, gameboard: GameBoard, x, y) :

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
        square1 = np.append(square1, gameboard.get_element_from_coordinates(x, y))
        if x-1 >= 0 and y+1 <= 4 :
            square1 = np.append(square1, gameboard.get_element_from_coordinates(x, y + 1))
            square1 = np.append(square1, gameboard.get_element_from_coordinates(x - 1, y + 1))
            square1 = np.append(square1, gameboard.get_element_from_coordinates(x - 1, y))

        # Square 2
        # x y
        # x-1 y
        # x-1 y-1
        # x y-1
        square2 = np.append(square2, gameboard.get_element_from_coordinates(x, y))
        if x-1 >= 0 and y-1 >= 0 :
            square2 = np.append(square2, gameboard.get_element_from_coordinates(x - 1, y))
            square2 = np.append(square2, gameboard.get_element_from_coordinates(x - 1, y - 1))
            square2 = np.append(square2, gameboard.get_element_from_coordinates(x, y - 1))

        # Square 3
        # x y
        # x y-1
        # x+1 y-1
        # x+1 y
        square3 = np.append(square3, gameboard.get_element_from_coordinates(x, y))
        if x+1 <= 4 and y-1 >= 0 :
            square3 = np.append(square3, gameboard.get_element_from_coordinates(x, y - 1))
            square3 = np.append(square3, gameboard.get_element_from_coordinates(x + 1, y - 1))
            square3 = np.append(square3, gameboard.get_element_from_coordinates(x + 1, y))

        # Square 4
        # x y
        # x+1 y
        # x+1 y+1
        # x y+1
        square4 = np.append(square4, gameboard.get_element_from_coordinates(x, y))
        if x+1 <= 4 and y+1 <= 4 :
            square4 = np.append(square4, gameboard.get_element_from_coordinates(x + 1, y))
            square4 = np.append(square4, gameboard.get_element_from_coordinates(x + 1, y + 1))
            square4 = np.append(square4, gameboard.get_element_from_coordinates(x, y + 1))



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
        

    def check_if_pawn_can_move(self, gameboard: GameBoard, element) :

        x,y = gameboard.element_to_coordinates(element)

        if 0 <= x <= 4 and 0 <= y+1 <= 4 :
            if (gameboard.get_element_from_coordinates(x, y + 1) == 0) :
                # print(x, y+1)
                return True
        
        if 0 <= x <= 4 and 0 <= y-1 <= 4 :
            if (gameboard.get_element_from_coordinates(x, y - 1) == 0) :
                # print(x, y-1)
                return True

        if 0 <= x+1 <= 4 and 0 <= y <= 4 :
            if (gameboard.get_element_from_coordinates(x + 1, y) == 0) :
                # print(x+1, y)
                return True

        if 0 <= x-1 <= 4 and 0 <= y <= 4 :
            if (gameboard.get_element_from_coordinates(x - 1, y) == 0) :
                # print(x-1, y)
                return True

        if 0 <= x+1 <= 4 and 0 <= y+1 <= 4 :
            if (gameboard.get_element_from_coordinates(x + 1, y + 1) == 0) :
                # print(x+1, y+1)
                return True
            
        if 0 <= x+1 <= 4 and 0 <= y-1 <= 4 :
            if (gameboard.get_element_from_coordinates(x + 1, y - 1) == 0) :
                # print(x+1, y-1)
                return True
        
        if 0 <= x-1 <= 4 and 0 <= y+1 <= 4 :
            if (gameboard.get_element_from_coordinates(x - 1, y + 1) == 0) :
                # print(x-1, y+1)
                return True
        
        if 0 <= x-1 <= 4 and 0 <= y-1 <= 4 :
            if (gameboard.get_element_from_coordinates(x - 1, y - 1) == 0) :
                # print(x-1, y-1)
                return True

        print("Pion non déplaçable")
        return False


    def check_if_move_is_valid(self, gameboard: GameBoard, from_element, to_element):
        x,y = gameboard.element_to_coordinates(from_element)
        a,b = gameboard.element_to_coordinates(to_element)
        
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


    def check_own_pawn(self, gameboard: GameBoard, element, id) :
        if gameboard.get_element_from_element(element) == id :
            return True
        else :
            return False


    # def check_if_2_pawns_have_same_id(self, gameboard: GameBoard, from_element, to_element, id) :
    #     if self.check_own_pawn(gameboard, from_element, id) and self.check_own_pawn(gameboard, to_element, id) :
    #         return True
    #     else :
    #         return False
        

    def get_max_number_of_pawns(self) :
        return self.__max_number_of_pawns  


    def get_max_number_of_pawns_per_player(self) :
        return self.__max_number_of_pawns_per_player  




    def authorize_place_pawn(self, gameboard: GameBoard, player1_id, player2_id, element, id):
        if player1_id == id or player2_id == id :

            if self.check_if_element_is_valid(element) :

                if gameboard.get_number_of_pawns() < self.get_max_number_of_pawns() :

                    if self.check_if_empty(gameboard, element) :

                        if player1_id == id and gameboard.get_number_of_pawns_of_a_player(player1_id) < self.get_max_number_of_pawns_per_player() :
                            # self.__set_value(element, id)
                            return True

                        if player2_id == id and gameboard.get_number_of_pawns_of_a_player(player2_id) < self.get_max_number_of_pawns_per_player() :
                            # self.__set_value(element, id)
                            return True

                    else :
                        print("Un pion est déjà sur cette case")
                else :
                    print("Nombre de pions max atteint")
        else :
            print("Joueur non valide")

        return False


# check_if_element_is_valid peut être à mettre autre part ?

# ICIiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# ICIiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# ICIiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
# ICIiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiiii !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!





    def authorize_move_pawn(self, gameboard : GameBoard, from_element, to_element, player_id):

        if self.check_if_element_is_valid(from_element) and self.check_if_element_is_valid(to_element) :

            if self.check_if_move_is_valid(gameboard, from_element, to_element) :

                if self.check_own_pawn(gameboard, from_element, player_id) :

                    if self.check_if_empty(gameboard, to_element) :
                        # x,y = self.element_to_coordinates(to_element)
                        # self.gameBoard[x][y] = player_id
                        # x,y = self.element_to_coordinates(from_element)
                        # self.gameBoard[x][y] = 0

                        return True
                    else :
                        print("Un pion est déjà sur cette case")

                else :
                    print("Ce pion ne t'appartiens pas")

            else :
                print("Déplacement impossible, seules les cases autour du pion sont autorisées.")
        
        return False
