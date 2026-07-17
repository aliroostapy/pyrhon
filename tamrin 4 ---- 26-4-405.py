# ۱. ساخت لیست تودرتو برای ۶ کتاب اولیه طبق الگو: [Name, Page, Genre]
library = [
    ["Shahnameh", 500, "Epic"],
    ["Boof-e Koor", 120, "Drama"],
    ["Kelider", 900, "Fiction"],
    ["Hafez", 300, "Poetry"],
    ["Sherlock", 250, "Mystery"],
    ["Dracula", 400, "Horror"]
]

while True:
    print("\n--- System Modiriate Ketabhaneh ---")
    print("1 --- Namayeshe Ketabha")
    print("2 --- Jostejooye Ketab")
    print("3 --- Ezafe Kardane Ketab")
    print("4 --- Hazfe Ketab")
    print("5 --- Namayeshe Genri Ketab")
    print("6 --- Khorooj")
    
    choice = input("Lotfan yek gozine ra az 1-6 entkhab konid: ")
    
    # --- Gozine 1: Namayeshe Ketabha ---
    if choice == "1":
        print("\n--- Liste Ketabha ---")
        # کل لیست تودرتو را یک‌جا چاپ میکنیم (مثل نمونه‌های قبل)
        print(library)
        
    # --- Gozine 2: Jostejooye Ketab ---
    elif choice == "2":
        name = input("Name ketab: ")
        page = int(input("Tadade safeh: "))
        genre = input("Genre ketab: ")
        
        # بررسی وجود کل بسته کتاب در لیست اصلی
        if [name, page, genre] in library:
            print(f"Ketab peyda shod: {[name, page, genre]}")
        else:
            print("Ketab peyda nashod")
            
    # --- Gozine 3: Ezafe Kardane Ketab ---
    elif choice == "3":
        new_name = input("Name ketabe jadid: ")
        new_page = int(input("Tadade safeh ketabe jadid: "))
        new_genre = input("Genre ketabe jadid: ")
        
        # با متد append یک لیست ۳ عضوی جدید اضافه میکنیم
        library.append([new_name, new_page, new_genre])
        print("Ketab ba movafaghiat ezafe shod")
        
    # --- Gozine 4: Hazfe Ketab ---
    elif choice == "4":
        del_name = input("Name ketabi ke mikhahid hazf konid: ")
        del_page = int(input("Tadade safeh an ra vared konid: "))
        del_genre = input("Genre an ra vared konid: ")
        
        if [del_name, del_page, del_genre] in library:
            # حذف مستقیم کل بسته کتاب با متد remove
            library.remove([del_name, del_page, del_genre])
            print("Ketab ba movafaghiat hazf shod")
        else:
            print("Ketab peyda nashod")
            
    # --- Gozine 5: Namayeshe Genri Ketab ---
    elif choice == "5":
        target_name = input("Name ketab: ")
        target_page = int(input("Tadade safeh: "))
        target_genre = input("Genre ketab: ")
        
        if [target_name, target_page, target_genre] in library:
            # فقط ژانر کتاب را چاپ میکنیم
            print(f"Genre in ketab: {target_genre}")
        else:
            print("Ketab peyda nashod")
            
    # --- Gozine 6: Khorooj ---
    elif choice == "6":
        print("Barname payan yaft. Khaste nabashid!")
        break
        
    else:
        print("Gozine eshtebah ast! Adadi bein 1 ta 6 vared konid.")
