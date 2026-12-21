# College Canteen Order Queue Management System

# Step 1: Create an empty queue
orders = []

print("================================")
print(" COLLEGE CANTEEN ORDER QUEUE")
print("================================")

# Step 2: Accept number of orders
total_orders = int(input("Enter number of orders: "))

# Step 3: Accept food orders
for i in range(total_orders):
    food = input("Enter food order: ")
    orders.append(food)

# Step 4: Display all orders
print("\nCurrent Orders:", orders)

# Step 5: Complete the first order
if len(orders) > 0:
    completed_order = orders.pop(0)
    print("\nCompleted Order:", completed_order)

else:
    print("\nNo orders available!")

# Step 6: Display remaining orders
print("Remaining Orders:", orders)

print("\nThank you!")

 
