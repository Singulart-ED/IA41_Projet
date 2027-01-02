from model.game import Game
from view.displayGame import DisplayGame
from controller.control_display_game import ControlDisplayGame

model = Game()
view = DisplayGame(model)
Controller = ControlDisplayGame(model, view)
Controller.run()



