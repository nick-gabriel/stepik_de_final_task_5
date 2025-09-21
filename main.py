def total_revenue(purchases):
    total = 0
    c = 0
    for purchase in range(1, len(purchases) + 1):
        total += purchases[c]["price"] * purchases[c]["quantity"]
        c += 1
    return f"Общая выручка: {total}"


def items_by_category(purchases):
    items = {}
    for purchase in purchases:
        category = purchase["category"]
        item = purchase["item"]
        if category in items:
            items[category].append(item)
        else:
            items[category] = [item]
    return f"Товары по категориям: {items}"


def expensive_purchases(purchases, min_price = 1.0):
    result = []
    for purchase in purchases:
        price = purchase["price"]
        if price > min_price:
            result.append(purchase)
    return f"Покупки дороже {min_price}: {result}"


def average_price_by_category(purchases):
    avg = 0
    result = {}
    for purchase in purchases:
        category = purchase["category"]
        price = purchase["price"]
        quantity = purchase["quantity"]
        if category in result:
            result[category] += (price * quantity) / quantity
        else:
            result[category] = (price * quantity) / quantity
    return f"Средняя цена по категориям: {result}"


def most_frequent_category(purchases):
    result = {}
    for p in purchases:
        category = p["category"]
        quantity = p["quantity"]

        if category in result:
            result[category] += quantity
        else:
            result[category] = quantity
    return f"Категория с наибольшим количеством проданных товаров: {max(result, key=result.get)}"


purchases = [
    {"item": "apple", "category": "fruit", "price": 1.2, "quantity": 10},
    {"item": "banana", "category": "fruit", "price": 0.5, "quantity": 5},
    {"item": "milk", "category": "dairy", "price": 1.5, "quantity": 2},
    {"item": "bread", "category": "bakery", "price": 2.0, "quantity": 3},
]

print(total_revenue(purchases))
print(items_by_category(purchases))
print(expensive_purchases(purchases))
print(average_price_by_category(purchases))
print(most_frequent_category(purchases))