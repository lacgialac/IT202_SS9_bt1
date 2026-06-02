delivery_orders = ["GE001", "GE002", "GE003-CANCEL"]
print(f"ban dau: {delivery_orders}\n")

delivery_orders.append("GE004")
print(delivery_orders)

delivery_orders.insert(1, "GE000")
delivery_orders[2] = "GE002-UPDATED"
delivery_orders.remove("GE003-CANCEL")

transferred_order= delivery_orders.pop()
print(f"da chuyen: {transferred_order}")
print(f"con lai: {delivery_orders}")
