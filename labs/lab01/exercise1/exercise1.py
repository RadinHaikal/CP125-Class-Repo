# Lab 01 Exercise 1: Road Trip Budgeter
one_way_km = float()
budget = float()
def is_budget_sufficient(one_way_km,budget):
    cost = ((1/10)*one_way_km*2)*2
    sufficient = bool(cost <= budget)
    return sufficient

results = is_budget_sufficient(one_way_km,budget)

   
