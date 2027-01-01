# Reading map

[Worked tutorial](tutorial.md) · [Scientific statement](../science/README.md)

## Source bridge

Use John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the author's 2018 prepublication draft. Use §§1.2.2 and 2.3.1 for conditional probability and a measurement expressed as effects. The silence effect is diagonal in photon number. Section 3.1.1 explains why absolute likelihood differences select the best binary decision. Here those differences are signed masses on a branching record. The occupancy law and the restriction to passive taps provide the additional optical input.

The first 11 steps connect the physical inputs with the mathematical question. The remaining 19 follow the proof from its local mechanism to the complete operational claim. Read each stage in order. Each row builds on the preceding step unless another dependency is named.

## Background

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M01 | What information is requested? | Distinguish parity from the complete number. | [Model](../science/README.md) |
| M02 | What does one detector report? | Translate saturation into a binary measurement. | [§2.3.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M03 | Where can a false click occur? | Treat every activated gate as a separate opportunity. | [Model](../science/README.md) |
| M04 | What happens to missed photons? | Keep their parity while tracing their measured mode. | [Model](../science/README.md) |
| M05 | Which optical states are allowed? | Identify why only one input carries photons. | [Model](../science/README.md) |
| M06 | How does passive splitting distribute particles? | Relate output occupations to multinomial weights. | [Prior](../science/signed-counts.md) |
| M07 | What survives a tap? | Condition on the removed count to recover one occupied direction. | [Prior](../science/signed-counts.md) |
| M08 | How is the score normalized? | Convert success to a signed correlation. | [Model](../science/README.md) |
| M09 | How can a prior upper-bound the worst case? | Average over supported occupations. | [§1.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M10 | What does a complete decision rule need? | Choose signs individually using the transcript likelihoods. | [§3.1.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) |
| M11 | Why is collision avoidance insufficient? | Allow even errors in the parity score. | [Model](../science/README.md) |

## Research argument

| Step | Question | Understanding target and connection | Source |
|---|---|---|---|
| M12 | Which prior simplifies the tree? | Make tapped and remaining occupations independent. | [Prior](../science/signed-counts.md) |
| M13 | Why can large occupations be retained in the proof? | Bound the discarded probability uniformly. | [Prior](../science/signed-counts.md) |
| M14 | What does Poisson thinning accomplish? | Separate lost intensity from the detectable count. | [One tap](../science/signed-counts.md) |
| M15 | What signed mass accompanies silence? | Use the no-dark probability and zero detectable count. | [One tap](../science/signed-counts.md) |
| M16 | When is a click misleading? | Find the point where the click contribution changes sign. | [One tap](../science/signed-counts.md) |
| M17 | What is the final unused mode worth? | Evaluate its expected parity. | [Feedback](../science/signed-counts.md) |
| M18 | Why do two continuations have the same value? | Compare their identical remaining Poisson laws. | [Feedback](../science/signed-counts.md) |
| M19 | How can an adaptive plan be simplified? | Multiply one-step optimal factors backward. | [Feedback](../science/signed-counts.md) |
| M20 | Which taps can be discarded? | Compare weak taps with the unused-mode slope. | [Feedback](../science/signed-counts.md) |
| M21 | How should active intensities be apportioned? | Use the concavity of log score. | [Feedback](../science/signed-counts.md) |
| M22 | What rules out a smaller budget? | Control both small and large intensities. | [Feedback](../science/signed-counts.md) |
| M23 | How is the detector cutoff selected? | Balance the two terms in the limiting exponent. | [Feedback](../science/signed-counts.md) |
| M24 | How do fixed inputs test the prior result? | Return to independent bin assignments at given n. | [Fixed input](../science/signed-counts.md) |
| M25 | Why count disjoint pairs? | Identify the factorial moments that remain finite. | [Fixed input](../science/signed-counts.md) |
| M26 | Why can triple hits be ignored? | Bound the total number of possible triple collisions. | [Fixed input](../science/signed-counts.md) |
| M27 | Which dark events affect the sign? | Exclude occupied bins with a union bound. | [Fixed input](../science/signed-counts.md) |
| M28 | Why do the three factors multiply? | Combine loss conditioning with independent dark noise. | [Fixed input](../science/signed-counts.md) |
| M29 | Which input is hardest? | Minimize the limiting bias over the occupied fraction. | [Fixed input](../science/signed-counts.md) |
| M30 | Why does the bound hold uniformly? | Apply compactness to the least favorable sequence. | [Fixed input](../science/signed-counts.md) |
