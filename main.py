
from quizdata import data
import random
score=0
class Quiz:
    def displayStatment(self):
        sen=random.choice(list(data.keys()))
        print(sen)
        return sen
    def check(self,sen,c):
        global score
        print("The right answer is ",data[sen])
        if data[sen]==c:
            score+=1
            print("Score :- ",score)
        elif data[sen]!=c and (c=='true' or c=='false'):
            print("\n\n*************************You Lost************************\n")
            print("**************************scored :-", score,"**********************\n\n")
            exit(0)
        else:
            print("Invalid Input\n")
quiz=Quiz()
while(1):
    stmt=quiz.displayStatment()
    c=input("(True/False) :- ")
    quiz.check(stmt,c)