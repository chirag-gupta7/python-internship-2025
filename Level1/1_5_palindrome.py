def check_palindrome(inp):
  if inp==inp[::-1]:
    return True
  else:
    return False
def main():
  inp=input("Enter your string : ")
  if check_palindrome(inp):
    print("String is palindrome")
  else:
    print("String is not palindrome")
if __name__=="__main__":
  main()