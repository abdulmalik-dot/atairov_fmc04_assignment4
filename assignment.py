def read_amount(text):
    text = text.strip()
    if not text.isdigit():
        raise ValueError("amount must be a whole number")
    amount = int(text)
    if amount < 1 or amount > 6:
        raise ValueError("amount must be from 1 to 6")
    return amount


def sell(stock, product, amount):
    left = stock[product]
    if amount > left:
        raise ValueError(f"only {left} left")
    stock[product] = left - amount


def handle_line(stock, line):
    if line.count(":") != 1:
        raise ValueError("use the format 'product: amount'")
    name_part, amount_part = line.split(":")
    product = name_part.strip().lower()
    amount = read_amount(amount_part)
    sell(stock, product, amount)
    return product, amount


# Tests
assert read_amount(" 3 ") == 3
assert read_amount("6") == 6

test = {"racket": 5, "gloves": 6}
sell(test, "racket", 2)
assert test == {"racket": 3, "gloves": 6}

test = {"racket": 5, "gloves": 6}
assert handle_line(test, " Racket : 3") == ("racket", 3)
assert test == {"racket": 2, "gloves": 6}

# Program
stock = {"racket": 5, "gloves": 6, "cap": 8, "bottle": 4}
sold = {}
accepted = 0
rejected = 0

while True:
    line = input("Enter a sale: ")
    if line.strip().lower() == "done":
        break
    try:
        product, amount = handle_line(stock, line)
    except ValueError as error:
        rejected += 1
        print(f"{line} -> {error}")
    except KeyError as error:
        rejected += 1
        print(f"{line} -> unknown product {error}")
    else:
        sold[product] = sold.get(product, 0) + amount
        accepted += 1
        print(f"{line} -> sold")

print(f"Accepted sales: {accepted}")
print(f"Rejected sales: {rejected}")

if not sold:
    print("Sold: none")
else:
    print("Sold:")
    for product, amount in sold.items():
        print(f"  {product}: {amount}")

    best_product = None
    best_amount = 0
    for product, amount in sold.items():
        if amount > best_amount:
            best_product = product
            best_amount = amount
    print(f"Best seller: {best_product} ({best_amount} pieces)")

empty = [product for product, left in stock.items() if left == 0]
if empty:
    print(f"Out of stock: {', '.join(empty)}")
else:
    print("Out of stock: none")
