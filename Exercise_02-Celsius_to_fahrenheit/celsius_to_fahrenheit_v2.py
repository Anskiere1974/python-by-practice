# EXERCISE 02
# FUNCTIONS
def celsius_to_fahrenheit(temp_c):
    """Rechnet Grad Celsius in Grad Fahrenheit um."""
    temp_f = temp_c * 9/5 + 32
    return temp_f

def fahrenheit_to_celsius(temp_f):
    """Rechnet Grad Fahrenheit in Grad Celsius um."""
    temp_c = (temp_f - 32) * (5/9)
    return temp_c

# Main
while True:
    print("=" * 35)
    print("Temperature Conversion")
    print("=" * 35)
    print("(1)Convert Celsius to Fahrenheit")
    print("(2)Convert Fahrenheit to Celsius")
    print("(3)Quit")
    print("=" * 35)

    try:
        choice = int(input("Make your choice: "))
        
    except ValueError:
        print("Invalid entry. Please select 1,2 or 3")
    else:
        if choice == 1:
            try:
                temperature_c = float(input("Enter temperature in Celsius: "))
            except ValueError:
                print("Invalid Entry! Please enter a number.")
                print()
            else:
                fahrenheit = celsius_to_fahrenheit(temperature_c)
                print(f"{temperature_c} Grad Celsius entsprechen {fahrenheit:.1f} Grad Fahrenheit.")
                print()
        elif choice == 2:
            try:
                temperature_f = float(input("Enter temperature in Fahrenheit: "))
            except ValueError:
                print("Invalid Entry! Please enter a number.")
                print()
            else:
                celsius = fahrenheit_to_celsius(temperature_f)
                print(f"{temperature_f} Grad Fahrenheit entsprechen {celsius:.1f} Grad Celsius.")
                print()
        elif choice == 3:
            print("Thank you for using our converter.")
            break
        else:
            print("Invalid entry. Please select 1,2 or 3")
            print("")        
