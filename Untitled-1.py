import numpy as np
l1=[1,2,3,4]
l2=[23,4,5] 
arr1=np.array(l1)
arr2=np.array(l2)
choice='y'
print("first array:",arr1)
print("second array:",arr2)
def arth():
    print("using add() function",np.add(arr1,arr2))
    print("using sub() function",np.subtract(arr1,arr2))
    print("using mul() function",np.multiply(arr1,arr2))
    print("using divide() function",np.divide(arr1,arr2))
    print("using power() function",np.power(arr1,arr2))
    print("using mod() function",np.mod(arr1,arr2))
def relation():
    print("using less() function",np.less(arr1,arr2))
    print("using less-equal() function",np.lessequal(arr1,arr2))
    print("using grater() function",np.grater(arr1,arr2))
    print("using gater-equal() function",np.graterequal(arr1,arr2))
    print("using notequal() function",np.notequal(arr1,arr2))
while(choice=='y'):
    print(f"\narr")
    print(f"\n rel")
    print(f"\n sta")
    if choice==1:
        arth()
    elif choice==2:
        relation()
    else:
        break
    choice=input("do you want to continue(y/n)")
        
        
        
