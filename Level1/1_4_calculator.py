def operations(o1,o2,ope):
  if ope=="+":
    return o1+o2
  elif ope=="-":
    return o1-o2
  elif ope=="*":
    return o1*o2
  elif ope=="/":
    return o1/o2
def main():
  o1=int(input("Enter first number : "))
  o2=int(input("Enter second number : "))
  ope=input("Enter operation to perform(+,-,*,/) : ")
  print(f"{o1} {ope} {o2} = {operations(o1,o2,ope)}")
if __name__=="__main__":
  main()