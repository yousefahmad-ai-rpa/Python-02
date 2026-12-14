#!/usr/bin/env python3
from decimal import Decimal

number = Decimal(input())

if number < 0:
    print("This number is negative.")
elif number > 0:
    print("This number is positive.")
else:
    print("This number is both positive and negative.")
