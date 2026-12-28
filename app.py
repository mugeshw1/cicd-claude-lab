def total(price, quantity):
    if price < 0 or quantity < 0:
        raise ValueError('Negative values are not allowed')
    return price + quantity
