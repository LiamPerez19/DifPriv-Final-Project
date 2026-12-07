import scipy.stats as st
import math
import random

#Implementation of the efficient mechanism for sampling a discrete Gaussian using only computer randomness, from Cannone et all pp.31-33

#Algorithm 1 (efficiently sample Bernoulli(e^-y)) - param is number y >= 0
def bern_sample(y):
    if y < 0:
        return -1
    #case for 0 <= y <= 1
    elif y >= 0 and y <= 1: 
        k = 1
        looping = True
        while looping:
            a = st.bernoulli.rvs(float(float(y) / float(k))) #a is NOT a recursive call
            if a == 0:
                looping = False
            else:
                k += 1
        #return 1 if K is odd and 0 if K is even
        if k % 2 == 1:
            return 1
        return 0
    #case for y > 1
    for k in range(1, (math.floor(y) + 1)):
        b = bern_sample(math.exp(-1)) #b is a recursive call
        if b == 0:
            return 0
    #if none of the e^-1 samples return 0, then return c
    return bern_sample(math.exp(float(math.floor(y) - y))) #c is a recursive call

#Algorithm 2 (use algorithm 1 to efficiently sample discrete Laplace) - params are ints s, t >= 1
def laplace_sample(s: int, t: int):
    if t < 1 or s < 1: 
        return -1 
    z = 0
    outer = True
    while outer:
        u = round(st.uniform.rvs(loc=0,scale=(t-1)))
        d = bern_sample(math.exp(float(float(u * -1) / float(t))))
        if d != 0:
            v = 0
            inner = True
            #generate v from 1 - e^-1
            while inner:
                a = bern_sample(math.exp(-1))
                if a == 0:
                    inner = False
                else: 
                    v += 1
            #check answer validity
            x = u + (t * v)
            y = math.floor(float(x / s))
            b = st.bernoulli.rvs(0.5) #this specific bernoulli sampling does not use algorithm 1 for some reason
            z = (1 - (2 * b)) * y
            if b != 1 or y != 0: #if both conditions fail, the loop restarts from the top
                outer = False
    return z

#Algorithm 3 (using Algorithms 1 and 2 to efficiently sample discrete Gaussian) - parameter is some o^2 > 0
def gaussian_sample(var):
    if var < 0:
        return -1
    y = 0
    t = math.floor(math.sqrt(var)) + 1
    looping = True
    while looping:
        y = laplace_sample(1, t)
        c = bern_sample(math.exp((-1 * math.pow((math.fabs(y) - var) / t, 2)) / (2 * var)))
        if c != 0:
            looping = False
    return y

#helper method to run Algorithm 3 on each item in a list, then return the list of results
def gaussians_from_array(vars, sig2):
    outputs = []
    for v in vars:
        noise = gaussian_sample(sig2)
        final = (v + noise) % 2
        outputs.append(final)
    return outputs

#Testing should be good? It looks right
#IMPORTANT bit of minutia:
#given t = 2 (in other words, floor(sigma) = 1), the mechanism always returns even-number noise
#this is unsuitable for {0,1}^n. Do not provide sigma values on [1,4]

def main():
    #add test stuff as needed
    print(gaussian_sample(1))
    print(gaussian_sample(1))
    print(gaussian_sample(1))
    return 0

if __name__ == "__main__":
    main()