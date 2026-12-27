class human:
	
	human_num = 0
	@classmethod
	
	def human_number(cls):
		print("human count = ", cls.human_num)
	
	def __init__(self, name, age, gender, salary):
		self.name = name
		self.age = age
		self.gender = gender
		self.salary = salary
		human.human_num += 1
		
	def totalsalary(self, target):
		totalsalary = self.salary + target
		print("total salary = ", totalsalary)
		
	def printall(self):
		print("name human = ", self.name)
		print("gender human = ", self.gender)
		print("age human = ", self.age)
		print("salary human = ", self.salary)
		
	@staticmethod
	
	def information():
		print("1.............................")
		print("2.............................")
		print("3.............................")
		
hu1 = human("abdullah", 14, "male", 25000)
hu1.printall()

hu1.totalsalary(3000)

print(" ")

hu2  = human("moaz", 16, "male", 12000)
hu2.printall()

hu2.totalsalary(3000)

print(" ")

human.human_number()

print(" ")

human.information()