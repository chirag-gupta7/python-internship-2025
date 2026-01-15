#temprature conversion from c to F and vice versa
def temp_convert(temp,unit):
  if unit=="C" or unit=="c" :
    return (temp*9/5)+32
  elif unit=="F" or unit=="f":
    return (temp-32)*5/9
def unit_con(unit):
  if unit=="C" or unit=="c":
    return "F"
  elif unit=="F" or unit=="f":
    return "C"
def main():
  temp=float(input("Enter temperature to convert : "))
  unit=input("Enter unit (C/F) of temprature : ")
  print(f"{temp} {unit} = {temp_convert(temp,unit)} {unit_con(unit)}")
if __name__=="__main__":
  main()