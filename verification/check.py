"""Small Poisson trees and a fixed-number occupancy recurrence."""
from itertools import product
from math import exp, factorial
import numpy as np


def factor(x, d):
    a = exp(-x-d)
    return a + abs(exp(-2*x)-a)


def signed(x, d, click):
    v = 0.
    for n in range(60):
        no = exp(-d) if n == 0 else 0.
        v += (-1)**n * exp(-x) * x**n / factorial(n) * (1-no if click else no)
    return v


# A three-tap network. The second split depends on the first detector.
mu, d = 1.4, .09
score = 0.
for first, second, third in product(range(2), repeat=3):
    a = .3
    b = .05 if first else .5
    score += abs(signed(a, d, first)*signed(b, d, second)*signed(mu-a-b, d, third))
best = max(factor(mu/k, d)**k for k in range(1, 4))
assert score <= best+1e-12
assert abs(sum(abs(signed(.05, d, z)) for z in range(2))-exp(-.1)) < 1e-12
print(f"adaptive {score:.7f}, optimum under Poisson prior {best:.7f}")

# Update the occupied-bin count with one additional input photon at a time.
for N in (24, 96, 384):
    B, eta, d = N*N, 1-.2/N, .5/N**2
    occupied = np.arange(N+1)
    P = np.eye(1, N+1).ravel()
    loss = eta*(1-occupied/B)
    signs = (-1.)**occupied * (2*exp(-d)-1)**(B-occupied)
    worst = 1.
    for n in range(N+1):
        worst = min(worst, (-1)**n*(P@signs))
        add = P*loss
        P = P-add+np.r_[0, add[:-1]]
    print(f"N={N}, least bias {worst:.7f}")
assert abs(worst-exp(-2.4)) < .002
