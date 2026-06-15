# Q1 . Write a program that takes salary as input.Using conditional statements, calculate the final taxe rate based on these rules:
# If salary<30000→5%•
# If salary is 30000–70,000→15%•
# If salary>70,000→25%

salary = int(input( ))

if salary<30000:
  print("the tax rate is 5% and the tax is: ",salary*5/100)
elif salary>=30000 and salary<70000:
  print("the tax rate is 15% and the tax is: ",salary*15/100)
else:
  print("the tax rate is 25% and the tax is: ",salary*25/100)