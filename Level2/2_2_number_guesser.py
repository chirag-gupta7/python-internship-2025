import random
#taking input of range
start=int(input("Enter starting range : "))
end=int(input("Enter ending range : "))
#generate a random number
grn=random.randint(start,end)
flag=0
#taking input
while(flag!=1):
  num=int(input(f"Enter your guess (between {start}-{end}) : "))
  if grn==num:
    print(f"Your guess is right, number is = {grn}")
    flag=1
  else:
    if grn>num:
      print("Your guess is less than number")
    else:
      print("Your guess is greater than number")