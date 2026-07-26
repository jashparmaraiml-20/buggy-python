"""
Simple array of lambda functions that is used to calculate the addition
of a number on the fly.
"""


def lambda_array():
    lambda_methods = []
    for i in reversed(range(10)):
        lambda_methods.append(lambda x, i=i: x + i)
    return lambda_methods
