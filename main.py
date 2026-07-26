import csv

with open("stock.csv", "r") as file:
    reader = csv.DictReader(file)
    print("RESTOCK NEEDED REPORT")
    print("-" * 30)
    
    for item in reader:
        if int(item["current_quentity"]) < int(item["reorder_threshold"]):
         print(item["item_name"], "-", "RESTOCK NEEDED")
        else:
            print(item["item_name"], "-", "IN STOCK")
        