import random
z=True
while z:  
  #Computer input
  l=['Rock' , 'Paper' , 'Scissor']
  com=random.choice(l)
  #User input
  print("\t\t** Rock Paper Scissor ** \n Choices:")
  print("\t1.Rock \n \t2.Paper \n \t3.Scissor")
  print("Enter your choice:")
  n=int(input())
  if n==1:
    us='Rock'
  elif n==2:
    us='Paper'
  else:
    us='Scissor'
  #game
  if us==com:
    print("\t\t$ TIE $")
  elif (us=='Rock' and com=='Scissor') or (us=='Paper' and com=='Rock') or (us=='Scissor' and com=='Paper'):
    print("\t\t$ COMPUTER WINS! $")
  else:
    print("\t\t$ USER WINS! $")
  q=input("Play Again(yes/no):")
  if q=='no':
    break