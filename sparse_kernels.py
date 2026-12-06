import scipy.stats as st
import random

# Implementation of some sparse kernel mechanisms described in Zamani et al

# Radius-truncated sparse Skellam mechanism from p.6

#Produces M^Sk_(u,r) (y | x) given x, y, r, u

def radius_skellam(r: int, x: int, y: int, mu):
    zsk = 0.0
    for item in range((-1 * r), r+1, 1):
        zsk += st.skellam.pmf(item, (mu / 2), (mu / 2)) #symmetric Skellam distribution for all valid r

    if abs(y - x) <= r:
        return st.skellam.pmf((y - x), (mu/2), (mu/2))

    #if outside the radius, M(y | x) = 0
    return 0

def radius_skellam_selectino(r: int, x: int, mu):
    pdf = []
    i = 0
    for item in range((-1 * r), r+1, 1):
        if i == 0:
            pdf.append(radius_skellam(r,x,item,mu))
        else:
            pdf.append(radius_skellam(r,x,item,mu) + pdf[i-1])

    rng = random.random()
    for j in range(len(pdf)):
        if rng <= pdf[j]:
            return (j - r)

    return r + 1