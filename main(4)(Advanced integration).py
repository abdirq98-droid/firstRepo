import sys
import time
import json
from random import randint, choice

WHITE = "\033[1;29m"
ERROR = "\033[1;31m"
ERROR2 = "\033[4;31m"
TRUE = "\033[1;32m"
GOLD = "\033[1;33m"
BLUE = "\033[1;34m"
PURPLE = "\033[1;35m"
SKYBLUE = "\033[1;36m"
ZERO = "\033[0m"


def kick_out():
	print(f"\n{ERROR}[-] خطأ! {ZERO}")
	time.sleep(3)
	sys.exit()


print(f"\n{SKYBLUE}[…] شروط إنشاء كلمة مرور: {ZERO}")
print(f"\n{SKYBLUE}[…]1. لا تقل عن 8 حروف. {ZERO}")
print(f"\n{SKYBLUE}[…]2. تحتوي على حرف صغير واحد على الأقل.{ZERO}")
print(f"\n{SKYBLUE}[…]3. حرف كبير واحد على الأقل.{ZERO}")
print(f"\n{SKYBLUE}[…]4. رقم واحد على الأقل.{ZERO}")
print(f"\n{SKYBLUE}[…]5. رمز خاص واحد على الأقل(@#$_&-+=°^.¥€…?!¢£©%){ZERO}")
print()
print(f"\n{SKYBLUE}[…] شروط إنشاء اسم مستخدم: ")
print("\n[…] 1. لا يقل عن 4 حروف.")
print(f"\n[…] 2. لا يحتوي على فراغات.{ZERO}")
print()

special_char = "@#$_&-+=°^¥€.?!…¢£©%"

ListName = [
	"tantom",
	"bareel",
	"casil",
	"Mynal",
	"drouned",
	"intanti"
]

ListsName = choice(ListName)
ListsNumber = randint(1, 999999)
print(f"\n{TRUE}[+] إسم مقترح: {ListsName}{ListsNumber}{ZERO}")

while True:
	username = input(f"\n{WHITE}[…] أنشئ اسم مستخدم: {ZERO}").strip().upper()

	if len(username) < 4 or " " in username:
		print(f"\n{ERROR2}[-] اسم المستخدم يحتوي على 3 حروف فقط او مسافة! {ZERO}")
		kick_out()

	password = input(f"\n{WHITE}[…] أنشئ كلمة مرور: {ZERO}")

	l_p = len(password) >= 8
	th_upper = False
	th_lower = False
	th_digit = False
	th_special = False

	for char in password:
		if char.isupper():
			th_upper = True
		elif char.islower():
			th_lower = True
		elif char.isdigit():
			th_digit = True
		elif char in special_char:
			th_special = True

	if l_p and th_upper and th_lower and th_digit and th_special:
		print(f"\n{TRUE}[+] كلمة مرور مستوفية للشروط. {ZERO}")
		break

	print(f"\n{ERROR}[-] كلمة مرور غير مستوفية للشروط، تأكد من أن: {ZERO}")
	if not l_p:
		print(f"\n{ERROR2}[-]– كلمة المرور لا تقل عن 8 أحرف.{ZERO}")
	if not th_upper:
		print(f"\n{ERROR2}[-]– كلمة المرور تحوي حرف كبير.{ZERO}")
	if not th_lower:
		print(f"\n{ERROR2}[-]– كلمة المرور تحوي حرف صغير.{ZERO}")
	if not th_digit:
		print(f"\n{ERROR2}[-]– كلمة المرور تحوي رقم.{ZERO}")
	if not th_special:
		print(f"\n{ERROR2}[-]– كلمة المرور تحوي رمز خاص.{ZERO}")

print("—————————————————")

total_profit = 0
items_count = 0

while True:
	print(f"\n{TRUE} |———| تم فتح النظام |———|{ZERO}")
	print(f"\n{PURPLE} 1. إضافة مادة وعرض ربح.{ZERO}")
	print(f"\n{PURPLE} 2. عرض الصافي الإجمالي.{ZERO}")
	print(f"\n{PURPLE}3. عرض التوقعات المالية.{ZERO}")
	print(f"\n{PURPLE}4. خروج / Exit.{ZERO}")

	menu_choice = input(f"\n{GOLD}[*] اختر رقم(1/2/3/4): {ZERO}").strip()

	if menu_choice == "1":
		item = input("أدخل إسم المادة: ")
		try:
			buy = float(input("أدخل سعر الشراء(سعر المادة): "))
			sell = float(input("أدخل سعر البيع(بيع المادة): "))
		except ValueError:
			print(f"\n{ERROR2}[-] يرجى استخدام ارقام بدون حروف..{ZERO}")
			continue

		profit = sell - buy
		total_profit += profit
		items_count += 1

		filename = "Profile.json"
		try:
			with open(filename, "r", encoding="utf-8") as file:
				records = json.load(file)
		except (FileNotFoundError, json.JSONDecodeError):
			records = []

		data = {
			"username": username,
			"password": password,
			"name_item": item,
			"buy_price": buy,
			"sell_price": sell,
			"profit": profit,
			"createdAt": time.strftime("%Y-%m-%d %H:%M:%S")
		}

		records.append(data)

		with open(filename, "w", encoding="utf-8") as file:
			json.dump(records, file, indent=4, ensure_ascii=False)

		if profit > 0:
			print(f"\n{TRUE}[+] إجمالي ربح المادة ({item}) هو: {profit}{ZERO}")
		elif profit < 0:
			print(f"\n{ERROR}[!] خسارة في الربح: {profit}{ZERO}")
		else:
			print(f"\n{GOLD}[=] لا يوجد ربح ولا خسارة = {profit}{ZERO}")

		print(f"\n{TRUE}[+] تم حفظ البيانات في Profile.json{ZERO}")

	elif menu_choice == "2":
		if total_profit > 0:
			print(f"\n{TRUE}[+] الصافي الإجمالي للربح هو: {total_profit}{ZERO}")
		elif total_profit < 0:
			print(f"\n{ERROR}[!] الصافي الإجمالي للخسارة هو: {total_profit}{ZERO}")
		else:
			print(f"\n{WHITE}[=] الصافي الإجمالي للربح والخسارة هو: {total_profit}{ZERO}")

	elif menu_choice == "3":
		if items_count > 0:
			avg_profit = total_profit / items_count
			print(f"\n{WHITE} ––– تحليل التوقعات المالية المستقبلية 📊 –––{ZERO}")
			print(f"\n{SKYBLUE}[i] عدد العمليات المسجلة: {items_count}{ZERO}")
			print(f"\n{SKYBLUE}[i] متوسط الربح لكل قطعة: {avg_profit:.2f}{ZERO}")
			print("––––––––––––––––––––––––––––––––––––––––––")
			print(f"\n{TRUE}[+] التوقع بعد 10 عمليات بيع قادمة: +{avg_profit * 10:.2f}{ZERO}")
			print(f"\n{TRUE}[+] التوقع بعد 50 عملية بيع قادمة: +{avg_profit * 50:.2f}{ZERO}")
			print(f"\n{TRUE}[+] التوقع بعد 100 عملية بيع قادمة: +{avg_profit * 100:.2f}{ZERO}")
		else:
			print(f"\n{ERROR2}[!] لا تتوفر بيانات كافية للتوقع! قم بإضافة مواد أولاً..{ZERO}")

	elif menu_choice == "4":
		print(f"\n{PURPLE}[§] تم إغلاق البرنامج بنجاح..{ZERO}")
		break

	else:
		print(f"\n{ERROR2}[!] خيار غير صحيح! يرجى الاختيار بين 1..2..3..4{ZERO}")
