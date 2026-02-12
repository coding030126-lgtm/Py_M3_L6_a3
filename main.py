# Trip Expenditure Calculator

# Input from user
hotel_per_day = float(input("Enter hotel cost per day: "))
days = int(input("Enter number of days stayed: "))
plane_cost = float(input("Enter plane ticket cost: "))
vehicle_cost = float(input("Enter vehicle rent cost: "))

# Calculations
total_hotel_cost = hotel_per_day * days
total_expense = total_hotel_cost + plane_cost + vehicle_cost

# Output
print("\n----- Trip Expense Details -----")
print("Total Hotel Cost:", total_hotel_cost)
print("Plane Cost:", plane_cost)
print("Vehicle Rent Cost:", vehicle_cost)
print("--------------------------------")
print("Total Trip Expenditure:", total_expense)
