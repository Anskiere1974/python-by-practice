# EXERCISE 02
# VARIABLES
temperature_c = 30
temperature_f = 86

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
fahrenheit = celsius_to_fahrenheit(temperature_c)
print(f"{temperature_c} Grad Celsius entsprechen {fahrenheit:.1f} Grad Fahrenheit.")

celsius = fahrenheit_to_celsius(temperature_f)
print(f"{temperature_f} Grad Fahrenheit entsprechen {celsius:.1f} Grad Celsius.")