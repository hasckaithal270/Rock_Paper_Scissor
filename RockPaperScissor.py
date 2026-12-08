# import random

# choices = ["rock", "paper", "scissor"]

# userWins = 0
# computerWins = 0

# for i in range(1,6):

#     print(f'------------ Round: {i}---------------')
    
#     userInput = input("Rock!! Paper!! Scissor!! \n Enter Your Choice: ")
#     compInput = random.choice(choices)


#     if compInput == userInput:
#         print("Tie !")
     
        
#     elif (compInput == "rock" and userInput == "paper") or (compInput == "paper" and userInput == "scissor") or (compInput == "scissor" and userInput == "rock"):
#         userWins += 1
#         print("You Won This Round")
        
#     else:
#         computerWins += 1
#         print("You Lost This Round")
    
# if userWins > computerWins:
#     print(f'You Won the Game🏆!! \n Your Score: {userWins} \n Computer Score:{computerWins}')
# else:
#     print("You Lost the Game 😵‍💫!!")





import tkinter as tk
import random

# ---------------- GAME VARIABLES ----------------
choices = ["rock", "paper", "scissor"]

userWins = 0
computerWins = 0
roundNo = 0


# ---------------- GAME FUNCTION ----------------
def play(userInput):

    global userWins, computerWins, roundNo

    roundNo += 1  # roundNo = roundNo + 1

    compInput = random.choice(choices)

    # Display choices
    userChoiceLabel.config(
        text=f"You: {userInput.capitalize()}"
    )

    computerChoiceLabel.config(
        text=f"Computer: {compInput.capitalize()}"
    )

    # Check result
    if compInput == userInput:
        resultLabel.config(
            text="🤝 Tie!",
        )

    elif (
        (compInput == "rock" and userInput == "paper")
        or
        (compInput == "paper" and userInput == "scissor")
        or
        (compInput == "scissor" and userInput == "rock")
    ):
        userWins += 1

        resultLabel.config(
            text="🎉 You Won This Round!",
        )

    else:
        computerWins += 1

        resultLabel.config(
            text="😵 You Lost This Round!",
        )

    # Update score
    scoreLabel.config(
        text=f"You: {userWins}     Computer: {computerWins}"
    )

    roundLabel.config(
        text=f"Round {roundNo} / 5"
    )

    # Game Over
    if roundNo == 5:

        if userWins > computerWins:
            resultLabel.config(
                text=f"🏆 YOU WON THE GAME!\nFinal Score: {userWins} - {computerWins}"
            )

        elif computerWins > userWins:
            resultLabel.config(
                text=f"😵 COMPUTER WON!\nFinal Score: {userWins} - {computerWins}"
            )

        else:
            resultLabel.config(
                text=f"🤝 GAME TIE!\nFinal Score: {userWins} - {computerWins}"
            )

        # Disable buttons
        rockButton.config(state="disabled")
        paperButton.config(state="disabled")
        scissorButton.config(state="disabled")


# ---------------- RESET FUNCTION ----------------
def restartGame():

    global userWins, computerWins, roundNo

    userWins = 0
    computerWins = 0
    roundNo = 0

    userChoiceLabel.config(text="You: -")
    computerChoiceLabel.config(text="Computer: -")
    resultLabel.config(text="Choose your move!")
    scoreLabel.config(text="You: 0     Computer: 0")
    roundLabel.config(text="Round 0 / 5")

    rockButton.config(state="normal")
    paperButton.config(state="normal")
    scissorButton.config(state="normal")


# ---------------- MAIN WINDOW ----------------
root = tk.Tk()

root.title("Rock Paper Scissor Game")
root.geometry("600x650")
root.resizable(False, False)


# ---------------- TITLE ----------------
titleLabel = tk.Label(
    root,
    text="🪨 ROCK  📄 PAPER  ✂️ SCISSOR",
    font=("Arial", 22, "bold")
)

titleLabel.pack(pady=25)


# ---------------- ROUND ----------------
roundLabel = tk.Label(
    root,
    text="Round 0 / 5",
    font=("Arial", 16)
)

roundLabel.pack(pady=10)


# ---------------- SCORE ----------------
scoreLabel = tk.Label(
    root,
    text="You: 0     Computer: 0",
    font=("Arial", 18, "bold")
)

scoreLabel.pack(pady=20)


# ---------------- CHOICES ----------------
choiceFrame = tk.Frame(root)

choiceFrame.pack(pady=20)


userChoiceLabel = tk.Label(
    choiceFrame,
    text="You: -",
    font=("Arial", 16)
)

userChoiceLabel.grid(row=0, column=0, padx=40)


computerChoiceLabel = tk.Label(
    choiceFrame,
    text="Computer: -",
    font=("Arial", 16)
)

computerChoiceLabel.grid(row=0, column=1, padx=40)


# ---------------- RESULT ----------------
resultLabel = tk.Label(
    root,
    text="Choose your move!",
    font=("Arial", 20, "bold"),
)

resultLabel.pack(pady=30)


# ---------------- BUTTONS ----------------
buttonFrame = tk.Frame(root)

buttonFrame.pack(pady=20)


rockButton = tk.Button(
    buttonFrame,
    text="🪨\nROCK",
    font=("Arial", 14, "bold"),
    width=10,
    height=3,
    command=lambda: play("rock")
)

rockButton.grid(row=0, column=0, padx=10)


paperButton = tk.Button(
    buttonFrame,
    text="📄\nPAPER",
    font=("Arial", 14, "bold"),
    width=10,
    height=3,
    command=lambda: play("paper")
)

paperButton.grid(row=0, column=1, padx=10)


scissorButton = tk.Button(
    buttonFrame,
    text="✂️\nSCISSOR",
    font=("Arial", 14, "bold"),
    width=10,
    height=3,
    command=lambda: play("scissor")
)

scissorButton.grid(row=0, column=2, padx=10)


# ---------------- RESTART ----------------
restartButton = tk.Button(
    root,
    text="🔄 Restart Game",
    font=("Arial", 14, "bold"),
    width=20,
    command=restartGame
)

restartButton.pack(pady=30)


# ---------------- START GUI ----------------
root.mainloop()