import numpy as np



class GameBoard:
	
    def __init__(self):
        self.__gameBoard = np.array(
            [[6, 6, 0, 6, 6], 
            [6, 0, 0, 0, 6], 
            [0, 0, 1, 0, 0], 
            [0, 0, 2, 1, 0], 
            [5, 0, 0, 3, 0]])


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


    def coordinates_to_element(self, x, y) :
        match (x,y):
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


    # À tester !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    # À tester !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    # À tester !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
    def __set_value(self, element, id) :
        x, y = self.element_to_coordinates(element)
        self.__gameBoard[x][y] = id


    def set_element_in_gameboard(self, element, id):
        self.__set_value(element, id) 
        

    def get_copy_of_gameBoard(self) :
        return np.array(self.__gameBoard, copy=True)  


    def get_element_from_coordinates(self, x, y) :
        return self.__gameBoard[x][y]


    def get_a_row_from_gameboard(self, x) :
        return self.__gameBoard[x]


    def get_a_column_from_gameboard(self, y) :
        column =  np.array([0, 0, 0, 0, 0])
        for i in range(5):
            column[i] = self.get_element_from_coordinates(i, y)

        return column


    def get_top_left_diagonal_from_gameboard(self, x, y) :

        diagonal1 =  np.array([], dtype='int16')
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

        return diagonal1


    def get_top_right_diagonal_from_gameboard(self, x, y) :
        diagonal2 =  np.array([], dtype='int16')
        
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


        return diagonal2
    
    def get_diagonals_from_gameboard(self, x, y) :

        diagonal1 = self.get_top_left_diagonal_from_gameboard(x, y)
        diagonal2 = self.get_top_right_diagonal_from_gameboard(x, y)

        return diagonal1, diagonal2
    
        

    def get_element_from_element(self, element) :
        x,y = self.element_to_coordinates(element)
        return self.__gameBoard[x][y]


    def get_all_locations_of_value(self, id) :
        arrayOfLocation = np.empty((0), dtype='int16')

        for x in range(self.__gameBoard.shape[0]):
            for y in range(self.__gameBoard.shape[1]):
                if self.__gameBoard[x, y] == id :
                    arrayOfLocation = np.append(arrayOfLocation, self.coordinates_to_element(x, y))
        return arrayOfLocation


    def get_all_empty_location(self):
            return self.get_all_locations_of_value(0)


    def get_location_of_all_pawns_of_a_player(self, id):
        return self.get_all_locations_of_value(id)


    def get_number_of_pawns_of_a_player(self, id):
        return len(self.get_all_locations_of_value(id))


    def get_number_of_pawns(self):
        return 25 - len(self.get_all_locations_of_value(0))


    def get_all_id_in_gameboard (self):
        arrayOfLocation = np.empty((0), dtype='int16')
        for x in range(self.__gameBoard.shape[0]):
            for y in range(self.__gameBoard.shape[1]):
                if self.__gameBoard[x, y] != 0 and self.__gameBoard[x, y] not in arrayOfLocation:
                    arrayOfLocation = np.append(arrayOfLocation, self.__gameBoard[x, y])
        return arrayOfLocation



gameboard = GameBoard()
# print(gameboard.get_all_id_in_gameboard())
# print(gameboard.get_a_column_from_gameboard(0))
# print(gameboard.get_a_column_from_gameboard(1))

# print(gameboard.get_gameBoard())
# print(gameboard.get_element_from_element(1))
# print(gameboard.get_all_empty_location())
# print(gameboard.get_location_of_all_pawns_of_a_player(1))
# print(gameboard.get_number_of_pawns_of_a_player(1))

# print(gameboard._set_value(1,5))

# print(gameboard._gameBoard)






# print(gameboard.coordinates_to_element(0,0))
# print(gameboard.coordinates_to_element(2,0))
# print(gameboard.coordinates_to_element(3,0))
# print(gameboard.coordinates_to_element(4,0))

# print(gameboard.element_to_coordinates(6))
# print(gameboard.element_to_coordinates(11))
# print(gameboard.element_to_coordinates(16))
# print(gameboard.element_to_coordinates(21))
