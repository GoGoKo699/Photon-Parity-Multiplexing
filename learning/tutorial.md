# Can detector feedback make one-shot photon parity cheaper?

With exactly two photons and two ideal equal bins, both photons choose different bins with probability 1/2. Otherwise they collide. The two-click outcome is even and the one-click outcome is odd, so the parity-of-clicks rule has zero bias for this particular input. A detector that always said even would succeed perfectly here and fail on a one-photon input. The task demands a common rule across all allowed numbers.

## A dark detector changes what a click means

Under a Poisson prior with mean 0.05 in a perfect tap and dark parameter 0.09, silence has signed mass exp(−0.14). The total signed mass is exp(−0.10). The difference is positive. Even after a click the more likely parity is even, so this tap does no better than ignoring that part of the beam.

## Why quadratic hardware

With N input photons and k equally illuminated bins there are N(N−1)/2 possible photon pairs and each pair collides with probability 1/k. Around k=N² the collision count stays finite. If each gate also has dark probability near β/N², increasing the bin count reduces collisions while raising the dark rate. At β=1/2 the two effects balance at k=N². The full proof shows why even an adaptive receiver cannot exploit a different bin allocation to improve the worst-case limit.

[Return to the map](README.md) · [Read the proof](../science/signed-counts.md)
