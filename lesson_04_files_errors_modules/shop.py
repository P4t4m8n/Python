"""
A small module used by lesson 4. Read it, but do not edit it.
"""

PRICES = {"pen": 2, "book": 12, "bag": 30}


def price_of(item):
    """Return the price of an item.

    Raises KeyError if the shop does not sell the item.
    """
    return PRICES[item]


if __name__ == "__main__":
    print(price_of("pen"))
