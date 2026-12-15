import water_bill

def calculate_total_amount(fixed_rent, electricity_bill, water_bill, other_expenses):
    calculation = (int(fixed_rent) + int(electricity_bill) + int(water_bill) + int(other_expenses))

    if calculation > 0:
        print (f"Total Amount is: {calculation}")
    elif calculation == 0:
        print ("Total Amount is: 0")
    else:
        print ("Total Amount is invalid, please check the values entered")