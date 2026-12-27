print("الشروط: ")
print("1. حرف كبير او صغير على الأقل.")
print("2. رمز واحد على الأقل مثل '؟!+-$#@×∆÷π√'")
print("3. رقم واحد على الأقل.")
print("4. طول الكلمة أكثر من 8.")

password = input("اكتب كلمة مرور: ")
	
l_p = len(password) >= 8
th_upper = False
th_lower = False
th_digit = False
th_special = False

special_chars = "*+-&_$#@()[]{}<؟!>/^=°•√π÷×§∆%‰℅"

for char in password:
	if char.isupper():
		th_upper = True
	elif char.islower():
		th_lower = True
	elif char.isdigit():
		th_digit = True
	elif char in special_chars:
		th_special = True
		
if l_p and th_upper and th_lower and th_digit and th_special:
	print("[+] كلمة المرور مستوفية للشروط")
else:
	print("[!] كلمة المرور ضعيفة. تأكد من: ")
	if not l_p:
		print("– أن تكون كلمة المرور أطول من 8 حروف وأرقام ورموز.")
	if not th_upper:
		print("– أن تكون هناك حروف كبيرة في كلمة المرور.")
	if not th_lower:
		print("– أن تكون هناك حروف صغيرة في كلمة المرور.")
	if not th_digit:
		print("– أن تكون هناك رقم في كلمة المرور.")
	if not th_special:
		print("– أن تكون هناك رموز في كلمة المرور")