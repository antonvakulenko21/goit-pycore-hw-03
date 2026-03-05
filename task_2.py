import random 

def get_numbers_ticket (min, max, quantinty):
    if min < 1 or max > 1000:
        return[]
    
    if quantinty > (max - min +1):
        return[]
    
    numbers = random.sample(range(min, max +1), quantinty)
    numbers.sort()

    return numbers

lottery = get_numbers_ticket(1,111,3)
print(lottery)

