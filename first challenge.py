import random
from random import randint

FALSE = "\033[1;31m"
TRUE = "\033[1;32m"
ZERO = "\033[0m"

points = 0

for roundNumber in range(5):
	num1 = randint(1, 20)
	num2 = randint(1, 10)
	correctAnswer = num1 * num2

	try:
		answer = int(input(f"{num1} * {num2} = "))
	except ValueError:
		print(f"\n{FALSE} • أرقام فقط.{ZERO}")
	
	if answer == correctAnswer:
		print(f"\n{TRUE} • إجابة صحيحة {ZERO}")
		points += 1
	
	else:
		print(f"\n{FALSE} • إجابة خاطئة {ZERO}")
		points += 0

if points >= 3:
	print(f"\n{TRUE}[+] لديك {points} نقاط، فزت.{ZERO}")
	
else:
	print(f"\n{FALSE}[-] لديك {points} نقاط، خسرت.{ZERO}")

	