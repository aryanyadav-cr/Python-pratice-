theater_menu = {
    "Popcorn": 150,
    "Cold Drink": 80,
    "Nachos": 120,
    "Burger": 180,
    "Pizza": 250,
    "Water": 40
}
cart = []
total=0
for key, value in theater_menu.items():
    print(f"{key:10} : Rs:{value:.2f}")

print("--------------------------------")

while True:
    food = input("Enter the you want(q or quit): ")
    if food=="q":
        break
    elif theater_menu.get(food) is not None:
        cart.append(food)
print("--------Your Order--------")
for food in cart:
    total+= theater_menu.get(food)
    print(food , end=" ")
print()

print(f"It's Your Total: Rs{total:.2f}")

