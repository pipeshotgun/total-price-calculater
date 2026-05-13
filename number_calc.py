def calculate_total(price):
    tax  = 0.09
    final_price = price + (price * tax)
    return final_price
cart_price = [10.99,24.45,40.00,15.75,30.25]

grand_total = 0
for price in cart_price:
    total = calculate_total(price)
    print(f"Price after tax: ${total:.2f}")
    grand_total += total
print(f'{grand_total:.2f} this is the final ammount')  
