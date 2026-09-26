#Quiz game

Questions = (("What is a 2D collection?"),
              ("What is 15 + 27?"))

Options = (
           ("A.54" ,"B.56" ,"C.64","D.48"),
           ("A.32" ,"B.42" ,"C.52","D.40"))
question_num=0
guesses = [] 
answer=('B','B')
score=0

for questions in Questions:
    print("---------------------")
    print(questions)
    for option in Options[question_num]:
       print(option)
    guess = input("Enter Your Guess(A,B,C,D): ")
    guesses.append(guess)
    if guess.upper()== answer[question_num]:
        score+=1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"Correct guess is {answer[question_num]}")
    question_num+=1

print("---------------------")
print(f"Answer: {answer}")
print(f"Guess: {guesses}")
print(f"Your Score: {score}/{question_num}")