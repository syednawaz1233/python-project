from datetime import datetime
print("-------------------------WELCOME--------------------------")
name=input("Enter Customer Name:")
lists='''
T-shirts        Rs 350
Polo shirts     Rs 400
Casual shirts   Rs 450
Sweaters        Rs 580
Hoodies         RS 550
Sweatshirts     Rs 500
Suits           Rs 680
Balzers         Rs 780
Jeans           Rs 800
Trousers        Rs 800
Cargo pants     Rs 850
Shorts          Rs 450
'''

price=0
pricelist=[]
totalprice=0
Finalfinalprice=0
ilist=[]
qlist=[]
plist=[]

items={'T-shirts':350,
'Polo shirts':400,
'Casual shirts':450,
'Sweaters':580,
'Hoodies':550,
'Sweatshirts':500,
'Suits':680,
'Balzers':780,
'Jeans':800,
'Trousers':800,
'Cargo pants':850,
'Shorts':450}
option=int(input("for list of items press 1:"))
if option==1:
    print(lists)
for i in range(len(items)):
    inp1=int(input("if you want to buy press 1 or 2 for exit:"))
    if inp1==2:
        break
    if inp1==1:
        item=input("Enter your items:")
        quantity=int(input("Enter quality:"))
        if item in items.keys():
            price=quantity*(items[item])
            pricelist.append((item,quantity,items,price))
            totalprice+=price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
            gst=(totalprice*5)/100
            finalamount=gst+totalprice
        else:
            print("Sorry you entered items is not available")
    else:
        print("you entered wrong number")
    inp=input("can i bill the items yes or no:")
    if inp=='yes':
        pass
        if finalamount!=0:
            print(25*"=","SYED MEN WEAR",25*"=") 
            print(28*" ","PALAMANER")
            print("Name:",name,30*" ","Date:",datetime.now())
            print(75*"-")
            print("sno",8*" ",'items',8*" ",'Quantity',3*" ",'price')
            for i in range(len(pricelist)):
                print(i,8*' ',5*'',ilist[i],10*' ',qlist[i],10*" ",plist[i])
            print(75*"-")
            print(50*" ",'TotalAmount:','Rs',totalprice)
            print("gst amount",40*" ",'Gst Rs',gst)
            print(75*"-")
            print(50*" ",'FinalAmount:','Rs',finalamount)
            print(75*"-")
            print(20*" ","THANKS FOR VISITING")
            print(75*"-")
                
