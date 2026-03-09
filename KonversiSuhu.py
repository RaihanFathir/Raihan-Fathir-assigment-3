celcius = float(input("Masukan suhu(dalam satuan Celcius):"))

Fahrenheit = (celcius * 9/5) + 32
Kelvin = celcius + 273.15

print()
print(f"Suhu(Celcius):{celcius} C")
print(f"Suhu(Fahrenheit):{Fahrenheit} F")
print("Suhu(Kelvin):", Kelvin, "K")
print()