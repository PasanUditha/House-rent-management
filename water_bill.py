def calculate_water_bill(input_water_units):
    if input_water_units < 20:
        water_bill = 0+100
    elif input_water_units >= 20 and input_water_units <= 50:
        water_bill = 100+200
    else:
        water_bill = 200+300
    return water_bill

