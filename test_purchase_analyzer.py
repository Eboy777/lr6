import pytest
from purchase_analyzer import read_purchases, count_errors, total_spent, spent_by_category, top_n_expensive

def test_read_valid():

    path = 'test_valid.txt'
    with open(path, 'w') as f:
        f.write("2025-01-01;food;Milk;1.20;2\n")
        f.write("2025-01-02;transport;Bus;1.50;1\n")
        f.write("2025-01-03;other;Pen;0.60;3\n")
    purchases = read_purchases(path)
    assert len(purchases) == 3
    assert purchases[0]['name'] == 'Milk'
    import os
    os.remove(path)

def test_skip_invalid():

    path = 'test_invalid.txt'
    with open(path, 'w') as f:
        f.write("invalid\n")
        f.write("2025-01-01;food;Milk;abc;2\n")
        f.write("2025-01-02;transport;Bus;1.50;-1\n")
    purchases = read_purchases(path)
    assert len(purchases) == 0
    import os
    os.remove(path)

def test_count_errors():

    path = 'test_errors.txt'
    with open(path, 'w') as f:
        f.write("\n")
        f.write("2025-01-01;food\n")
        f.write("2025-01-02;transport;Bus;1.50;abc\n")
    errors = count_errors(path)
    assert errors == 3
    import os
    os.remove(path)

def test_total_spent():

    purchases = [
        {'price': 1.20, 'qty': 2},
        {'price': 1.50, 'qty': 1}
    ]
    assert total_spent(purchases) == 3.9

def test_spent_by_category():

    purchases = [
        {'category': 'food', 'price': 1.20, 'qty': 2},
        {'category': 'transport', 'price': 1.50, 'qty': 1},
        {'category': 'food', 'price': 0.60, 'qty': 3}
    ]
    result = spent_by_category(purchases)
    assert result['food'] == 4.2
    assert result['transport'] == 1.5

def test_top_n_expensive():

    purchases = [
        {'name': 'A', 'price': 1.0, 'qty': 1},
        {'name': 'B', 'price': 2.0, 'qty': 2},
        {'name': 'C', 'price': 3.0, 'qty': 1}
    ]
    top = top_n_expensive(purchases, 2)
    assert len(top) == 2
    assert top[0]['name'] == 'B'
    assert top[1]['name'] == 'C'