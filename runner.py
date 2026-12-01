import simpy as sp
import discrete_gaussian as dc

#sample agent that just returns 0 or 1 with equal probability - not needed in final code?
def basic(env: sp.Environment):
    yield env.timeout(1)
    return dc.st.bernoulli.rvs(0.5)

#local-DP sampling agent that anonymizes its own input before returning, var currently set to 1
def local(env: sp.Environment,n,sig2):
    yield env.timeout(1)
    x = n[env.now - 1]
    return (dc.st.bernoulli.rvs(x) + dc.gaussian_sample(sig2)) % 2


def sampler(env: sp.Environment,n,y,sig2):
    while True:
        b = yield env.process(local(env,n,sig2))
        y.append(b)

# with open('sample32.txt','r') as f:
#     lines = f.readlines()

# norm = []
# for line in lines:
#     norm.append(list(line))

n = 64 #change as needed for different sample sizes
sig2 = 50 #change as needed for different variances

for i in range(10):
    env = sp.Environment()
    norm = []
    for i in range(n * n):
        norm.append(dc.st.bernoulli.rvs(0.5)) #get n^2 random binary inputs, or n samples of n

    test1 = norm
    central_dp = dc.gaussians_from_array(test1, sig2)

    test2 = []
    env.process(sampler(env,norm,test2,sig2))
    env.run(until=(len(norm)+1))

    means = [0,0,0]
    for i in range(n):
        for j in range(n):
            means[0] += norm[i * n + j]
            means[1] += central_dp[i * n + j]
            means[2] += test2[i * n + j]

    for a in range(len(means)):
        means[a] /= n   

    print(f"{means[0]},{means[1]},{means[2]}")