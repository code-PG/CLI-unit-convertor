#Function1
def find_item_price(items, prices, target):
    for index, item in enumerate(items):
         if item == target:
          return prices[index]
    return None  
items= ["soap","shampoo","hand wash"]   
prices= [100, 700 ,350]
results= find_item_price(items,prices ,"soap")
#print(results)

#Function 2
def calculate_discount(total):
    if total >= 100:
     discount= total *0.10   
     return discount 
    else:
        return 0
results=calculate_discount(150)  
#print(f" the final discount is : {results}") 

def login_promt():
    corrected_password=  "python 123"
    while True:
        user_name=input("please enter your username: ")
        pass_word=input("please enter your password: ")

        if pass_word==corrected_password:
            print(f"Welcome , {user_name}")
            break
        else:
            print("try to login again")
#login_promt()   
#function 3
def run_shopping_cart():
    items= ["fruits", "vegetables", "grocerry", "toys" ]
    prices=[300, 700, 1000, 500]
    count = 0
    total = 0

    while True:
        items_bought=input("please enter the items you bought: ")
        
        if not items_bought:
          print(" No items bought! ")
          break

        price=find_item_price(items,prices,items_bought)

        if price is not None:
           count += 1
           total += price
           print(f" The price of the {items_bought} is {price} ")
           continue
        else:
           print(" sorry the item is no in the store !")

    discount = calculate_discount(total)
    final_amount = total - discount

    print(f"The items_bought :{count}")
    print(f"Subtotal: ${total}")
    print(f"Discount: ${discount}")
    print(f"Final amount to pay: ${final_amount}")

#run_shopping_cart()

#problem no 2:

def get_conversion_factor(units, factors, conversion_type):
    for index, unit in enumerate(units):
        if unit == conversion_type:
            return factors[index]
    return None 
units=["km_to_miles","miles_to_km", "kg_to_Lb" ,"Lb_to_kg" , "m_to_ft"]
factors=[0.6213 ,     1.60934,        2.2046,     0.4535,     3.28084]

results=get_conversion_factor(units,factors,"kg_to_Lb")
#print(f"The desired conversion type is :{results}")

def evaluate_count(count):
    if count >=5:
        return "Power User"
    elif count>=2: 
        return "Regular User"
    else:
        return "First Timer"

count = 10
badge = evaluate_count(count)
print(f" Session Complete! Total conversions: {count} and Status :{badge}") 

def run_converter():
    units = ["km_to_miles", "miles_to_km", "kg_to_lb", "lb_to_kg", "m_to_ft"]
    factors = [0.621371, 1.60934, 2.20462, 0.453592, 3.28084]
    count=0
    while True:
        choice= input("Enter your conversion type (or 'quit' to exit):") .strip().lower()
        if choice=="quit":
            print("Good bye")
            break
        factor=get_conversion_factor(units,factors,choice)
        if factor is  None:
            print( "Unknown conversion type")
            #continue we could either write value just after continue but if using else dont use continue
        else:
            value= float(input("Enter value:"))
            result=round(value*factor,2)
            count+=1
            print(f"{value} {choice} ={result}")
run_converter()    
         
