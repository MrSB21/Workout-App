def calculate_bmi(weight, height):
    # height in cm → meters
    height_m = height / 100
    return round(weight / (height_m ** 2), 1)
