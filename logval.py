raw_transactions = [
    {"id": "T101", "city": "  mumbai", "amount": 1200},
    {"id": "T102", "city": "pune", "amount": -50},
    {"id": "T103", "city": "delhi", "amount": 450},
    {"id": "T104", "city": "banglore", "amount": 3000},
    {"id": "T105", "city": "hyedrabad", "amount": 0}
]

def log_step(func):
    def wrapper(data):
        print(f"---strating---\n Running: {func.__name__}")
        result = func(data)
        print("---finished---")
        return result
    return wrapper

@log_step
def clean_records(records):
    cleaned = []
    for item in records:
        if item["amount"] > 0:
            clean_city = item["city"].strip().title()
            clean_item = {
                "id": item["id"],
                "city": clean_city,
                "amount": item["amount"]
            }
            cleaned.append(clean_item)
    return cleaned

def make_high_value_filter(min_amount):
    @log_step
    def filter_records(records):
        high_value_list = []
        for item in records:
            if item["amount"] >= min_amount:
                high_value_list.append(item)
        return high_value_list
    return filter_records

@log_step
def summarize(records):
    rec_len = len(records)
    total = sum(item["amount"] for item in records)
    print(f"Total high value transactions: {rec_len}")
    print(f"Total Revenue: {total}")
    return total


clean_data = clean_records(raw_transactions)
high_value_only = make_high_value_filter(1000)
high_value_data = high_value_only(clean_data)
summarize(high_value_data)