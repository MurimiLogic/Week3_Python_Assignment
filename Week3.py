#the main function description
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        discount_amount = price * (discount_percent / 100)
        return price - discount_amount
    else:
        return price

#Get user input
def main():
    try:
        original_price = float(input("Enter the original price: "))
        discount_percent = float(input("Enter the discount in %: "))
        final_price = calculate_discount(original_price, discount_percent)
        print(f"The final price is: ${final_price:.2f}")
    except ValueError:
        print("Please enter valid numbers.")
#to ensure script is run directly
if __name__ == "__main__":
    main()