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



def run_converter():
    units = ["km_to_miles", "miles_to_km", "kg_to_lb", "lb_to_kg", "m_to_ft"]
    factors = [0.621371, 1.60934, 2.20462, 0.453592, 3.28084]
    count=0
    while True:
        choice= input("Enter your conversion type (or 'quit' to exit):") .strip().lower()
        if choice=="quit" or not choice:
            print("Good bye")
            break
        factor=get_conversion_factor(units,factors,choice)
        if factor is  None:
            print( "Unknown conversion type")
        else:
            value= float(input("Enter value:"))
            result=round(value*factor,2)
            count+=1
            print(f"{value} {choice} ={result}")


    badge = evaluate_count(count)
    print(f" Session Complete! Total conversions: {count} and Status :{badge}") 

if __name__ == "__main__":
 run_converter() 