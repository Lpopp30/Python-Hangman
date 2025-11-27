
import os
import random

# Define words in the categories
codewords = ['python', 'java', 'kotlin', 'javascript']
fruitwords = ['apple', 'banana', 'cherry', 'date']
sportwords = ['soccer', 'basketball', 'tennis', 'cricket']
# Store WordLists and the Title in a dictionary for easy access
Words = {'code': codewords, 'fruit': fruitwords, 'sport': sportwords}

# Display categories to the user
print("Welcome to Hangman. Choose a Category or Random")
for x in Words:
    print(x)

# Validate choice and support random selection correctly
ValidateCatogory = True
while ValidateCatogory:
    # Get user choice
    UserChoice = input("Type your choice: ").strip().lower()

    # Handle random choice
    if UserChoice == 'random':
        UserChoice = random.choice(list(Words.keys()))

    # Get the Catogory from list
    if UserChoice in Words: 
        print("You chose:", UserChoice)
        ValidateCatogory = False

   # Handle invalid choice
    else:
        print("Invalid choice. Please type 'code', 'fruit', 'sport', or 'random'.")


def LettersGuessed(Letter):
    Letters.append(Letter)
    print('Letters guessed so far ')
    [print(x, end=",") for x in Letters]
    print()
    return Letters



# Choose a word from the chosen category (use the list stored in the dict)
ChosenCodeWord = random.choice(Words[UserChoice])

# Initialize game variables
GuessesMax = len(ChosenCodeWord) + 3
Guesses = 0
Letters = []
Guessed = True


# Show Category to user
print("Your Category is:", UserChoice)

# Main game loop
while Guesses < GuessesMax and Guessed:
    # show masked word with letters guessed so far
    display = ' '.join([c if c in Letters else '_' for c in ChosenCodeWord])
    print(display)

    # Check if the user has guessed the word
    if all(c in Letters for c in ChosenCodeWord):
        print("You guessed the word:", ChosenCodeWord)
        Guessed = False

    # Get a letter from the user
    Letter = input("Type a letter: ").strip().lower()

    #Validate that the input is a letter
    if not Letter:
        pass

    # Check if letter was already guessed
    if Letter in Letters:
        print("You already guessed that letter.")
        LettersGuessed(Letter)
        pass

    #Show if the letter is in the word
    if Letter in ChosenCodeWord:
        print("Correct!")
        LettersGuessed(Letter)

    # Show if the letter is not in the word
    else:
        Guesses += 1
        print("Incorrect!")
        LettersGuessed(Letter)

    # Show remaining guesses
    print("You have", GuessesMax - Guesses, "guesses left.")

# If the user runs out of guesses, reveal the word
if not all(c in Letters for c in ChosenCodeWord):
    print("Out of guesses. The word was:", ChosenCodeWord)




