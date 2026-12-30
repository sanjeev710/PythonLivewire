salary = int(input("Enter your salary: "))
experience = float(input("Enter your experience: "))
performance  = float(input("Enter your rating: "))
bonus = 0

if(salary < 25000 and performance > 7):
    if(experience < 3):
        bonus = 0.20
    else:
        bonus = 0.30
elif((salary >= 25000 and salary < 50000) and performance > 7):
    if(experience < 3):
        bonus = 0.20
    else:
        bonus = 0.30
elif((salary >= 50000 and salary < 75000) and performance > 7):
    if(experience < 3):
        bonus = 0.25
    else:
        bonus = 0.35
else:
    if(performance > 7 and experience < 3):
        bonus = 0.30
    else:
        bonus = 0.40

print("Current Salary: ",salary)
print("Salary with bonus: ", salary + (salary * bonus))
