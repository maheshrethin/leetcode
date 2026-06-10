# give an integer n perform the following conditional
# actions:
# if n is odd print weired
# if n is even and in inclusive range of 2 to 5 print not weired
# if n is even and in inclusive range of 6 to 20 print weired
# if n is greater than 20 print not weired
n=int(input('enter a number'))
if n%2!=0:
       print('weired')
elif 2<=n<=5:
        print(" not weired")
elif 6<=n<=20:
        print(' not weired')
else:
    print(' not weired')
   
        