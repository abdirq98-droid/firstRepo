from comments_OOP import YELLOW, GREEN, BLUE, RESET
class Car:
	
	car_num = 0
	@classmethod
	
	def car_number(cls):
		print(f"\n{YELLOW}number of cars:{RESET}", cls.car_num)
		
	def __init__(self, name, speed, increase_speed, color, max_speed=200):
		self.name = name
		self.speed = speed
		self.increase_speed = increase_speed
		self.color = color
		self.max_speed = max_speed
		Car.car_num += 1
		
	def printall(self):
		print(f"\n{YELLOW}name:{RESET}", self.name)
		print(f"\n{YELLOW}speed:{RESET}", self.speed)
		print(f"\n{YELLOW}increase speed:{RESET}", self.increase_speed)
		print(f"\n{YELLOW}color:{RESET}", self.color)
	
	def accelerate(self):
		if self.speed + self.increase_speed <= self.max_speed:
			self.speed += self.increase_speed
			print(f"\n{YELLOW}{self.name} New Speed:{RESET}", self.speed)
		else:
			self.speed = self.max_speed
			print(f"\n{YELLOW}{self.name} reached max speed:{RESET}", self.speed)
car1 = Car("Lamborghini", 70, 50, "Yellow")
car1.printall()
car1.accelerate()

print("—————————————————")

car2 = Car("Corola", 60, 20, "Green")
car2.printall()
car2.accelerate()

print("—————————————————")

car3 = Car("Ferrari", 80, 16, "Blue")
car3.printall()
car3.accelerate()

print("—————————————————")

car4 = Car("Kia", 75, 35, "Purple")
car4.printall()
car4.accelerate()

print("—————————————————")

Car.car_number()