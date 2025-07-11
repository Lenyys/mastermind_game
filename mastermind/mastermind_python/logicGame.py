import random

from mastermind.mastermind_python.gameLogicConfig import GameLogicConfig

class LogicGame:
    def __init__(self, config: GameLogicConfig):
        self.colors:list = config.colors
        self.colors_length:int = len(self.colors)
        self.dificulty:str = config.difficulty
        self.max_tries:int = config.max_tries
        self.tries:list = []
        self.allow_duplicates:bool = config.allow_duplicates
        self.corect_combination:list = self.get_combination()


    def __str__(self):
        return (f"colors: {self.colors}, dificulty: {self.dificulty}, "
               f"max tries: {self.max_tries}, tries: {self.tries}, "
                f"duplocates: {self.allow_duplicates}, "
                f"corect combination: {self.corect_combination},"
                f"colors_length: {self.colors_length}")

    def get_combination(self):
        """
        get_combination method checks if there can be duplications
        and then creates random list of colors
        :return: list of colors
        """
        if self.allow_duplicates:
            return random.choices(self.colors, k=self.colors_length)
        return random.sample(self.colors, len(self.colors))

    def evaluate_guess(self, guess: list):
        black:int = sum(c == g for c, g in list(zip(self.corect_combination, guess)))
        white:int = sum(min(self.corect_combination.count(color), guess.count(color)) for color in set(guess)) - black
        return black, white

    def is_won(self, guess:list):
        return guess == self.corect_combination

    def is_over(self):
        return len(self.tries) >= self.max_tries or any(self.is_won(guess) for guess, _ in self.tries)




