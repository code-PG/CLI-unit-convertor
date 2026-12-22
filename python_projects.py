# student grade book analyzer
def count_passing_and_total (scores):
    count=0   # set up accumulators Before the Loop
    total=0
    for s in scores: #looping through each s in the list
        if s>=50:    # only consider count scores that are greater than 50
            count+=1 # increase counter by 1 
            total+= s # add the score to the running total
    return count, total # it is important to keep its indent aligned with for loop otherwise it wont function#
count, total=count_passing_and_total([45, 65,30,70,80,50])
print(f"Passing count is :{count}")
#print(f"Total of passing scores is:{total}") 



# new function practice Big Sales tracker
def count_big_sales(sales):
    count=0
    total=0
    for s in sales:
        if s>=100:
            count+=1
            total+=s
    return count,total
count,total= count_big_sales([50, 120, 80, 200, 100])
print(f"the number of big sales is :{count}")
#print(f"the total amount of big sales is :{total}")


        #practice new loop and function
def count_freezing_days(temps):
        count=0
        total=0
        for t in temps:
            if t<=0:
                count+=1
                total+=t
        return count,total
count,total=count_freezing_days([5,-2,0,10,-4])
print(f"The number of freezing days is :{count}")
#print(f"the total tempreture of all freezing days is : {total}")


#Problem 3 
def count_and_sum_evens(numbers):
    count=0
    sum=0
    for n in numbers:
       if n % 2== 0:
             count+=1
             sum+=n
    return count,sum
count,sum=count_and_sum_evens([1,4,7,10,3,2])
print(f"The even nubers are:{count}")
#print(f"The sum of even numbers is :{sum}")  


def find_first_negative(numbers):
    for index, num in enumerate(numbers):
        if num < 0:
            return index
    return -1
print(find_first_negative([3, 5, -2, 7, -1]))
#print(find_first_negative([1, 2, 3, 4]))

#problem 4
def find_first_failing_scores(scores):
    for index, score in enumerate(scores):
        if score < 50:
            return index
    return -1
#print(find_first_failing_scores([40, 33, 60,70,80]))

    # problem 2 finding target word 
def find_target_words(words, target):
    for index, words in enumerate(words):
        if words ==target:
            return index
    return -1
#print(find_target_words(["apple", "banana", "cherry", "date"], "cherry"))  

#problem 3 
def first_over_budget_expense(expenses, limit):
    for index, expenses in enumerate(expenses):
        if expenses >= limit:
            return index
    return -1
#print(first_over_budget_expense([50, 750, 1000, 125], 100))    

#problem 4
def first_over_budget_expense(expenses, limit):
    indices= []
    for index, expenses in enumerate(expenses):
        if expenses >= limit:
         indices.append(index)
    return indices
  #problem 4a  
#print(first_over_budget_expense([50, 750, 1000, 125], 100))    

# print and return type of function and loop
#problem 5
def to_ferenheit(celsius):
    results= (celsius * 9/5) +32
    return results

Celsius=to_ferenheit(13)
#print(f"the tempreture today is:{Celsius} degrees")

#problem 6
# def get_positive_number():
#     while True:                                # Runs forever until we explicitly exit
#         num = int(input("Enter a positive number (0 to quit): "))
        
#         if num == 0:
#             print("Goodbye!")
#             break                              # Immediately EXITS the loop
            
#         if num < 0:
#             print("No negatives allowed. Try again.")
#             continue     
#                               # SKIPS the rest of this turn, jumps back to top
#         print(f"Great! You entered {num}.")
#         return num                               # Exits the function and returns the number

     
# results=get_positive_number()    

# def get_positive_number():
#     while True:
#         num = int(input("Enter a positive number (0 to quit): "))
        
#         if num == 0:
#             print("Goodbye!")
#             break
#         elif num < 0:                                  # Use elif when checking a condition
#             print("No negatives allowed. Try again.")
#             continue
#         else:                                          # Runs for everything else (positive)
#             print(f"Great! You entered {num}.")
#             return num
# results=get_positive_number()        

#problem 6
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

# # shopping cart practice problem 
# def find_item_prices(items, prices, target):
#     indices=[] #For find_item_price, we only want to return the single price of the matching item as soon as we find it—not build a list of indices. You can remove indices = [] and indices.append(index) completely.
#     for index, items in enumerate(items): # use first singular item to prevent overwritting list name
#         if items == target: #if items == target: has indices.append(index) indented by only 1 space instead of 4. Always stick to 4 spaces per indent level so Python doesn't throw an IndentationError
#          indices.append(index)
#     return indices   
#     elif items==0: #elif can only come right after an #if—not after a for loop or a return
#     return none
# results=find_item_prices(("soap" , 100 , "shampoo", 700, "toothpase",350) 100) #Your function expects 3 separate arguments: (items, prices, target)—two separate lists and one target string. In your test call:

# #You combined items and prices into one tuple instead of two lists.

# #You were missing a comma before 100.

# #You passed 100 (a price) instead of "soap" (the item name target).


def find_item_price(items, prices, target):
    for index, item in enumerate(items):
         if item == target:
          return prices[index]
    return None  
items= ["soap","shampoo","hand wash"]   
prices= [100, 700 ,350]
results= find_item_price(items,prices ,"soap")
#print(results)


def apply_discount(price,discount_percent):
        discount=price * (discount_percent / 100)
        discounted_price = price -discount
        return discounted_price 
sale_price = apply_discount(100, 20)
final_bill= sale_price +5
#print(f"final bill after shipping + discount is :{final_bill}")


def calculate_discount(total):
    #total=0   # overwrites the number passed into the function
    discount= total *0.10 # it should be written inside the fuction after if
    if total <= 100:
        return discount 
    else:
        return 0
results=calculate_discount(150)  
#print(f" the final discount is : {results}")  

def calculate_discount(total):
    if total >= 100:
     discount= total *0.10   
     return discount 
    else:
        return 0
results=calculate_discount(150)  
#print(f" the final discount is : {results}") 

def running_shopping_cart():