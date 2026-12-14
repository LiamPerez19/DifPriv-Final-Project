import random
import math
import sparse_kernels as sp

def estimate_divergence(radius, epsilon, beta, eta, mu):
    #define universe size and sample size
    m = (4*radius)+1 #universe of size m refers to {-r, 1-r, ..., 0, ..., r-1, r}
    # lmb = max(4 * m * (1 + math.pow(math.e, 2 * epsilon)) * math.pow(beta, -2), 12 * (1 + math.pow(math.e, 2 * epsilon)) * math.pow(eta, 2))
    lmb = 4 * m * (1 + math.pow(math.e, 2 * epsilon)) * math.pow(beta, -2)
    r = sp.st.poisson.rvs(lmb)
    # print(f"lmb = {lmb}, r = {r}")

    #generate two samples of size r off neighboring datasets, construct histograms
    counts_1 = [0] * m
    counts_2 = [0] * m
    for i in range(r):
        rng = round(sp.st.uniform.rvs(loc=-radius,scale=(radius+1)))
        rng2 = round(sp.st.uniform.rvs(loc=-radius,scale=(radius+1)))
        if i == 1: rng2 += 1
        if rng > radius: rng -= (2 * radius)
        a = sp.radius_skellam_selection(radius, rng, mu)
        b = sp.radius_skellam_selection(radius, rng, mu)
        counts_1[a+(2*radius)] += 1
        counts_2[b+(2*radius)] += 1
    #test histogram divergence
    zsum1 = 0.0
    zsum2 = 0.0
    rec = float(1.0 / r)
    for j in range(m):
        test = float(counts_1[j] - (math.pow(math.e, epsilon) * counts_2[j])) * rec
        test2 = float(counts_2[j] - (math.pow(math.e, epsilon) * counts_1[j])) * rec
        zsum1 += max(0,test)
        zsum2 += max(0,test2)

    # return (-1 * eta) + max(zsum1,zsum2)
    return max(zsum2,zsum1)

def main():
    epsilon = float(input("Enter the value of epsilon: "))
    r = int(input("Enter the radius: "))
    mu = int(input("Enter the value of mu: "))
    dlt = float(input("Enter the value of delta: "))
    successes = 0
    for num in range(10):
        # a = []
        # b = []
        # for j in range(500):
        #     a.append(round(sp.st.uniform.rvs(loc=(-r),scale=((2*r)+1))))
        #     b.append(a[j])
        # b[499] = round(sp.st.uniform.rvs(loc=(-r),scale=((2*r)+1)))
        # print("Two neighboring datasets created")
        # for i in range(500):
        #     a[i] += sp.radius_skellam_selection(r, a[i], mu)
        #     if a[i] > r: a[i] -= ((2*r)+1)
        #     b[i] += sp.radius_skellam_selection(r, b[i], mu)
        #     if b[i] > r: b[i] -= ((2*r)+1)
        # print("Mechanism run on both datasets")
        f1 = estimate_divergence(r,epsilon,0.33,0.33,mu)
        print(f"max(f1,f2) = {f1}")
        if f1 > dlt:
            print(f"W.P. 2/3 the mechanism is not ({epsilon},{dlt})-DP")
        else:
            print(f"W.P. 2/3 the mechanism is ({epsilon},{dlt})-DP")
            successes += 1
        print(f"Trial number {num+1} clear")
    print(f"successes = {successes}")
    return

if __name__ == "__main__":
    main()