# Product Information and Calculations
#--------------------------------------

#1
cust_name = input('Enter your name: ')
cust_age = int(input('Enter your age: '))
no_of_purchases = int(input('Enter your number of purchases: '))
mem_status = bool(input("Enter if you are a member(Yes/No): "))
print(cust_name,cust_age,no_of_purchases)

# 2
price = [10,20,30,40,50]
products = ('glue','glitters','colours','slime','diary')
prod_details = {'glue':10 , 'glitters':20 , 'colors':30 , 'slime':40 , 'diary':50}
print(prod_details)
print(prod_details.items())

#3
sum = (price[0] + price[1] + price[2] + price[3] + price[4])
len(price)
average_price = sum // len(price)
print(average_price)

#4
def highest_price():
    if price[0]>price[1] and price[0]>price[2] and price[0]>price[3] and price[0]>price[4]:
        print(f' {price[0]} is highest priced')
    elif price[1]>price[0] and price[1]>price[2] and price[1]>price[3] and price[1]>price[4]:
        print(f'{price[1]} is highest priced')
    elif price[2]>price[0] and price[2]>price[1] and price[2]>price[3] and price[2]>price[4]:
        print(f'{price[2]} is highest priced')
    elif price[3]>price[0] and price[3]>price[1] and price[3]>price[2] and price[3]>price[4]:
        print(f'{price[3]} is highest priced')
    else:
        print(f'{price[4]} is the highest priced')
highest_price()

#5
def lowest_price():
    if price[0]<price[1] and price[0]<price[2] and price[0]<price[3] and price[0]<price[4]:
        print(f' {price[0]} is lowest priced')
    elif price[1]<price[0] and price[1]<price[2] and price[1]<price[3] and price[1]<price[4]:
        print(f'{price[1]} is lowest priced')
    elif price[2]<price[0] and price[2]<price[1] and price[2]<price[3] and price[2]<price[4]:
        print(f'{price[2]} is lowest priced')
    elif price[3]<price[0] and price[3]<price[1] and price[3]<price[2] and price[3]<price[4]:
        print(f'{price[3]} is lowest priced')
    else:
        print(f'{price[4]} is the lowest priced')
lowest_price()








        
    
    

