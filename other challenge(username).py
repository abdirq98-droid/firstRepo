from random import choice, randint

ERROR = "\033[1;31m"
TRUE = "\033[1;32m"
ZERO = "\033[0m"

names = [
	"aphoradi",
	"marten", 
	"yoki", 
	"madokrai", 
	"titomeen", 
	"pernightin", 
	"Monster", 
	"DARL", 
	"Zombie", 
	"K.I.L.L.E.R", 
	"Lord"
]

List1 = choice(names)
List2 = randint(0, 99999999)

try:
  List = int(input("اختر رقم: "))
except ValueError:
  print(f"\n{ERROR} ارقام فقط.{ZERO}")
else:
  username = f"{List1}{List2}"
  print(f"\n{TRUE} Your username: {username}{ZERO}")