import re
#function to check password strength
def password_strength(password):
  if len(password)<8:
    return False
  else:
    if not re.search(r"[a-z]",password):
      return False
    elif not re.search(r"[A-Z]",password):
      return False
    elif not re.search(r"[0-9]",password):
      return False
    elif not re.search(r"[!@#$%^&*()-+=._]",password):
      return False
    else:
      return True
def main():
  password=input("Enter your password : ")
  if password_strength(password):
    print("Password is strong")
  else:
    print("Password is not strong")
if __name__=="__main__":
  main()
