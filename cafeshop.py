menu = {
    "latte":120,
    "americano":110,
    "espresso":90,
    "cappuccino":130.5,
    "mocha":150,
    "cortado":145,
    "lungo":125.5
}

cart=[]
total=0

def printmenu():
    print("--------MENU--------")
    for key, value in menu.items():
        print(f"{key:10}: {value:.2f} TL")
    print("--------------------")

def add_item_to_cart(cart,total,menu):
    while True:
        food = input("Enter the food to the cart: (q to quit): ")
        if food=="q":
            print("--------CART--------")
            print("In the cart:")
            for x in cart:
                print(x)
        
            print_total(total)
            print("--------------------")
            break
        elif menu.get(food) is not None:
            cart.append(food)
            total+=menu.get(food)
def print_total(total):
    print(f"Total cost: {total} TL")

printmenu()
add_item_to_cart(cart,total,menu)



    