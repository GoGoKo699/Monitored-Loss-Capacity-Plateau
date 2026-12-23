# Related work and proof dependencies

[Main result](../README.md) · [Bibliography](references.bib)

## The closest comparison

[Optical Detector Capacity](https://github.com/GoGoKo699/Optical-Detector-Capacity/tree/4184abe539bfaa6f8f73086d5fd5a5992efad2ae) studies the same vacuum splitter. Its [capacity reduction](https://github.com/GoGoKo699/Optical-Detector-Capacity/blob/4184abe539bfaa6f8f73086d5fd5a5992efad2ae/science/capacity_reduction.md) and [counting bounds](https://github.com/GoGoKo699/Optical-Detector-Capacity/blob/4184abe539bfaa6f8f73086d5fd5a5992efad2ae/science/counting_bounds.md) give the exact optimization for counting, its thinning identity, the row-sum entropy bound and a thermal trial family. Those are the starting point of [the model](../science/model.md).

Its [uniform laws](https://github.com/GoGoKo699/Optical-Detector-Capacity/blob/4184abe539bfaa6f8f73086d5fd5a5992efad2ae/science/uniform_laws.md) determine counting capacity to bounded additive error in a joint energy and loss regime. Even an arbitrarily accurate estimate of the limiting rate could leave open whether any finite budget attains it. Here we hold the fractions fixed, prove strict gain over every escaping sequence, control the optimal tails, and bound the loss after reoptimizing under a hard per-mode cap. This also yields a separation from Gaussian marginals of the average input.

[Partial Monitoring Capacity, section 4](https://github.com/GoGoKo699/Partial-Monitoring-Capacity/blob/8d1970ffa3dd0b3e5b4cf661911e8b5c1ea5549e/science/capacity.md) permits a joint quantum measurement of the collected modes. Its optical rate in nats is $`g(aE)-g(bE)`$ for $`a>b`$. An individual photon counter implements a particular measurement. Unrestricted access to its classical transcript cannot reproduce a general coherent measurement of the original fields. The qubit counting comparison there retains only vacuum and one excitation per input.

## External results used here

- **Coding.** [Wilde and Qi, arXiv:1609.01997v2](https://arxiv.org/abs/1609.01997v2), Condition 1 and Theorem 3, establish the energy-constrained single-use formula for degradable channels under stated finiteness conditions. Their pure-loss example also gives the unmonitored boundary. Our [channel proof](../science/model.md) verifies those conditions including the classical output.
- **Continuity.** [Winter, arXiv:1507.07775v6](https://arxiv.org/abs/1507.07775v6), Lemma 2 and the energy-constrained entropy bounds, justify the finite-reference decoding argument and entropy continuity in phase averaging. The compactness argument at the plateau derives its own uniform moment bound.
- **Asymptotics.** [Adell, Lekuona and Yu, arXiv:1001.2897](https://arxiv.org/abs/1001.2897), Corollary 1 and its preceding expansion, give binomial entropy estimates. We [derive the needed coefficient](../science/escape.md) explicitly. Averaging its inverse-number term over a geometric input decides the direction of approach to the bright limit.
- **Gaussian states.** [Fiurášek, Lachman and Filip, arXiv:2107.09380](https://arxiv.org/pdf/2107.09380#page=6), just before Eq. (4), give the Gaussian Husimi density. The [uniform gap proof](../science/peak.md) combines that fact with compactness and the lower tail estimate.
- **Background.** [Wilde, arXiv:1106.1445v8](https://arxiv.org/abs/1106.1445v8), sections 10.5–10.6, 11.8 and 13.5, supplies the finite-dimensional language for the [learning bridge](../learning/WILDE_BRIDGE.md).

## Other count models

The [detected-jump channel](https://arxiv.org/abs/1008.3350) of Grassl, Ji, Wei and Zeng uses a qubit decay record. A fixed finite input dimension precludes the escape question. [Soltani and Rezki](https://arxiv.org/abs/2101.03650) investigate a difference of mutual informations for degraded Poisson observations. There a real intensity selects a Poisson law. Here an integer selects the number of Bernoulli trials, and a fixed trial number bounds every count above. The new-output argument in [the plateau proof](../science/plateau.md) uses this support boundary.
