CATEGORY_UNITS = {
    "length": ["meter", "km", "cm", "miles", "feet", "inches", "yards"],
    "weight": ["kg", "gram", "pound", "oz"],
    "temperature": ["celsius", "fahrenheit", "kelvin"],
    "storage": ["kb", "mb", "gb", "tb"],
    "speed": ["m/s", "km/h", "mph", "knots"],
    "area": ["sq_m", "sq_km", "sq_ft", "acres", "hectares"],
    "volume": ["ml", "liter", "gallon", "cup", "fl_oz"],
}

def print_history(history):
    print("\n--- CONVERSION HISTORY ---")
    if len(history) == 0:
        print("  No conversions recorded yet.\n")
        return
    for i in range(len(history)):
        print(f"  {i + 1}. {history[i]}\n")

def ask_unit(prompt_text, valid_units):
    while True:
        choice = input(prompt_text).strip().lower()
        if choice in valid_units:
            return choice
        else:
            print("  Invalid option. Choose from the list above.")

def ask_amount(unit_name, category):
    while True:
        InputAmount = input(f" -> Amount in {unit_name}: ").strip()
        if category == "temperature":
            valid = InputAmount.replace(".", "",1).strip("-").isdigit()
        else:
            valid = InputAmount.replace(".", "",1).isdigit()
        if valid:
            return float(InputAmount)
        print("  Invalid number. Try again.")

def convert_length(from_unit, to_unit, amount):
    if from_unit == "cm":
        meters = amount / 100.0
    elif from_unit == "meter":
        meters = amount
    elif from_unit == "km":
        meters = amount * 1000.0
    elif from_unit == "miles":
        meters = amount * 1609.344
    elif from_unit == "feet":
        meters = amount * 0.3048
    elif from_unit == "inches":
        meters = amount * 0.0254
    elif from_unit == "yards":
        meters = amount * 0.9144
    else:
        raise ValueError("Unknown Unit")

    if to_unit == "cm":
        output = meters * 100.0
    elif to_unit == "meter":
        output = meters
    elif to_unit == "km":
        output = meters / 1000.0
    elif to_unit == "miles":
        output = meters / 1609.344
    elif to_unit == "feet":
        output = meters / 0.3048
    elif to_unit == "inches":
        output = meters / 0.0254
    elif to_unit == "yards":
        output = meters / 0.9144
    else:
        raise ValueError("Unknown Unit")
        
    return round(output, 2)

def convert_weight(from_unit, to_unit, amount):
    if from_unit == "gram":
        grams = amount
    elif from_unit == "kg":
        grams = amount * 1000.0
    elif from_unit == "pound":
        grams = amount * 453.59237
    elif from_unit == "oz":
        grams = amount * 28.349523125
    else:
        raise ValueError("Unknown Unit")

    if to_unit == "gram":
        output = grams
    elif to_unit == "kg":
        output = grams / 1000.0
    elif to_unit == "pound":
        output = grams / 453.59237
    elif to_unit == "oz":
        output = grams / 28.349523125
    else:
        raise ValueError("Unknown Unit")

    return round(output, 2)

def convert_temperature(from_unit, to_unit, amount):
    if from_unit == "celsius":
        c = amount
    elif from_unit == "fahrenheit":
        c = (amount - 32.0) * 5.0 / 9.0
    elif from_unit == "kelvin":
        c = amount - 273.15
    else:
        raise ValueError("Unknown Unit")

    if to_unit == "celsius":
        output = c
    elif to_unit == "fahrenheit":
        output = (c * 9.0 / 5.0) + 32.0
    elif to_unit == "kelvin":
        output = c + 273.15
    else:
        raise ValueError("Unknown Unit")

    return round(output, 2)

def convert_storage(from_unit, to_unit, amount):
    if from_unit == "kb":
        kilobytes = amount
    elif from_unit == "mb":
        kilobytes = amount * 1024.0
    elif from_unit == "gb":
        kilobytes = amount * 1024.0 * 1024.0
    elif from_unit == "tb":
        kilobytes = amount * 1024.0 * 1024.0 * 1024.0
    else:
        raise ValueError("Unknown Unit")

    if to_unit == "kb":
        output = kilobytes
    elif to_unit == "mb":
        output = kilobytes / 1024.0
    elif to_unit == "gb":
        output = kilobytes / (1024.0 * 1024.0)
    elif to_unit == "tb":
        output = kilobytes / (1024.0 * 1024.0 * 1024.0)
    else:
        raise ValueError("Unknown Unit")
    return round(output, 2)

def convert_speed(from_unit, to_unit, amount):
    if from_unit == "m/s":
        mps = amount
    elif from_unit == "km/h":
        mps = amount / 3.6
    elif from_unit == "mph":
        mps = amount * 0.44704
    elif from_unit == "knots":
        mps = amount * 0.5144444444444445
    else:
        raise ValueError("Unknown Unit")

    if to_unit == "m/s":
        output = mps
    elif to_unit == "km/h":
        output = mps * 3.6
    elif to_unit == "mph":
        output = mps / 0.44704
    elif to_unit == "knots":
        output = mps / 0.5144444444444445
    else:
        raise ValueError("Unknown Unit")
    return round(output, 2)

def convert_area(from_unit, to_unit, amount):
    if from_unit == "sq_m":
        sq_meters = amount
    elif from_unit == "sq_km":
        sq_meters = amount * 1_000_000.0
    elif from_unit == "sq_ft":
        sq_meters = amount * 0.09290304
    elif from_unit == "acres":
        sq_meters = amount * 4046.8564224
    elif from_unit == "hectares":
        sq_meters = amount * 10_000.0
    else:
        raise ValueError("Unknown Unit")

    if to_unit == "sq_m":
        output = sq_meters
    elif to_unit == "sq_km":
        output = sq_meters / 1_000_000.0
    elif to_unit == "sq_ft":
        output = sq_meters / 0.09290304
    elif to_unit == "acres":
        output = sq_meters / 4046.8564224
    elif to_unit == "hectares":
        output = sq_meters / 10_000.0
    else:
        raise ValueError("Unknown Unit")
    return round(output, 2)

def convert_volume(from_unit, to_unit, amount):
    if from_unit == "ml":
        milliliters = amount
    elif from_unit == "liter":
        milliliters = amount * 1000.0
    elif from_unit == "gallon":
        milliliters = amount * 3785.411784
    elif from_unit == "cup":
        milliliters = amount * 236.5882365
    elif from_unit == "fl_oz":
        milliliters = amount * 29.5735295625
    else:
        raise ValueError("Unknown Unit")

    if to_unit == "ml":
        output = milliliters
    elif to_unit == "liter":
        output = milliliters / 1000.0
    elif to_unit == "gallon":
        output = milliliters / 3785.411784
    elif to_unit == "cup":
        output = milliliters / 236.5882365
    elif to_unit == "fl_oz":
        output = milliliters / 29.5735295625
    else:
        raise ValueError("Unknown Unit")
    return round(output, 2)

def convert_amount(category, from_unit, to_unit, amount):
    if category == "length":
        return convert_length(from_unit, to_unit, amount)
    if category == "weight":
        return convert_weight(from_unit, to_unit, amount)
    if category == "temperature":
        return convert_temperature(from_unit, to_unit, amount)
    if category == "storage":
        return convert_storage(from_unit, to_unit, amount)
    if category == "speed":
        return convert_speed(from_unit, to_unit, amount)
    if category == "area":
        return convert_area(from_unit, to_unit, amount)
    if category == "volume":
        return convert_volume(from_unit, to_unit, amount)
    raise ValueError("Unknown Category")

def run_one_conversion(category, history):
    units = CATEGORY_UNITS[category]
    print(f"  CATEGORY: {category.upper()}")
    print(f"  Available Units: {' | '.join(units)}")

    from_unit = ask_unit(" -> Convert FROM : ", units)
    to_unit = ask_unit(" -> Convert TO   : ", units)
    amount = ask_amount(from_unit, category)

    result = convert_amount(category, from_unit, to_unit, amount)
    record = f"{amount} {from_unit} = {result} {to_unit}"
    history.append(record)
    print(f"\n  [RESULT]: {record}\n")

def main():
    history = []
    while True:
        print("Available Categories: [Length]  [Weight]  [Temperature] [Storage]  [Speed]  [Area]  [Volume]  [History]")
        category = input("Select a Category (or type 'exit' to quit): ").strip().lower()

        if category == "exit":
            break
        elif category == "history":
            print_history(history)
        elif category in CATEGORY_UNITS:
            run_one_conversion(category, history)
        else:
            print("Invalid category selected. Please try again.")
    print("Thank you for using the Unit Converter! Goodbye.\n")

if __name__ == "__main__":
    main()