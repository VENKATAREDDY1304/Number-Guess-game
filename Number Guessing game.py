import random
secret_number = random.randint(1,100)
attempts = 0
print("Welcome to the NGG!")
print("I'M thinking of a number Between 1 to 100")
while True:
	try:
		guess = int(input("enter your Guess: "))
		attempts +=1
		if guess < secret_number:
			print(" Too low! Try again.")
		elif guess > secret_number:
			print("Too High! Try again.")
		else:
			print(f"Congratulations! you Guessed the number{secret_number}.")
			print(f"Total attempts:{attempts}")
			break
	except ValueError:
		print("Please enter a valid integer.")
