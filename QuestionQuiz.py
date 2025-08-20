questions = (("HELLO"),
            ("HOW"),
            ("WHERE"),
            ("ARU"),)
options = (
          ("A.","B.","C.","D."),
          ("A.","B.","C.","D."),
          ("A.","B.","C.","D."),
          ("A.","B.","C.","D."),
          )
answers = ("B",
           "B",
           "C",
           "D",)
totals = 0
guesses = []
question_num =0

for question in questions:
    print("---------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Enter your answer A B C or D: ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        print("CORRECT!")
    else:
        print("INCORRECT")
    question_num+=1
