import json

GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
RESET = "\033[0m"

name = input("اكتب اسمك هنا: ")

while True:
	print("\n——— تم فتح قائمة النظام ———")
	print("1. إضافة مادة وحساب الربح")
	print("2. عرض التوقعات المالية")
	print("3. خروج")
	
	choice = input("اختار رقم من القائمة: ")
	
	if choice == "1":
		item = input("اكتب اسم المادة: ")
		buy = float(input("سعر الشراء: "))
		sell = float(input("سعر البيع: "))
		
		profit = sell - buy
		
		data = {
				"name_item": item,
				"buy_price": buy,
				"sell_price": sell,
				"profit": profit
		}
		
		with open("sales.json", "w") as file:
			json.dump(data, file, indent=4)
			
			print(f"\n{GREEN}[+] أهلاً يا {name}، الربح هو: {profit}{RESET}")
			print(f"{GREEN}[+] يا {name}، لقد تم حفظ البيانات في sales.json!{RESET}")
			
	elif choice == "2":
				print(f"\n{YELLOW}[-] ميزة التوقعات المالية قيد التطوير..{RESET}")
	elif choice == "3":
					print(f"\n{GREEN}[-] تم إغلاق البرنامج، مع السلامة.{RESET}")
					break
					
	else:
						print(f"\n{RED} خيار غير صحيح، يرجى الاختيار بين 1/2/3{RESET}")
						