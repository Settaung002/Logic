def ood_even_function():
    print("******Hello Welcome******")
    number = int(input("Enter U Number :"))
    if number % 2 == 0:
        return f"Your number {number} is Even Number"
    else:
        return f"Your number {number} is Odd Number"


print(ood_even_function())
