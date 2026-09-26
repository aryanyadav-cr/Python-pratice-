# Python compound interest calculation

principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter your principal amount: "))
    if principle < 0:
        print("Principal can't be less than 0")
    else:
        break

while True:
    rate = float(input("Enter your rate (%): "))
    if rate < 0:
        print("Rate can't be less than 0")
    else:
        break

while True:
    time = float(input("Enter time (years): "))
    if time < 0:
        print("Time can't be less than 0")
    else:
        break

total = principle * pow((1 + rate / 100), time)

print(f"Balance after {time} year/s: Rs {total:.2f}")