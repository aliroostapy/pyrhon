menu = [
    ["pizza", 180],
    ["hamburger", 120],
    ["joje kabab", 150],
    ["Ghormeh Sabzi", 110],
    ["Salad", 50]
]

while True:
    print("\n--- meno restoran ---")
    print("1 --- neshan dadan meno gaza")
    print("2 --- jostejo ghaza")
    print("3 --- ezafe kardan gaza")
    print("4 --- hazfe chaza ")
    print("5 --- nameyesh geymat yek ghaza")
    print("6 --- khoroje")
    
    choice = input("yek ghaza ra az 1-6 entkhab konid: ")
    
    # --- Gozine 1: Namayeshe meno ---
    if choice == "1":
        print("\n--- Menuye Ghazaha ---")
        print(menu)
        
    # --- Gozine 2: Jostejooye ghaza ---
    elif choice == "2":
        name = input("Name ghaza ra vared konid: ")
        price = int(input("Gheymate ghaza ra vared konid: "))
        
        # Check kardane voojoode kolle ghabe [name, price] dar list
        if [name, price] in menu:
            print(f"Ghaza peyda shod: {[name, price]}")
        else:
            print("Ghaza peyda nashod")
            
    # --- Gozine 3: Ezafe kardane ghaza ---
    elif choice == "3":
        new_name = input("Name ghazaye jadid: ")
        new_price = int(input("Gheymate ghazaye jadid: "))
        
        # Append kardane yek liste jadid be liste asli
        menu.append([new_name, new_price])
        print("Ghaza ezafe shod")
        
    # --- Gozine 4: Hazfe ghaza ---
    elif choice == "4":
        del_name = input("Name ghazayi ke mikhahid hazf konid: ")
        del_price = int(input("Gheymate an ra vared konid: "))
        
        if [del_name, del_price] in menu:
            # Hazfe mostaghim ba remove az ruye esm va gheymat
            menu.remove([del_name, del_price])
            print("Ghaza ba movafaghiat hazf shod")
        else:
            print("Ghaza peyda nashod")
            
    # --- Gozine 5: Namayeshe gheymate yek ghaza ---
    elif choice == "5":
        target_name = input("Name ghaza: ")
        target_price = int(input("Gheymatash ra vared konid: "))
        
        if [target_name, target_price] in menu:
            print(f"Gheymate in ghaza: {target_price} Hezar Toman")
        else:
            print("Ghaza peyda nashod")
            
    # --- Gozine 6: Khorooj ---
    elif choice == "6":
        print("Barname payan yaft. Khaste nabashid!")
        break
        
    else:
        print("Gozine eshtebah ast! Adadi bein 1 ta 6 vared konid.")
