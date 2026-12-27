from comments import WHITE, RED, DARK_RED, GREEN, YELLOW, SKY_BLUE, PURPLE, RESET

import getpass
import sys
import time

data_entered_1 = False
data_entered_2 = False

def kick_out():
	print(f"\n{DARK_RED}[!] حدث خطأ!{RESET}")
	time.sleep(3)
	sys.exit()
		
def sys_exit_out():
	print(f"\n{RED}[!] أحسبلك اصابعي لو شنو؟!{RESET}")
	time.sleep(3)
	sys.exit()
	
while True:
	print(f"\n{PURPLE}~~~ تم فتح النظام ~~~{RESET}")
	print("1. كتابة الإسم والعمر")
	print("2. كتابة الطول والوزن")
	print("3. مجموع الدخول")
	print("4. خروج")
	
	Choice  = input(f"\n{SKY_BLUE}[waiting..] اختر أحد الأرقام: 1، 2، 3، 4. ثم اضغط 'Enter'{RESET}")
	
	if not Choice.strip():
		sys_exit_out()
		
	if Choice == "1":
		name = input(f"\n{PURPLE}[*] اكتب اسمك هنا: {RESET}")
		if not name.strip():
			sys_exit_out()
			
		try:
			age_input = input(f"\n{PURPLE}[*] اكتب عمرك هنا: {RESET}")
			if not age_input.strip():
				sys_exit_out()
			age = int(age_input)
			data_entered_1 = True
			
		except ValueError:
			print(f"\n{DARK_RED}[!] يرجى استخدام الأرقام وليس الحروف.{RESET}")
	
	elif Choice == "2":
		try:
			height_input = input(f"\n{PURPLE}[*] أدخل طولك: ")
			if not height_input.strip():
				sys_exit_out()
			Height = int(height_input)
			
			weight_input = input(f"\n{PURPLE}[*] أدخل وزنك: ")
			if not weight_input.strip():
				sys_exit_out()
			Weight = int(weight_input)
			
			data_entered_2 = True
				
		except ValueError:
			print(f"\n{DARK_RED}[!] يرجى استخدام الأرقام وليس الحروف.{RESET}")
			
	elif Choice == "3":
			
		if not data_entered_1 and not data_entered_2:
			print(f"\n{RED}[!] اذا بعدك حتى ما كتبت عمر او طول او وزن، شتريدني احسبلك؟{RESET}")
		
		elif not data_entered_1:
			print(f"\n{YELLOW}[-] كتبت الطول والوزن، ناقصك بعد العمر.{RESET}")
		elif not data_entered_2:
			print(f"\n{YELLOW}[-] بعد! ناقصك الطول والوزن وكاتب بس العمر.{RESET}")
		else:
			Total = age + Height + Weight
			
			if  Total == 240:
				print(f"\n{GREEN}[+] گوم اقرة يا {name}!{RESET}")
			
			else:
				print(f"\n{RED}[!] اطلع برة يا ***!!{RESET}")
			
	elif Choice == "4":
		print(f"\n{YELLOW}[✓] تم الخروج من النظام بنجاح.{RESET}")
		break
		
	else:
		kick_out()