None selected

Skip to content
Using Gmail with screen readers
Conversations
0% of 15 GB used
Terms · Privacy · Program Policies
Last account activity: 3 hours ago
Details
# Number Guessing Game

## Project Description
This is a simple Python Number Guessing Game.

Features:
- Generates a random number between 1 and 100
- Allows the user to keep guessing until the correct number is found
- Tracks the number of attempts
- Provides hints when the guess is too high or too low
- Handles invalid input gracefully

## Line-by-Line Explanation

1. import random
   - Imports Python's random module.

2. secret_number = random.randint(1, 100)
   - Generates a random number between 1 and 100.

3. attempts = 0
   - Initializes the attempt counter.

4. print(...)
   - Displays welcome messages.

5. while True:
   - Creates a loop that runs until the correct guess is made.

6. try:
   - Begins exception handling.

7. guess = int(input(...))
   - Reads and converts user input to an integer.

8. attempts += 1
   - Increases the attempt count.

9. if guess < secret_number:
   - Checks if the guess is too low.

10. elif guess > secret_number:
    - Checks if the guess is too high.

11. else:
    - Runs when the guess is correct.

12. break
    - Ends the game loop.

13. except ValueError:
    - Handles invalid input.

## Concepts Learned
- Variables
- User Input
- Loops
- Conditionals
- Exception Handling
- Random Module
- f-Strings

## Future Improvements
- Difficulty levels
- Score system
- High score tracking
- GUI using Tkinter
- Unit tests
README_Number_Guessing_Game.txt
Displaying README_Number_Guessing_Game.txt.
