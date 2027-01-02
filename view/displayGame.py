import tkinter as tk
from tkinter import messagebox
from model.game import Game


class DisplayGame :

    def __init__(self, model : Game):

        self.model = model  # game Object
        self.controller = None
        self.root = tk.Tk()
        self.height = int(self.root.winfo_screenheight())
        self.width = int(self.root.winfo_screenwidth())
        self.size = (str(self.width) + "x" + str(self.height))
        self.root.geometry(self.size)
        self.root.title("Teeko")
        self.canvas = None
        self.cases = []  # Pour garder en mémoire les 25 cercles
        self.player1_id = None
        self.player2_id = None
        self.round = tk.StringVar(value="Tour 1")
        

    def set_controller(self, controller):
        self.controller = controller


    def set_players_id(self, player1_id, player2_id):
        self.player1_id = player1_id
        self.player2_id = player2_id


    def show_board(self):

        frame = tk.Frame(self.root)
        frame.pack(expand=True) 

        label = tk.Label(frame, textvariable=self.round, bg="#04AA6D", fg="white")
        label.pack(fill="x")


        # Dimensions du plateau
        TAILLE_CASE = int(self.width / 12)
        MARGE = 50
        TAILLE_CANVAS = MARGE * 2 + TAILLE_CASE * 4

        self.canvas = tk.Canvas(frame, bg="WHITE", height=TAILLE_CANVAS, width=TAILLE_CANVAS)
        self.canvas.pack()

        # 1. Dessiner les lignes (horizontales, verticales et diagonales)
        for i in range(5):
            coord = MARGE + i * TAILLE_CASE
            # Lignes horizontales et verticales
            self.canvas.create_line(MARGE, coord, MARGE + 4 * TAILLE_CASE, coord, width=2, fill="#5C4033")
            self.canvas.create_line(coord, MARGE, coord, MARGE + 4 * TAILLE_CASE, width=2, fill="#5C4033")

        # Diagonales principales et secondaires
        for i in range(4):
            for j in range(4):
                x1 = MARGE + j * TAILLE_CASE
                y1 = MARGE + i * TAILLE_CASE
                x2 = x1 + TAILLE_CASE
                y2 = y1 + TAILLE_CASE
                self.canvas.create_line(x1, y1, x2, y2, width=1, fill="#8B7355")
                self.canvas.create_line(x1, y2, x2, y1, width=1, fill="#8B7355")

        # 2. Dessiner les 25 emplacements (cercles cliquables)
        self.cases = []
        RAYON = 20

        for i in range(5):
            row = []
            for j in range(5):
                cx = MARGE + j * TAILLE_CASE
                cy = MARGE + i * TAILLE_CASE
                
                oval = self.canvas.create_oval(
                    cx - RAYON, cy - RAYON, 
                    cx + RAYON, cy + RAYON, 
                    fill="white", outline="black", width=2
                )
                # Rendre chaque cercle cliquable
                self.canvas.tag_bind(oval, "<Button-1>", lambda event, r=i, c=j: self.get_case_clicked(r, c))
                row.append(oval)
            self.cases.append(row)

        label = tk.Label(frame, text="Test", font=("Arial", 24), fg="red")
        label.pack()

        self.update_board()  
        self.root.mainloop()


    def get_case_clicked(self, i, j):
        # La View prévient simplement le Controller du clic
        print(f"Case cliquée : ligne {i}, colonne {j}")
        if self.controller:
            self.controller.handle_click(i, j)


    def update_board(self):
            #Lit le modèle et met à jour les couleurs des cercles existants.
            for i in range(5):
                for j in range(5):
                    # Exemple : adapte selon comment ta classe Game stocke le plateau
                    pion = self.model._gameboard.get_element_from_coordinates(i, j) 
                    print(i,j)

                    print(self.cases[i][j])
                    print(pion)

                    if pion == self.player1_id:       # Joueur 1
                        couleur = "red"
                    elif pion == self.player2_id:     # Joueur 2
                        couleur = "black"
                    else:               # Case vide
                        couleur = "white"


                    # On modifie uniquement la couleur du cercle déjà dessiné !
                    self.canvas.itemconfig(self.cases[i][j], fill=couleur)

                    newText = "Tour " +  str(self.model.get_number_of_move()) 
                    self.round.set(newText)

    def show_message(self, message) :
        label = tk.Label(self.root, text=message, font=("Arial", 24), fg="red")
        label.pack()

    def show_error(self, message) :
        label = tk.Label(self.root, text=message, font=("Arial", 24), fg="red")
        label.pack()


    def show_winner(self, winner_name) :
        messagebox.showinfo("Victoire", winner_name)
        self.root.destroy()

    def ask_who_play(self, booleanPlayer):
        frame = tk.Frame(self.root)
        frame.pack(expand=True)  # Indispensable pour afficher la frame (et centrée)

        choice = tk.StringVar(value="Humain")
        result = None

        titre = "Qui est le joueur 1 ?" if booleanPlayer else "Qui est le joueur 2 ?"

        label_titre = tk.Label(frame, text=titre, fg="black", font=("Arial", 24))
        label_titre.pack(pady=15)

        options = ["Humain", "IA Facile : British Museum", "IA Moyenne : Min Max"]

        for name in options:
            rb = tk.Radiobutton(frame, text=name, variable=choice, value=name, font=("Arial", 14))
            rb.pack(anchor="w", padx=20, pady=5)

        def valider():
            nonlocal result
            result = choice.get()  # On sauvegarde le choix avant de détruire la frame
            frame.destroy()

        button = tk.Button(frame, text="Valider", command=valider, font=("Arial", 14))
        button.pack(pady=20)

        # Met la méthode en pause jusqu'à ce que frame.destroy() soit appelé
        self.root.wait_window(frame)
        return result


    # ask_move()	Demander une position de départ et d'arrivée



# Version Console ----------------------------------------------

    # def ask_player_emplacement(self) :
    #     while True:
    #         userInput = input('Entrez une case entre 1 et 25 : ')
    #         try:
    #             value = int(userInput)
    #             if self._rules.check_if_element_is_valid(value) :
    #                 break
    #         except ValueError:
    #             print("Case non valide")
    #     return value
