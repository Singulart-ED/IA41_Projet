# Méthode synchrone (la plus simple si ton Controller attend un return) : 
# utiliser self.root.wait_window(frame). Cela met la fonction en pause (tout en laissant l'interface cliquable) 
# jusqu'à ce que frame.destroy() soit appelé, puis tu peux faire return result.

from model.game import Game
from model.player import Player
from model.british_museum import British_museum
from model.min_max import Min_max
from view.displayGame import DisplayGame


class ControlDisplayGame :

# handle_turn()	Gérer le tour du joueur actuel
# handle_human_turn()	Récupérer l'action d'un joueur humain
# handle_ai_turn()	Récupérer l'action d'une IA
# update_display()	Demander à la View d'actualiser l'affichage



    def __init__(self, model : Game, view : DisplayGame) :
        self.model = model
        self.view = view
        self.view.set_controller(self)
        self.selected_cell = None  # Mémorise le 1er clic en Phase 2
        self.game_over = False


    # run()	Lancer et coordonner une partie
    def run(self) :

        player1_answer = self.view.ask_who_play(True)
        player1 = self.create_player(player1_answer)

        player2_answer = self.view.ask_who_play(False)
        player2 = self.create_player(player2_answer)

        self.view.set_players_id(player1.get_id(), player2.get_id())

     
        self.model.start_game(player1, player2)

        # Mettre un delais si IA
        if self.model.playing_player().get_type() != "Humain":
            # self.view.root.after(500, self.play_ai_turn)
            self.view.root.after(500, self.play_ai_turn)
        
        self.view.show_board()

        # display.show_message("Test")

    def create_player(self, string) :

        match string:
            case "Humain":
                player = Player()
            case "IA Facile : British Museum":
                player = British_museum()
            case "IA Moyenne : Min Max":
                player = Min_max()

        return player




    def handle_click(self, i, j):
        if self.game_over:
            return

        # Si ce n'est pas à un humain de jouer, on ignore le clic
        if self.model.playing_player().get_type() != "Humain":
            return

        clicked_pos = self.model._gameboard.coordinates_to_element(i, j) # Note : convertis en int si ton Game attend un int (ex: i * 5 + j)

        # --- PHASE 1 : Placement des 8 pions ---
        if self.model.is_first_phase():
            status = self.model.try_place_pawn(clicked_pos)
            self._process_turn_result(status)

        # --- PHASE 2 : Déplacement des pions ---
        else:
            if self.selected_cell is None:
                # 1er clic : on sélectionne le pion de départ
                # (Tu peux aussi vérifier ici que la case contient bien un pion du joueur)
                self.selected_cell = clicked_pos
                # Optionnel : demander à la View de surligner la case sélectionnée
            else:
                # 2ème clic : on tente le déplacement
                from_pos = self.selected_cell
                to_pos = clicked_pos
                self.selected_cell = None  # On réinitialise pour le prochain coup

                status = self.model.try_move_pawn(from_pos, to_pos)
                self._process_turn_result(status)




    def _process_turn_result(self, status):
        if status == "invalid":
            self.view.show_error("Emplacement non valide, recommencez")
            return

        # Coup valide : on actualise le plateau (remplace tes print du gameboard)
        self.view.update_board()

        if status == "win":
            self.game_over = True
            winner = self.model.playing_player().get_id()
            self.view.show_winner(f"Fin de partie ! Joueur {winner} a gagné !")
            return

        # Si le prochain joueur est une IA, on programme son tour
        if self.model.playing_player().get_type() != "Humain":
            # self.view.root.after(400, self.play_ai_turn)
            self.view.root.after(100, self.play_ai_turn)


    def play_ai_turn(self):
        if self.game_over:
            return

        player = self.model.playing_player()
        if self.model.is_first_phase():
            move = self.model.first_part_call_play(player.get_type(), player.get_id())
            status = self.model.try_place_pawn(move)
        else:
            from_el, to_el = self.model.second_part_call_play(player.get_type(), player.get_id())
            status = self.model.try_move_pawn(from_el, to_el)

        self._process_turn_result(status)


        # def play_ai_turn(self):
        #     self.model.play_ai()
        #     self.view.update_board()  # On actualise de nouveau la View
        #     if self.model.check_winner():
        #         self.view.show_winner("L'IA a gagné !")



