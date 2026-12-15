import water_bill
import total

fixed_rent = 25000

print ("Welcome to the Boarding rental management system")

print (f"Fixed value of the monthly rent for the boarding house: {fixed_rent}")

print ("Please enter value of monthly electricity bill: ")
input_electricity_bill = input()

print ("Please enter value of monthly water units: ")
input_water_units = input()


print ("Please enter value of any other expenses: ") 
input_other_expenses = input()

total.calculate_total_amount(fixed_rent, int(input_electricity_bill), water_bill.calculate_water_bill(int(input_water_units)), int(input_other_expenses))