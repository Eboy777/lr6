from purchase_analyzer import read_purchases, count_errors, write_report
purchases = read_purchases('purchases.txt')
errors = count_errors('purchases.txt')
write_report(purchases, errors, 'report.txt')
print(purchases)