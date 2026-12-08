


class Player:

    compteur_id = -1  

    def __init__(self):
        
        Player.compteur_id += 2
        
        self.__id = Player.compteur_id
        self.__type = "Humain"


    def get_type(self):
        return self.__type


    def get_id(self):
        return self.__id



# p1 = Player()
# print(p1.get_id())
# print(p1.get_type())