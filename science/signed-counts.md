# A signed Poisson tree and a fixed-count bound

## Give the receiver a prior

For a converse, choose a random occupation with Poisson mean λ=N−N^(2/3). The probability of exceeding N vanishes by Chebyshev's inequality. The minimum signed score over allowed numbers is at most its expectation under the truncated prior. Since scores lie between −1 and 1, using the full prior changes this upper bound by at most twice the discarded probability, uniformly in the receiver.

For one populated input port the Fock amplitudes after any passive unitary have multinomial number probabilities. Projecting one tapped port onto a particular number leaves all remaining photons in a single transformed mode. A destructive threshold outcome therefore has a classical description even after an adaptive tap. Under the Poisson prior the tapped and remaining counts are independent Poisson variables. Given the observed history the remaining normalized optical direction and mean are known from the chosen settings. The parity of the original input is the product of the parities of the removed counts, including undetected photons and any final remainder.

For binary decisions the best Bayesian bias is the sum over transcripts of the absolute signed mass, where each mass is the even probability minus the odd probability on that transcript. This follows by choosing the more likely parity at each leaf.

## What one tap preserves

Suppose a gate takes incident mean m and put x=ηm. Independent Poisson splitting separates missed mean (1−η)m. Its unobserved parity contributes exp(−2(1−η)m). For the detected portion the signed mass of silence is exp(−x−d), since no detected photons permits only even detected parity. The signed mass of a click is the total exp(−2x) minus the silence contribution. Hence the remaining factor is

```math
g_d(x)=e^{-x-d}+|e^{-2x}-e^{-x-d}|
=\begin{cases}e^{-2x}&x\le d,\\
2e^{-x-d}-e^{-2x}&x>d .
\end{cases}
```

The low-intensity branch can have a click favoring even parity. Automatically changing the sign on every click would lose that feature.

## Why feedback cannot improve the prior optimum

After either outcome the independent remaining mode has the same mean. Its optimal signed score is the same for both branches, because a known sign from the prefix may be reversed at the end. Induct backward from an unused mean m, whose best score is exp(−2m). For every tap, the sum of absolute prefix masses multiplies the optimal continuation. Thus a deterministic list of tap means does as well as the best adaptive tree. Unused intensity can be represented by a final discarded mode. Passive optics can realize any such list summing to the allowed input intensity.

Factor out exp(−2(1−η)λ) from the complete list, including discarded intensity. The remaining available mean is X=ηλ. Any tap with x≤d acts like discarding x. For x>d, log g has derivative

```math
-1+\frac{1}{2e^{x-d}-1},
```

which decreases from zero toward −1. Moving discarded intensity into any active tap improves the objective, because discarding has slope −2. Equalizing the means of the active taps improves it by concavity. Including the case of discarding everything gives the exact prior optimum

```math
e^{-2(1-\eta)\lambda}
\max\left\{e^{-2X},\ \max_{1\le k\le M}g_d(X/k)^k\right\}.
```

For k/N² tending to u′>0, the exponent from the taps is −1/u′−2βu′+o(1). Indeed log g on the upper branch is −x²−2d+O(x³+xd+d²) at this scale. If k=o(N²), the tap product vanishes. To see this, use g_d(x)≤g₀(x) and −log g₀(x) bounded below by a positive constant times min(x²,x), by Taylor expansion and continuity up to the large-x limit. Thus every maximizing subsequence with nonvanishing score uses a positive quadratic fraction. Optimizing over that fraction gives the claimed upper bound.

## Return to an actual number state

Let k/N²→u as in the design. Consider any sequence of inputs with n/N→t in [0,1]. Model the photons by independent uniform bin choices, valid here by the multinomial law. The number lost tends to a Poisson variable of mean αt. Conditional on any fixed loss count the surviving photons are still uniform. Their number of colliding unordered pairs tends to Poisson with mean t²/(2u). One way to see this is to expand factorial moments. For fixed order r the ordered lists of r disjoint pairs contribute the falling factorial of the surviving count of order 2r divided by (2k)ʳ. A list on v vertices with c connected components contributes at most a constant times Nᵛ/k^(v−c). Any overlapping list has v>2c and vanishes. These moments determine the Poisson law. Conditioning on tight loss counts gives joint independence in the limit. When t=0 both errors vanish by their first moments.

Triple occupancy has probability O(N³/k²). Apart from that event each colliding pair reduces the click count by one. The independent number of dark events converges to Poisson with mean βu and the probability of any dark event on an occupied bin is at most Nd. Thus the limiting parity bias equals

```math
\exp[-2\alpha t-t^2/u-2\beta u].
```

The minimum occurs at t=1. This subsequence argument also applies to a sequence of least-favorable occupations by compactness of the interval, giving the required uniform minimax conclusion.

[Model and theorem](README.md) · [Verification](../verification/README.md)
