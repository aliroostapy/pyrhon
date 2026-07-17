# لیست اولیه غذاها (نام غذا، قیمت)
menu = [
    ["پیتزا", 250000],
    ["همبرگر", 180000],
    ["کباب", 320000],
    ["سالاد", 90000],
    ["سیب زمینی", 80000]
]

while True:
    # نمایش گزینه‌های منو
    print("\n1- نمایش منوی غذا")
    print("2- جستجوی غذا")
    print("3- اضافه کردن غذا")
    print("4- حذف غذا")
    print("5- نمایش قیمت یک غذا")
    print("6- خروج")
    
    choice = int(input("یک گزینه را انتخاب کنید (1 تا 6): "))
    
    # گزینه ۱: نمایش همه غذاها و قیمت‌ها
    if choice == 1:
        print("\nمنوی غذاها:")
        i = 0
        while i < len(menu):
            print("نام غذا:", menu[i][0], "| قیمت:", menu[i][1])
            i = i + 1
            
    # گزینه ۲: جستجوی غذا
    elif choice == 2:
        search_name = input("نام غذا را برای جستجو وارد کنید: ")
        found = False
        i = 0
        while i < len(menu):
            if menu[i][0] == search_name:
                print("غذا پیدا شد -> نام:", menu[i][0], "| قیمت:", menu[i][1])
                found = True
                break
            i = i + 1
        if found == False:
            print("غذا پیدا نشد")
            
    # گزینه ۳: اضافه کردن غذای جدید
    elif choice == 3:
        new_name = input("نام غذای جدید را وارد کنید: ")
        new_price = int(input("قیمت غذای جدید را وارد کنید: "))
        menu.append([new_name, new_price])
        print("غذا اضافه شد")
        
    # گزینه ۴: حذف غذا
    elif choice == 4:
        delete_name = input("نام غذایی که می‌خواهید حذف کنید را وارد کنید: ")
        found = False
        i = 0
        while i < len(menu):
            if menu[i][0] == delete_name:
                menu.pop(i) # حذف غذا از لیست
                print("غذا با موفقیت حذف شد")
                found = True
                break
            i = i + 1
        if found == False:
            print("غذا پیدا نشد")
            
    # گزینه ۵: نمایش قیمت یک غذا
    elif choice == 5:
        search_name = input("نام غذا را وارد کنید تا قیمت آن را ببینید: ")
        found = False
        i = 0
        while i < len(menu):
            if menu[i][0] == search_name:
                print("قیمت غذا:", menu[i][1])
                found = True
                break
            i = i + 1
        if found == False:
            print("غذا پیدا نشد")
            
    # گزینه ۶: خروج از برنامه
    elif choice == 6:
        print("برنامه پایان یافت.")
        break
        
    else:
        print("عدد نامعتبر است! لطفاً عددی بین 1 تا 6 وارد کنید.")