import scipy.stats as st
import random

# Implementation of some sparse kernel mechanisms described in Zamani et al

# Radius-truncated sparse Skellam mechanism from p.6

#Produces M^Sk_(u,r) (y | x) given x, y, r, u

def radius_skellam(r: int, x: int, y: int, mu):
    zsk = 0.0
    for item in range(x - r, r+1+x, 1):
        if abs(item - x) <= r:
            zsk += st.skellam.pmf(item, mu, mu) #symmetric Skellam distribution for all valid r
    if abs(y - x) <= r:
        return st.skellam.pmf((y - x), mu, mu) / zsk

    #if outside the radius, M(y | x) = 0
    return 0

def radius_skellam_selection(r: int, x: int, mu):
    pdf = []
    for item in range(x - r, r+1+x, 1):
        i = item - (x - r)
        # print (f"item = {item}, x = {x}, r = {r}, i = {i}")
        if item == x - r:
            pdf.append(radius_skellam(r,x,item,mu))
        # elif item == r:
        #     pdf.append(1)
        else:
            pdf.append(radius_skellam(r,x,item,mu) + pdf[i-1])
    for i in range(len(pdf)):
        pdf[i] /= pdf[len(pdf) - 1]

    rng = random.random()
    for j in range(len(pdf)):
        if rng <= pdf[j]:
            return (j - r + x)

    print("failed - returning")
    return r + 1

def main():
    #add test stuff as needed
    with open('sk_result.txt','w') as f:
        for i in range(2000):
            f.write(str(radius_skellam_selection(3,2,2)) + "\n")
    return 0

if __name__ == "__main__":
    main()