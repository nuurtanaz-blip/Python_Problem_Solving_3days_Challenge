class Payment:
    def Pay(self,amount):
        print("Paying",amount,"Using Payment Method")
        
class GooglePay(Payment):
    def Pay(self,amount):
        print("Paying",amount,"Using Google Pay")
        
class Card(Payment):
    def Pay(self,amount):
        print("Paying",amount,"Using Card")
        
class Cash(Payment):
    def Pay(self,amount):
        print("Paying",amount,"Using Cash")
     
#polymorphism
def makePayment(payment_method,amount):     #payment_method is the object that performs polymorphism
    payment_method.pay(amount)  # one object can make a different form of objects
          
#main
amount=int(input("Enter the amount to pay"))

print("\nChoose Payment Method")
print("1.Google Pay")
print("2.Card")
print("3.Cash")

choice=int(input("Enter choice"))

if choice==1:
    p=GooglePay()
if choice==2:
    p=Card()
if choice==3:
    p=Cash()
else:
    print("Invalid Choice")
    exit()
    
makePayment(p,amount)