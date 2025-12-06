def read_purchases(path): 
    purchases = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = [p.strip() for p in line.split(';')]
            if len(parts) != 5:
                continue
            date, category, name, price_str, qty_str = parts
            try:
                price = float(price_str)
                qty = float(qty_str)
                if price <= 0 or qty <= 0:
                    continue
                purchases.append({
                    'date': date,
                    'category': category,
                    'name': name,
                    'price': price,
                    'qty': qty
                })
            except ValueError:
                continue
    return purchases

def count_errors(path):
    errors = 0
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                errors += 1
                continue
            parts = [p.strip() for p in line.split(';')]
            if len(parts) != 5:
                errors += 1
                continue
            _, _, _, price_str, qty_str = parts
            try:
                price = float(price_str)
                qty = float(qty_str)
                if price <= 0 or qty <= 0:
                    errors += 1
                    continue
            except ValueError:
                errors += 1
                continue
    return errors

def total_spent(purchases):
    return sum([p['price'] * p['qty'] for p in purchases])

def spent_by_category(purchases):
    d = {}
    for p in purchases:
        cat = p['category']
        if cat not in d:
            d[cat] = 0
        d[cat] += round(p['price'] * p['qty'], 2)
    return d

def top_n_expensive(purchases, n=3):
    return sorted(purchases, key=lambda p: p['price'] * p['qty'], reverse=True)[:n]

def write_report(purchases, errors, path):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(f"Валидные покупки: {len(purchases)}\n")
        f.write(f"Ошибки: {errors}\n")
        total = total_spent(purchases)
        f.write(f"Общая сумма: {total:.2f}\n")
        f.write("По категориям:\n")
        cat = spent_by_category(purchases)
        for c, s in sorted(cat.items()):
            f.write(f"  {c}: {s:.2f}\n")
        f.write("Топ-3 покупок:\n")
        top = top_n_expensive(purchases, 3)
        for p in top:
            cost = p['price'] * p['qty']
            f.write(f"  {p['name']}: {cost:.2f}\n")
