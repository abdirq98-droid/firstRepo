try:
	n1 = float(input("اكتب الرقم الأول: "))
	choice = input("اكتب العملية(*, +, -, /): ")
	n2 = float(input("اكتب الرقم الثاني: "))

	if choice == "+":
		print(n1 + n2)
	
	elif choice == "-":
		print(n1 - n2)
	
	elif choice == "*":
		print(n1 * n2)
		
	elif choice == "/":
		if n2 == 0:
			print("أي عدد مقسوم على 0 = غير معروف")
		else:
			print(n1 / n2)
	
	else:
		print("خيار غير صحيح، يرجى اختيار *, +, -, /.")

except ValueError:
	print("يرجى كتابة الأرقام وليس الحروف..")