# Billing and Discount Calculation

#1
product1 =input('Enter the product1: ')
product2 = input('Enter the product2:')
product3 =input('Enter the product3: ')
# products = ('glue','glitters','colours')
quantity1 = int(input('Enter the quantity of first product: '))
quantity2 = int(input('Enter the quantity of second product: '))
quantity3 = int(input('Enter the quantity of third product: '))
# quantity = (1,4,5,)
price1 = 10
price2 = 20
price3 = 30

# 1
tot_price1 = (quantity1*price1)
print(f'price of first item = {tot_price1}')
tot_price2 = (quantity2*price2)
print(f'price of second item = {tot_price2}')
tot_price3 = (quantity3*price3)
print(f'price of third item = {tot_price3}')


#2
total_bill= tot_price1+tot_price2+tot_price3
print(f'total bill = {total_bill}')

#3
def discount():
    if total_bill > 500:
        print('no discount')
    elif total_bill>=500 and total_bill<1000:
        print('5 percent discount')
    elif total_bill >=1000 and total_bill<2000:
        print('10 percent discount')
    elif total_bill >= 2000:
        print('15 percent discount')
    else:
        print('Not applicable')
    return discount()

# 5

final_amount = total_bill * discount
print(f'Total bill = {total_bill}, discounts = {discount()}') 


    
