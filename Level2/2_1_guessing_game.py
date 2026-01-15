import random
#generate a random number
grn=random.randint(1,100)
flag=0
#taking input
while(flag!=1):
  num=int(input("Enter your guess (between 1-100) : "))
  if grn==num:
    print(f"Your guess is right, number is = {grn}")
    flag=1
  else:
    if grn>num:
      print("Your guess is less than number")
    else:
      print("Your guess is greater than number")