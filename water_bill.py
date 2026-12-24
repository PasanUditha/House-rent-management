def calculate_water_bill(input_water_units):
    if input_water_units < 21:
        water_bill = 250+60+((250+60)*0.18)
    elif input_water_units >= 21 and input_water_units <= 40:
        water_bill = 250+70+((250+70)*0.18)
    elif input_water_units >= 41 and input_water_units <= 50:
        water_bill = 250+80+((250+80)*0.18)
    elif input_water_units >= 51:
        water_bill = 250+85+((250+85)*0.18)
    else:
        water_bill = 250+0

    return water_bill

