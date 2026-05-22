actual_cost=int(input("enter the actaul cost of the product:"))
sell_cost=int(input("enter the selling cost of the product:"))
if sell_cost>actual_cost:
    profit=sell_cost-actual_cost
    print("your profit is",profit)
else: print("no profit")
