# One-shot parity with adaptive threshold detectors

## Counting task

The input is a single-mode Fock state with unknown occupation n between 0 and N inclusive. Return its parity on every shot. Use any passive linear optics with vacuum ancillas, destructive threshold detectors, arbitrary lossless storage between taps, classical randomness and feedforward. Each detector gate can be used once and consumes one unit of budget, even when reusing the same physical detector. A detector of efficiency η misses each incident photon independently with probability 1−η. A dark event occurs independently with probability 1−exp(−d) per gate. A click is the union of a dark event and any detected photon. Undetected photons in a measured mode are discarded. There is no local oscillator, squeezing, ancillary photon or nondemolition test.

Maximize the minimum over n of twice success minus one. Let M be the upper bound on detector gates along every history. Suppose, as N increases,

```math
M/N^2\to b>0,\qquad N(1-\eta)\to\alpha,\qquad N^2 d\to\beta ,
```

where the three limits are finite and the noise parameters are nonnegative. Then the optimal minimax bias tends to

```math
\exp\left[-2\alpha-\frac{1}{u}-2\beta u\right],
\qquad
u=\min\{b,(2\beta)^{-1/2}\}.
```

Interpret the second argument of the minimum as infinity at β=0. The optimal limiting success probability is one half plus half this bias.

## Design

Use the smaller of M and ⌊uN²⌋ gates, at least one for the finite startup cases. Split the occupied mode uniformly over those gates and return the parity of the click count. A single-mode input can realize this division by sequential lossless taps extracting 1/k of the remaining intensity with k bins left. The only retained classical variable needed for the final decision is one parity bit. This counts detector gates and optical input assumptions, without optimizing optical depth, timing jitter or switch insertion loss.

For b=1, α=0.2 and β=0.5 the limiting bias is exp(−2.4), about 0.090718. Increasing b at the same scaled noise does not raise this value. Under the same finite scaled noises, M=o(N²) gives zero limiting bias by monotonicity and the positive-b formula with b arbitrarily small.

## Proof route

[A signed Poisson tree and a fixed-count bound](signed-counts.md) gives the argument. [Prior work](../references/README.md) identifies the tools used. The [finite checks](../verification/README.md) probe the model and its boundary cases.
