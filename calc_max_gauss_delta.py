import math

for e in range(1,5):
    epsilon = float(e/2)
    for s in range(2,10,2):
        sigma = float(s/3)
        variance = math.pow(sigma, 2)
        rounded = round(epsilon * variance)
        exponent = (float(-1.0 * math.pow(rounded, 2))) / (2 * variance)
        denom = math.sqrt(2 * math.pi * variance)
        output = float(math.pow(math.e, exponent) / denom)
        print(f"Epsilon = {epsilon:0.1f}, sigma = {sigma:0.1f}, result = {output:0.5f}")