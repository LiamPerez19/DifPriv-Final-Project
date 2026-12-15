# import simpy
import discrete_gaussian as dg
import random

def local_user(list, var):
    output = dg.gaussians_from_array(list, var)
    for i in range(len(output)):
        output[i] = output[i] % 2
    return output

print("start")
n = 8
var = 0.5
inputs = []
for i in range(n*n):
    inputs.append(round(random.random())) #create n^2 bits (n bits for n users)
print(f"inputs = {inputs}")
mech1 = dg.gaussians_from_array(inputs, var)
for a in range(len(mech1)):
    mech1[a] = mech1[a] % 2
print(f"mech1 = {mech1}")
mech2 = []
for j in range(n):
    test = inputs[(j*n):((j+1)*n)]
    out = local_user(test, var)
    for b in range(len(out)):
        mech2.append(out[b])
print(f"mech2 = {mech2}")

hits = [0,0,0]
for k in range(n*n):
    if inputs[k] == 1: hits[0] += 1
    if mech1[k] == 1: hits[1] += 1
    if mech2[k] == 1: hits[2] += 1
print(f"total number of 1 bits in each mechanism: {hits[0]}, {hits[1]}, {hits[2]}")

avgs=[0,0,0]
for c in range(3):
    avgs[c] = float(hits[c] / n)
print(f"averages: {avgs[0]}, {avgs[1]}, {avgs[2]}")