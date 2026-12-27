import json

GREEN = "\033[1;32m"
YELLOW = "\033[1;33m"
RED = "\033[1;31m"
RESET = "\033[0m"

name = input("اكتب اسمك هنا: ")
total_profit = 0

while True:
    print("\n——— تم فتح قائمة النظام ———")
    print("1. إضافة مادة وحساب الربح")
    print("2. عرض الصافي الإجمالي")
    print("3. عرض التوقعات المالية")
    print("4. خروج")
    
    choice = input("اختار رقم من القائمة: ")
    
    if choice == "1":
        item = input("اكتب اسم المادة: ")
        try:
            buy = float(input("سعر الشراء: "))
            sell = float(input("سعر البيع: "))
            
            profit = sell - buy
            total_profit += profit
            
            data = {
                "name_item": item,
                "buy_price": buy,
                "sell_price": sell,
                "profit": profit
            }
            
            with open("sales.json", "w") as file:
                json.dump(data, file, indent=4)
                
            if profit > 0:
                print(f"\n{GREEN}[+] إجمالي ربح المادة {item} = {profit}{RESET}")
            elif profit < 0:
                print(f"\n{RED}[!] خسارة في الربح: {profit}{RESET}")
            else:
                print(f"\n{YELLOW}[=] لا يوجد ربح ولا خسارة = {profit}{RESET}")
                
            print(f"{GREEN}[✓] تم حفظ البيانات في sales.json{RESET}")
            
        except ValueError:
            print(f"\n{RED}[!] يرجى استخدام أرقام فقط للسعر!{RESET}")

    elif choice == "2":
        if total_profit > 0:
            print(f"\n{GREEN}[+] الصافي الإجمالي للأرباح: {total_profit}{RESET}")
        elif total_profit < 0:
            print(f"\n{RED}[!] الصافي الإجمالي للخسارة: {total_profit}{RESET}")
        else:
            print(f"\n{YELLOW}[=] الصافي الإجمالي للربح والخسارة: (0){RESET}")

    elif choice == "3":
        print(f"\n{YELLOW}[...] ميزة التوقعات المالية قيد التطوير..{RESET}")

    elif choice == "4":
        print(f"\n{GREEN}[e] تم إغلاق البرنامج..{RESET}")
        break

    else:
        print(f"\n{RED}[-] خيار غير صحيح، يرجى الاختيار بين 1/2/3/4{RESET}")
        