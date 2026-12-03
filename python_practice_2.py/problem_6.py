def onionless(ketchup,mustard,onion):
    #return whether the customer doesn't want onions
    return not onion

def wants_all_toppings(ketchup,mustard,onion):
    return not(not ketchup or not mustard or not onion)

def wants_no_topping(ketchup,mustard,onion):
    return not(ketchup or mustard or onion)

def exactly_one_sauce(ketchup,mustard):
    return (ketchup and not mustard) or (mustard and not ketchup)