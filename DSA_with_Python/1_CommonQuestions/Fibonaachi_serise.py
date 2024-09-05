def print_fibo_series(n):
  a,b=0,1
  while n:
    print(a)
    a,b=b,a+b
    n-=1

n=10
print_fibo_series(n)