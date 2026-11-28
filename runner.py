import simpy as sp
import discrete_gaussian as dc

#sample agent that just returns 0 or 1 with equal probability - not needed in final code?
def basic(env: sp.Environment):
    yield env.timeout(1)
    return dc.st.bernoulli.rvs(0.5)

#local-DP sampling agent that anonymizes its own input before returning, var currently set to 1
def local(env: sp.Environment):
    yield env.timeout(1)
    return (dc.st.bernoulli.rvs(0.5) + dc.gaussian_sample(1)) % 2


def sampler(env: sp.Environment,x,y):
    while True:
        a = yield env.process(basic(env))
        b = yield env.process(local(env))
        x.append(a)
        y.append(b)


env = sp.Environment()

with open('sample32.txt','r') as f:
    lines = f.readlines()

norm = []
for line in lines:
    norm.append(list(line))

test1 = []
test2 = []
env.process(sampler(env,test1,test2))
env.run(until=len(norm))