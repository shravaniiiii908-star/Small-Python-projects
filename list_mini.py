order_amounts = [450, 1200, -30, 890, 3200, 150, 0, 2750, 610, 4900]

def clean(amounts):
    clean_amounts = []
    sorted_amounts = []
    total = 0
    for item in amounts:
        if item > 0:
            clean_amounts.append(item)
    clean_amounts.extend([1100, 740])
    for item in sorted(clean_amounts, reverse=True):
        sorted_amounts.append(item)
        total += item
    avg = total / len(sorted_amounts)
    return sorted_amounts[:3], avg

print(clean(order_amounts))
