import random
import math
import discrete_gaussian as dg

#for our experiment, we generate datasets by producing linear arrays on {0,1}^n
def gen_dataset(n):
    set = []
    for i in range(n):
        set.append(int(round(random.random())))
    return set

#maximum value of delta under the Discrete Gaussian privacy guarantee (fix sensitivity at 1)
def pick_delta(var, epsilon):
    return (math.pow(math.e, -1 * math.pow(round(epsilon * var), 2))) / (math.sqrt(2 * math.pi * var))

#implements algorithm 3 of the Histogram tester from DP-Auditorium for my Discrete Gaussian on {0,1}^n
def estimate_divergence(n, epsilon, beta, eta, a, b):
    # lamb = max(4 * n * (1 + (math.pow(math.e, 2 * epsilon))) * math.pow(beta, -2), 12 * (1 + (math.pow(math.e, 2 * epsilon))) * math.pow(eta, -2))
    lamb = 4 * n * (1 + (math.pow(math.e, 2 * epsilon))) * math.pow(beta, -2)
    r = dg.st.poisson.rvs(lamb)
    print(f"sample count {r}")
    sample_a = []
    sample_b = []
    for x in range(r):
        sample_a.append(a[round(dg.st.uniform.rvs(loc=0,scale=(n-1)))])
    for y in range(r):
        sample_b.append(b[round(dg.st.uniform.rvs(loc=0,scale=(n-1)))])
    counts_a = [0,0]
    counts_b = [0,0]
    ranges = []
    for z in range(r):
        if sample_a[z] == 1:
            counts_a[1] += 1
        else: 
            counts_a[0] += 1
        if sample_b[z] == 1:
            counts_b[1] += 1
        else:
            counts_b[0] += 1
    for c in range(2):
        ranges.append(float(counts_a[c] - (math.pow(math.e, epsilon) * counts_b[c])) / float(r))
    print(f"count results [{counts_a[0]},{counts_a[1]}] and [{counts_b[0]},{counts_b[1]}]")
    # divergence = (-1 * eta)
    divergence = 0
    for w in range(len(ranges)):
        divergence = max(divergence, ranges[w])
    print(f"divergence result: {divergence}")
    return divergence

def histogram_tester(t, n, epsilon, var, beta, eta):
    delta = pick_delta(var, epsilon)
    print(f"Delta = {delta}")
    for i in range(t):
        a = gen_dataset(n)
        b = a
        b[len(b) - 1] = (b[len(b) - 1] + 1) % 2
        print("Neighboring datasets created")
        a = dg.gaussians_from_array(a, var)
        b = dg.gaussians_from_array(b, var)
        print("Neighboring datasets randomized")
        d1 = estimate_divergence(n, epsilon, beta, eta, a, b)
        d2 = estimate_divergence(n, epsilon, beta, eta, b, a)
        print("Divergences estimated")
        if max(d1, d2) > delta:
            print(f"W.P. 1 - {beta}, the mechanism is not private.")
            return False
        else:
            print(f"Trial {i+1} clear!")
    print("Privacy guarantee upheld!")
    return True

def main():
    #add test stuff as needed
    t = int(input("type t: "))
    n = int(input("type n: "))
    epsilon = float(input("type epsilon: "))
    var = float(input("type var: "))
    beta = float(input("type beta: "))
    eta = float(input("type eta: "))
    histogram_tester(t,n,epsilon,var,beta,eta)
    return 0

if __name__ == "__main__":
    main()