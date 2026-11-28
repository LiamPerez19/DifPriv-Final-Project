import scipy.stats as st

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