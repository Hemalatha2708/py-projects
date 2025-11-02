print("Order your own pizza")
while True:
 x=input("Want to order pizza now?(yes/no)").strip().lower()
 if x in ('yes','no'):
  break
 print("enter valid input")
if(x=='yes'):
 print("here are some prices of our pizzas")
 print("1.Small Pizza=100\n2.Medium pizza=200\n3.Large pizza=300")
 y=int(input("which pizza you want to order enter their number:"))
 if(y==1):
  bill=100
  pbill=bill+30
  print("you have selected small pizza great!")
 elif(y==2):
  bill=200
  pbill=bill+50
  print("you have selected medium pizza great!")
 else:
  bill=300
  pbill=bill+50
  print("you have selected large pizza great!")
 z=input("do you want pepporoni or cheese on your pizza ('y/n')") 
 if(z=='y'):
   a=input("which one do you want on your pizza?('p/c')")
   if(a=='p' and y==1):
     print("pepporoni for small one is 30rs")
   elif(a=='p' and y==2 or 3):
     print("pepporoni for medium or small is 50rs")
     print(f"totalbill={pbill}")
   elif(a=='c'):
     print("cheese for any pizza is 20rs")
     print(f"cbill={bill+20}")
 else:
   print(f"totalbill={bill}")
else:
 print("Ok bye,see you later")