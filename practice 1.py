print("hello world!")
name="Brook"
print("hello, " + name + "!")
print("hello, " + name + "! How are you?")
print(4+5)
print(9*7)
print(-1/4)
print(1/3)
print(((2050/5)-32)/9)
print(2**3)
def to_celsius(x):
    return (x - 32) * 5/9
to_celsius(32)
number=-5
if number < 0:
    print("The number is negative.")
elif number == 0:
    print("The number is zero.")
else:
    print("The number is positive.")
# next line
print("hello " + "World! ")
print(type("a"))
captain:str ="picard"
print( "Welcome aboard, " + "4")
def greeting(name):
    print("A very warm welcome to you " + "sweetheart " + name)
greeting("Liza")
time_list= [22, 88, 555,44,77,99,111]
print(sorted(time_list))
print(min(time_list))
print(max(time_list))
# functions practice, difference between print and return

def apply_discount(price,discount_percent):
        discount=price * (discount_percent / 100)
        discounted_price = price -discount
        return discounted_price 
sale_price = apply_discount(100, 20)
final_bill= sale_price +5
print(f"final bill after shipping + discount is :{final_bill}")

def print_receipt(item, price, qty):
    total = price * qty
    print(f"{qty} x {item} = ${total}")
x = print_receipt("Coffee", 4, 3)
  # new function practice
def safe_divide(a,b):
    if b ==0:
        print("Error: Division by zero is not allowed. ")
        return None
    return a / b
print(safe_divide(10, 2))
print(safe_divide(10, 0))
# new function practice
def filter_above_average(scores):
    if len(scores) == 0:
     return[]
    total=0
    for s in scores:
        total += s
    average = total / len(scores)
    top_scores = []
    for s in scores:
        if s > average:
            top_scores.append(s)
    return top_scores
print(filter_above_average([60, 80, 90, 100,110]))
# new function practice
def countdown_launch(start):
    for sec in range(start,0 ,-1):
        print(f"T-minus{sec}...")
    return "Liftoff!"
status = countdown_launch(5)
print(status)
def find_first_negative(numbers):
    for index, num in enumerate(numbers):
        if num < 0:
            return index
    return -1
print(find_first_negative([3, 5, -2, 7, -1]))
print(find_first_negative([1, 2, 3, 4]))
#new function practice
def years_to_double(balance,interest_rate):
    target= balance * 2
    years=0
    while balance < target:
        balance += balance * (interest_rate / 100)
        years += 1
    return years
print(f"year to double the balance :{years_to_double(1000, 10)}")  
#new function practice
def ask_valid_age():
    while True:
        age=int(input("Please enter your age:"))
        if age <1 or age >120:
            print("invalid age. : please enter a valid number")
            continue
        return age
user_age=ask_valid_age()
print(f"Your age is: {user_age}")
#new function practice
def print_grid(rows, cols):
    count=0
    for r in range(rows):
        row_text = ""
        for c in range(cols):
            row_text += "*"
            count += 1
        print(row_text)
    return count
total_stars=print_grid(3, 5)
print(f"Total stars printed: {total_stars}")  
#practice with functions and loops 
def count_passing_and_total (scores):
    count=0   # set up accumulators Before the Loop
    total=0
    for s in scores: #looping through each s in the list
        if s>=50:    # only consider count scores that are greater than 50
            count+=1 # increase counter by 1 
            total+= s # add the score to the running total
            return count, total
count, total=count_passing_and_total([45, 65,30,70,80,50])
print(f"Passing count is :{count}")
print(f"Total of passing scores is:{total}")        
