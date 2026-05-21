import random

class WordGuessGame:
    def __init__(self):
        self.Fetchfromlist()
        self.Create_blanks()
        self.life_manager()
        self.score_manager()

    def Fetchfromlist(self):
        self.chosen_word=None
        counter=0
        with open("words.txt", "r") as file:
            for line in file:
                counter+=1
                if random.randint(1,counter)==1:
                    self.chosen_word=line.strip()
        
    def Create_blanks(self):
        self.blanks=['_']*len(self.chosen_word)
    
    def life_manager(self):
        self.hearts=(len(self.chosen_word)+)//3
    
    def score_manager(self):
        self.score=0
    def play_game(self):
        print("Welcome to the Word Guessing Game")
        
        while self.hearts>0 and '_' in self.blanks:
            print("\nword: " + " ".join(self.blanks))
            print(f"No of hearts = {self.hearts}")
            print(f"Score = {self.score}")
            
            guess=input("Guess a letter: ").strip().lower()
            
            if guess in self.chosen_word:
                print("Correct")
                
                for index, letter in enumerate(self.chosen_word):
                    if letter==guess:
                        self.blanks[index]=guess
                    
                self.score=min(100,self.score+20)
            
            else:
                print("Wrong")
                self.hearts-=1
        
        if '_' not in self.blanks:
            print("Winner!")
            print(f"The score is {self.score}")
        else:
            print(f"No!You Lost!.... The word is {self.chosen_word}")

game=WordGuessGame()
game.play_game()
