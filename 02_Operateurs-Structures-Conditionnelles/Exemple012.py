def celsius_vers_fahrenheit(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

celsius = float(input("Entrez la température en degrés Celsius : "))

fahrenheit = celsius_vers_fahrenheit(celsius)
print(f"{celsius} degrés Celsius équivalent à {fahrenheit:.1f} degrés Fahrenheit.")
