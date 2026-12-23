# How a photon count enters quantum capacity

[Home](../README.md) · [Milestones](MILESTONES.md) · [Channel model](../science/model.md)

A detector catches some light escaping from a lossy link. Its record can help a receiver recover a quantum message. Why would increasing the sender's mean power eventually cease to help, even though forbidding very bright signals always costs rate?

The starting point is Mark M. Wilde, [*From Classical to Quantum Shannon Theory*, arXiv:1106.1445v8, 14 July 2019](https://arxiv.org/pdf/1106.1445v8). Four sections connect the detector to the optimization.

## One photon and a click

Consider an average input that is an equal mixture of vacuum and one photon. A photon goes to the receiver with probability 1/2, the unseen port with probability 1/4 and the detector with probability 1/4. The detector thus clicks with probability 1/8. A click leaves both other ports empty. Without a click, the conditional probabilities of a photon at the receiver and unseen port are respectively

```math
\frac{1/4}{7/8}=\frac27,
\qquad
\frac{1/8}{7/8}=\frac17.
```

Both sides carry the same classical record, so its entropy cancels. Writing $`h_{\mathrm{bit}}`$ for binary entropy in bits, the input gives coherent information

```math
\frac78\left[h_{\mathrm{bit}}(2/7)-h_{\mathrm{bit}}(1/7)\right]
```

in qubits per use. The factor 7/8 keeps every trial in the accounting. The average input describes an ensemble used for quantum coding. Measuring the occupation of each outgoing signal at the sender would erase coherence. See the [independent small cases](../verification/README.md#independent-small-cases).

## Reading Wilde in the channel's notation

| Section | Translation to the optical problem |
|---|---|
| §13.5, Theorem 13.5.1 | The channel output here is the pair $`Y=BK`$, with received mode $`B`$ and detector count $`K`$. The complement is $`Z=WK'`$, with unseen mode $`W`$ and a copy of the count. Attenuating $`B`$ with retention $`b/a`$ and keeping the count simulates $`Z`$. This is the degradation needed for additivity. |
| §13.5, Theorem 13.5.2 | Coherent information $`S(Y)-S(Z)`$ is concave in the input. Phase rotations preserve the two entropies. Averaging them leaves a photon-number law $`P`$ without decreasing the objective. |
| §11.8 | Quantum relative entropy decreases under a channel. Apply this to the block output and the product of its marginals. Degradation reduces total correlation, so correlations between modes cannot lift coherent information above the sum of the one-mode values. |
| §§10.5–10.6 | For the diagonal average state, relative entropy and conditional mutual information become classical. The input count $`X`$ is thinned to two totals $`U,V`$. Coupling the weaker count through the stronger one turns the gain from mixing laws into conditional information about the mixture label. |

Wilde uses bits. The proofs use natural logarithms, so divide their rates by $`\ln 2`$ to recover qubits per mode. In the proofs $`h_n(t)`$ always denotes the entropy of a binomial law with $`n`$ trials.

## What the optical problem adds

**Infinite dimension.** A fixed photon ceiling leaves a finite input space. A mean budget allows arbitrarily large occupations. The [coding argument](../science/model.md#why-one-use-controls-arbitrary-codes) checks finite output entropies and the number observable's Gibbs condition before applying [Wilde and Qi, Theorem 3](https://arxiv.org/pdf/1609.01997#page=16). This research theorem supplies energy-constrained coding. The book explains why the degradation step matters.

**Where the maximum lies.** The [escape bound](../science/escape.md) limits laws moving entirely to high counts. A small correction to binomial entropy puts a thermal input of finite mean above that limit. A rare bright component could still carry unbounded mean. The [threshold argument](../science/plateau.md) controls how much information mixing that component can add, and hence how large the component can be.

**Why truncation loses.** A finite mean permits a tail of rare bright signals. Removing that tail gives one achievable rate. To establish the cost of *any* ceiling, the [peak proof](../science/peak.md) also lets the sender change every probability below it. Compensating one thinning by another connects the loss to the square root of the photon ceiling.

[Continue to the milestones](MILESTONES.md) · [Read the channel model](../science/model.md)
