sales_events = [
    {"city": "Mumbai", "category": "Electronics", "amount": 15000},
    {"city": "Pune", "category": "Groceries", "amount": 2200},
    {"city": "Mumbai", "category": "Groceries", "amount": 1800},
    {"city": "Yavatmal", "category": "Electronics", "amount": 12000},
    {"city": "Pune", "category": "Electronics", "amount": 9500},
    {"city": "Mumbai", "category": "Electronics", "amount": 8000},
]
city_revenue = {}
city_order_count= {}
top_city = {}
highest_revenue = 0
for event in sales_events:
    city = event["city"]
    amount = event["amount"]
    city_revenue[city] = city_revenue.get(city, 0) + amount
    city_order_count[city] = city_order_count.get(city, 0) + 1
for city, revenue in city_revenue.items():
    if revenue > highest_revenue:
        highest_revenue = revenue
        top_city = city
avaliable_city = input("Check if city is avaliable:")
avaliable_city_revenue = city_revenue.get(avaliable_city, "No data avaliable")
print(f"City revenue: {avaliable_city_revenue}")
print("City Revenue:", city_revenue)
print("City Order Count:", city_order_count)
print(f"Top City: {top_city} (₨ {highest_revenue})")
