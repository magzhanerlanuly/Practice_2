name = input("Enter customer name: ")
items_count = 0
subtotal = 0.0

while True:
    product = input("Enter product name (or 'done' to finish): ")
    if product.lower() == "done":
        break
    
    price = float(input("Enter price: "))
    subtotal = subtotal + price
    items_count = items_count + 1

print("\nCustomer: " + name.upper())
print("Items: " + str(items_count))
print("Subtotal " + str(subtotal) + " KZT")

if subtotal < 3000:
    tier = "No discount"
    discount_rate = 0.0
elif 3000 <= subtotal < 7000:
    tier = "5% discount"
    discount_rate = 0.05
else:
    tier = "15% discount"
    discount_rate = 0.15

discount_amount = subtotal * discount_rate
total = subtotal - discount_amount

print("\nDiscount tier")
print(tier)
print("Discount " + str(discount_amount) + " KZT")
print("Total: " + str(total) + " KZT")

print("\nName uppercase: " + name.upper())
print("Name lowercase: " + name.lower())
print("Name length: " + str(len(name)))

if len(name) > 5:
    print("Long name")
else:
    print("Short name")