

class GameLogicConfig:
    """
    Class GameLogicConfig
    takes 2 optional parameters: difficulty, max_tries
    then sets current game configuration: dificulty, max tries,
     colors that can be used in current game, number of colors,
     and if there can be duplications of colors
    """
    def __init__(self, difficulty:str='1', max_tries:int=10):
        self.difficulty:str = difficulty
        self.max_tries:int = max_tries
        self.colors, self.colors_length, self.allow_duplicates = self.get_colors_by_difficulty(self.difficulty)

    def get_colors_by_difficulty(self, difficulty:str):
        settings = {
            '1': (["red", "green", "blue", "yellow"],4, False),
            '2': (["red", "green", "blue", "yellow"],4, True),
            '3': (["red", "green", "blue", "yellow", "purple", "orange"],6, False),
            '4': (["red", "green", "blue", "yellow", "purple", "orange"],6, True)
        }
        return settings.get(difficulty, settings['1'])

