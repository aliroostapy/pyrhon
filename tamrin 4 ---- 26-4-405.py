# لیست اولیه کتاب‌ها (نام کتاب، تعداد صفحه، ژانر)
books = [
    ["شاهنامه", 500, "حماسی"],
    ["بوستان", 250, "شعر"],
    ["گلستان", 200, "نثر"],
    ["هری پاتر", 400, "تخیلی"],
    ["شرلوک هلمز", 300, "جنایی"],
    ["شازده کوچولو", 120, "داستان"]
]

while True:
    # نمایش گزینه‌های منو
    print("\n1- نمایش کتاب‌ها")
    print("2- جستجوی کتاب")
    print("3- اضافه کردن کتاب")
    print("4- حذف کتاب")
    print("5- نمایش ژانر کتاب")
    print("6- خروج")
    
    choice = int(input("یک گزینه را انتخاب کنید (1 تا 6): "))
    
    # گزینه ۱: نمایش نام همه کتاب‌ها و ژانر آن‌ها
    if choice == 1:
        print("\nلیست کتاب‌ها:")
        i = 0
        while i < len(books):
            print("نام کتاب:", books[i][0], "| ژانر:", books[i][2])
            i = i + 1
            
    # گزینه ۲: جستجوی کتاب و نمایش اطلاعات کامل آن
    elif choice == 2:
        search_name = input("نام کتاب را برای جستجو وارد کنید: ")
        found = False
        i = 0
        while i < len(books):
            if books[i][0] == search_name:
                print("کتاب پیدا شد -> نام:", books[i][0], "| صفحات:", books[i][1], "| ژانر:", books[i][2])
                found = True
                break
            i = i + 1
        if found == False:
            print("کتاب پیدا نشد")
            
    # گزینه ۳: اضافه کردن کتاب جدید (نام، تعداد صفحه و ژانر)
    elif choice == 3:
        new_name = input("نام کتاب جدید را وارد کنید: ")
        new_pages = int(input("تعداد صفحات را وارد کنید: "))
        new_genre = input("ژانر کتاب را وارد کنید: ")
        books.append([new_name, new_pages, new_genre])
        print("کتاب با موفقیت اضافه شد")
        
    # گزینه ۴: حذف کتاب از لیست
    elif choice == 4:
        delete_name = input("نام کتابی که می‌خواهید حذف کنید را وارد کنید: ")
        found = False
        i = 0
        while i < len(books):
            if books[i][0] == delete_name:
                books.pop(i) # حذف کتاب از لیست
                print("کتاب با موفقیت حذف شد")
                found = True
                break
            i = i + 1
        if found == False:
            print("کتاب پیدا نشد")
            
    # گزینه ۵: دریافت نام کتاب و نمایش فقط ژانر آن
    elif choice == 5:
        search_name = input("نام کتاب را وارد کنید تا ژانر آن را ببینید: ")
        found = False
        i = 0
        while i < len(books):
            if books[i][0] == search_name:
                print("ژانر کتاب:", books[i][2])
                found = True
                break
            i = i + 1
        if found == False:
            print("کتاب پیدا نشد")
            
    # گزینه ۶: خروج از برنامه
    elif choice == 6:
        print("برنامه پایان یافت.")
        break
        
    else:
        print("عدد نامعتبر است! لطفاً عددی بین 1 تا 6 وارد کنید.")