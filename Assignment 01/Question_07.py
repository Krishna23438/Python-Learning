# Q7. Ask the user for a temperature in Celsius (string input). Convert it to float  ,then calculate and print temperature in Fahrenheit.
#  Conversion formula: FahrenheitTemp = (CelsiusTemp∗(9/5))+  32     

temp = input(" ")
CelsiusTemp = float(temp)

FahrenheitTemp = CelsiusTemp*9/5  +  32   

print(f"The temperature is {FahrenheitTemp} deg Fahrenheit")