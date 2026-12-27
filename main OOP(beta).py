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
		print("Total Salary = ", totalsalary)
		
	def printall(self):
		print("name = ", self.name)
		print("gender = ", self.gender)
		print("age = ", self.age)
		print("salary = ", self.salary)
		
hu1 = human("abdullah", 14, "male", 25000)
hu1.printall()

hu1.totalsalary(5000)

print("———————————————")

hu2 = human("moaz", 16, "male", 10000)
hu2.printall()

hu2.totalsalary(2000)

print("———————————————")

human.human_number()