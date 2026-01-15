import re
def check_email(email):
  if (re.fullmatch(r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$",email)):
    return True
  else:
    return False
def main():
  email=input("Enter your email : ")
  if check_email(email):
    print("Valid email")
  else:
    print("Invalid email")
if __name__=="__main__":
  main()