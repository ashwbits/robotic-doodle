w = float(input("Enter your weight in kilograms :"))
h = float(input("Enter your height in meters :"))

b = (w)/(h**2)

if b <= 18.5:
    print("Your are underweight")
elif b > 18.5 and b <= 24.9:
    print("Your weight is normal")
elif b >= 25 and b <= 29.9:
    print("Your overweight and you need to exercise more")
elif b >= 30:
    print("Your obese are you need to do way more physical activity")
