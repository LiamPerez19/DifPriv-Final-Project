import random
import math
import sparse_kernels as sp

def estimate_divergence(radius, epsilon, beta, eta, d1, d2):
    #define universe size and sample size
    m = (2*radius)+1 #universe of size m refers to {-r, 1-r, ..., 0, ..., r-1, r}
    lmb = max(4 * m * (1 + math.pow(math.e, 2 * epsilon)) * math.pow(beta, -2), 12 * (1 + math.pow(math.e, 2 * epsilon)) * math.pow(eta, 2))
    r = sp.st.poisson.rvs(lmb)

    #generate two samples of size r, construct histograms
    counts_1 = [0] * m
    counts_2 = [0] * m
    for i in range(r):
        rng = round(sp.st.uniform.rvs(loc=0,scale=499))
        counts_1[d1[rng]] += 1
        counts_2[d2[rng]] += 1

    #test histogram divergence
    zsum = 0.0
    rec = float(1.0 / r)
    for j in range(m):
        test = float(counts_1[j] - (math.pow(math.e, epsilon) * counts_2[j])) * rec
        test2 = float(counts_2[j] - (math.pow(math.e, epsilon) * counts_1[j])) * rec
        zsum += max(0,test,test2)

    return (-1 * eta) + zsum

def main():
    epsilon = float(input("Enter the value of epsilon: "))
    r = int(input("Enter the radius: "))
    mu = int(input("Enter the value of mu: "))
    dlt = float(input("Enter the value of delta: "))
    successes = 0
    for num in range(10):
        a = []
        b = []
        for j in range(500):
            a.append(round(sp.st.uniform.rvs(loc=(-r),scale=((2*r)+1))))
            b.append(a[j])
        b[499] = round(sp.st.uniform.rvs(loc=(-r),scale=((2*r)+1)))
        print("Two neighboring datasets created")
        for i in range(500):
            a[i] += sp.radius_skellam_selection(r, a[i], mu)
            if a[i] > r: a[i] -= ((2*r)+1)
            b[i] += sp.radius_skellam_selection(r, b[i], mu)
            if b[i] > r: b[i] -= ((2*r)+1)
        print("Mechanism run on both datasets")
        f1 = estimate_divergence(r,epsilon,0.33,0.33,a,b)
        print(f"f1 = {f1}")
        f2 = estimate_divergence(r,epsilon,0.33,0.33,b,a)
        print(f"f2 = {f2}")
        if max(f1,f2) > dlt:
            print(f"W.P. 2/3 the mechanism is not ({epsilon},{dlt})-DP")
        else:
            print(f"W.P. 2/3 the mechanism is ({epsilon},{dlt})-DP")
            successes += 1
        print(f"Trial number {num+1} clear")
    print(f"successes = {successes}")
    return

if __name__ == "__main__":
    main()