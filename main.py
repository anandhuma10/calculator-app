from add import add
from subtract import subtract
from divide import divide
from multiply import multiply

print('calculator App')

print("choose operation:")
print("1.add")
print("2.subtract")
print("3.multiply")
print("4.divide")

choice = int(input("1/2/3/4:   "))

a = int(input("Enter the first number:"))
b = int(input("Enter the second number"))

if choice == 1:

    print("result",add(a,b))

elif choice == 2:

    print("Result is",subtract(a,b))

elif choice == 3: 
          
       print("Result is",multiply(a,b))

elif choice == 4:
     
    print("Result is",divide(a,b))

else:
     print('invalid input')
        
 