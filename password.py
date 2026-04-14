import random
import string
def password(c):
  #s=""
  match c:
    case 1:
      ch=string.ascii_letters
      return ch
    case 2:
      ch=string.digits+string.ascii_letters
      return ch
    case 3:
      ch=string.ascii_letters+string.digits+string.punctuation
      return ch
    case _:
      print("Invalid Choice")
      return ""

n=int(input("Enter Password Length:"))
print("Choose Complexity:")
print("1.Weak")
print("2.Medium")
print("3.Strong")
c=int(input("Enter complexity level:"))
s=""
r=password(c)
for i in range(n):
  s+=random.choice(r)
print("Password:"+s)