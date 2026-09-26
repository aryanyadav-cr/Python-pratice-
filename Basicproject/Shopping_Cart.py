#Shopping cart program

foods=[]
prices=[]
total=0
while True:
    food = input("Enter food you buy (q or quit): ")
    if food.lower()== "q":
        break
    else:
        price=float(input("Enter the price of food: "))
        foods.append(food)
        prices.append(price)
print("__________Your Cart__________")

for food in foods:
    print(food, end=" ")

for price in prices:
    total+=price

print()
print(f"Your Total is: Rs{total}")
