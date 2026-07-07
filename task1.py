import random

words = ["apple", "mango", "river", "water", "chair"]
print(words)
word = random.choice(words)

display = ["_"] * len(word)

lives = 6
guessed_letters = []

while lives > 0 and "_" in display:

    print("\nWord:", " ".join(display))
    
    guess = input("Enter a letter: ").lower()

    if guess in guessed_letters:
        print("Already guessed!")
        continue

    guessed_letters.append(guess)

    if guess in word:
        for i in range(len(word)):
            if word[i] == guess:
                display[i] = guess
        print("Correct!")
    else:
        lives -= 1
        print("Wrong guess!")
        print("Lives left:", lives)

if "_" not in display:
    print("\nYou win!!!")
    print("The word was:", word)
else:
    print("\nYou lose!")
    print("The word was:", word)
    
input("Press enter to exit.....!!!!")