#fibonacci series
def fibonacci(n):
  if n<=0:
    print("Invalid input")
    return
  a=0
  b=1
  if (n==1):
    print(a)
  elif (n>=2):
    print(a,end=" ")
    print(b,end=" ")
    for i in range(3,n+1):
      c=a+b
      print(c,end=" ")
      a=b
      b=c
def main():
  n=int(input("Enter number of terms : "))
  fibonacci(n)
if __name__=="__main__":
  main()