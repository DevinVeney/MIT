
# Part A 
def calculate_months():
    semi_annual_raise=float(input("Enter your semi-annual raise: "))# Part B 
    annual_salary=float(input("Enter your annual salary: "))
    total_cost=float(input("Enter the cost of your dream home: "))
    portion_saved=float(input("Enter the percent of your salary to save, as a decimal: "))
    portion_down_payment=0.25*total_cost
    current_savings=0
    r=0.04
    monthly_salary=annual_salary/12
    counter = 0


    while (current_savings < portion_down_payment):
        monthly_salary=annual_salary/12 #Part B
        counter += 1
        if counter % 6 == 0: #Part B
            annual_salary = annual_salary + annual_salary * semi_annual_raise
        current_savings = current_savings + current_savings * r/12
        current_savings = current_savings + monthly_salary * portion_saved
        
        
    return counter
print(calculate_months())

