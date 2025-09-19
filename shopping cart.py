# shopping cart thing algajfsakljdf

#item = input("yuh type in an item you wanna buy cuh")

#price = float(input("how much is ts cuh"))

#quantity = int(input('how many u buying br"'))

#total = price * quantity

#print(f"yo fatahh bought {quantity} {item}/s")

#print(f"you paying {total} dollars or whatever currency idk")

def shopping_cart():
    cart = []
    while True:
        print("1. Add an item to cart")
        print("2. Remove an item from cart")
        print("3. View shopping cart")
        print("4. Quit shopping")
        choice = input("pick an option gng:  ")
        if choice == "1":
            item = input("yuh what the item name?:  ")
            price = float(input("yuh what the item price? USD btw:  "))
            amount = int(input("how many you buying bro:  "))
            total = amount * price
            amount = str(amount)
            price = str(price)
            item_info = f"{amount} {item}/s ({total}$)"
            cart.append(item_info)
            print(f"So u bought {item_info}")
        elif choice == "2":
            print("Remove an item cuh make sure to provide the following details: (make sure to copy exactly what the prompt says)")
            item_info = input("[amount] [item name]/s ([total]$):  ")
            if item_info in cart:
                cart.remove(item_info)
            else:
                print("shi might not exist or you might typed it in wrong cuh")
        elif choice == "3":
            for item_info in cart:
                print(f"You bought {item_info}")
            print("you do the math im too lazy lol also if u dont see nun your broke bum bought nothing")  
        elif choice == "4":
            break
        else:
            print("Invalid option")

shopping_cart()