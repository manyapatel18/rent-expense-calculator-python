rent = int(input("Enter total rent amount: "))
food = int(input("Enter total food amount: "))
electricity_units = int(input("Enter total electricity units spent: "))
charge_per_unit = int(input("Enter electricity charge per unit: "))
persons = int(input("Enter total number of persons: "))

total_amount = rent + food + (electricity_units * charge_per_unit)
print("Total amount:", total_amount)

per_person = total_amount / persons
print("Amount per person:", per_person)
