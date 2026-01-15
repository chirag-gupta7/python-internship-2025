def reverse(inp):
  return inp[::-1]
def main():
  inp=input("Enter your string : ")
  print("Input string : ",inp)
  print(f"Reverse of string : {reverse(inp)}")
if __name__=="__main__":
  main()