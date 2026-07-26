"""
Simple array of lambda functions that is used to calculate the addition
of a number on the fly.
"""


def lambda_array():
    return [lambda x, i=i: x + i for i in range(9, -1, -1)]
