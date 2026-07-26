"""
Simple python script to read a json file of loan
then add perform some calculations on the data
"""
from json import load


def read_file():
    with open('loans.json', 'r') as json_file:
        data = load(json_file)
        return data


def calculate_unpaid_loans(data):
    loans = data["loans"]
    unpaid = [loan["amount"] for loan in loans if loan["status"] == "unpaid"]
    return sum(unpaid)


def calculate_paid_loans(data):
    loans = data["loans"]
    paid = [loan["amount"] for loan in loans if loan["status"] == "paid"]
    return sum(paid)


def average_paid_loans(data):
    loans = data["loans"]
    paid = [loan["amount"] for loan in loans if loan["status"] == "paid"]
    total = sum(paid)
    count = len(paid)
    return total / count if count else 0.0
