import random

def vedic_otp(digits=4):
    base = 10 ** digits
    num = random.randint(10000, 99999999)

    part1 = num % base
    part2 = num // base

    otp = (part1 + part2) % base
    return str(otp).zfill(digits)