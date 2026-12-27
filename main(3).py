from comments import RED, GREEN, YELLOW, DARK_RED, DARK_GREEN, DARK_YELLOW, SKY_BLUE, DARK_SKY_BLUE, WHITE, PURPLE, RESET

import json
															#هنا نبدأ نحط المتغيرات

name = input(f"\n{WHITE}[•] أدخل اسمك هنا: ")
total_profit = 0
items_count = 0

															#وهنا نبدأ بحلقة التكرار(Loop)
while True:
	print(f"\n{WHITE} ––– تم فتح النظام –––{RESET}")
	print("1. إضافة مادة وعرض الربح.")
	print("2. عرض الصافي الإجمالي.")
	print("3. عرض التوقعات المالية")
	print("4. خروج")
	
	choice = input(f"\n{SKY_BLUE} اختر رقم من القائمة(1)(2)(3)(4):{RESET}")
	
																#وهنا نبدأ بالشرطيات
	if choice == "1":
		item = input("أدخل أسم المادة: ")
		try:
			buy = float(input("سعر الشراء: "))
			sell = float(input("سعر البيع: "))
													#هسة نبدأ  بـ قيمة المتغيرات والحساب	
			profit = sell - buy
			total_profit += profit
			items_count += 1
			
													#وهنا البيانات(data)
			data = {
			"name_item": item,
			"buy_price": buy,
			"sell_price": sell,
			"profit": profit
			}
								#هنا نحط الأمر اللي يفتح الملف او يسوي  ملف جديد
								
			with open("sales.json", "w") as file:
				json.dump(data, file, indent=4)
				
			if profit > 0:
				print(f"\n{GREEN}[+] إجمالي ربح المادة ({item}) هو: {profit}{RESET}")
			
			elif profit < 0:
				print(f"\n{RED}[!] خسارة في الربح: {profit}{RESET}")
				
			else:
				print(f"\n{DARK_YELLOW}[=] لا يوجد ربح ولا خسارة = {profit}{RESET}")
				
			print(f"\n{GREEN}[+] تم حفظ البيانات في sales.json.")
			
		except ValueError:
			print(f"\n{DARK_RED}[-] يرجى استخدام ارقام بدون حروف..{RESET}")
			
	elif choice == "2":
		if total_profit > 0:
			print(f"\n{GREEN}[+] الصافي الإجمالي للربح هو: {total_profit}{RESET}")
			
		elif total_profit < 0:
			print(f"\n{RED}[!] الصافي الإجمالي للخسارة هو: {total_profit}{RESET}")
			
		else:
			print(f"\n{WHITE}[=] الصافي الإجمالي للربح والخسارة هو: {total_profit}{RESET}")
			
	elif choice == "3":
		if items_count > 0:
			avg_profit = total_profit / items_count
			print(f"\n{WHITE} ––– تحليل التوقعات المالية المستقبلية 📊 –––{RESET}")
			print(f"\n{SKY_BLUE}[i] عدد العمليات المسجلة: {items_count}{RESET}")
			print(f"\n{SKY_BLUE}[i] متوسط الربح لكل قطعة: {avg_profit: .2f}{RESET}")
			print("––––––––––––––––––––––––––––––––––––––––––")
			print(f"\n{GREEN}[+] التوقع بعد 10 عمليات بيع قادمة: +{avg_profit * 10: .2f}{RESET}")
			print(f"\n{GREEN}[+] التوقع بعد 50 عملية بيع قادمة: +{avg_profit * 50: .2f}{RESET}")
			print(f"\n{GREEN}[+] التوقع بعد 100 عملية بيع قادمة: +{avg_profit * 100: .2f}{RESET}")
		else:
			print(f"\n{DARK_RED}[!] لا تتوفر بيانات كافية للتوقع! قم بإضافة مواد أولاً..{RESET}")
		
	elif choice == "4":
		print(f"\n{PURPLE}[§] تم إغلاق البرنامج بنجاح يا {name}.{RESET}")
		break #هنا أمر التوقّف مال البرنامج
		
	else:
		print(f"\n{DARK_RED}[!] خيار غير صحيح! يرجى الاختيار بين 1..2..3..4{RESET}")