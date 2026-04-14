def calci(n,m,s):
  match s:
    case "+":
      return n+m
    case "-":
      return n-m
    case "*":
      return n*m
    case "/":
      return n/m
    case "%":
      return n%m
    case _:
      return "Invalid Operator"
n=int(input("n:"))
m=int(input("m:"))
s=input("Operator:")
print(calci(n,m,s))