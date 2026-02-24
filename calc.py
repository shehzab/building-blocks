def add(n1 , n2):
  return n1 + n2 

def sub(n1, n2):
  return n1 - n2

def mul(n1, n2):
  return n1 * n2

def div(n1 , n2):
  return n1 / n2


while True:

  print( "\n Select operations ")
  print("1. Add")
  print("2. Substract")
  print("3. Multiply")
  print("4. Divide")
  print("5. Exit")
  
  sel = input("select one of the operations (1-5):")
  
  if sel == "5":
    print("Exiting Program")
    break

  n1 = int(input("Enter n1:"))
  n2 = int(input("Enter n2:"))


  if sel == "1" :
    print("n1 + n2 : " , add(n1, n2))
  elif sel == "2":
    print("n1 - n2 :", sub(n1,n2))
  elif sel == "3":
    print("n1 * n2 :" , mul(n1,n2))
  elif sel == "4":
    if n2 == 0:
      print("Cannot Divide by zero")
    else:
      print("n1 / n2 :", div(n1,n2))
  else:
    print("Invalid input")