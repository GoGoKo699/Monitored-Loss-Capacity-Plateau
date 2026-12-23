# What the plateau means for a transmitter

[Home](../README.md) · [Peak proof](peak.md) · [Numerical certificate](../verification/README.md)

The detector sends the receiver information about missing photons. Its measurement also leaves a copy of the count outside the receiver. Any quantum code must work in the presence of that copy. This is why one must compare the information available in **two** noisy counts.

## Why rare occupations matter

The uncertainty of a binomial count grows on the scale of the square root of the photon number. Very distant ranges of brightness are therefore easy for the weaker output to distinguish. A code gains little from mixing an extremely bright component with a much dimmer one. Since the bright component by itself falls below the optimum, the [threshold argument](plateau.md) limits the weight it can have.

A strict cutoff has another effect. Suppose the largest occupied level is $`m`$. Adding a small probability at $`m+1`$ creates a new outcome in each thinned count. The stronger output gains more information from it. This explains why every finite ceiling can be improved. The [peak converse](peak.md) shows that even redesigning the probabilities at all the lower levels cannot eliminate this loss.

The optimizing law describes an **average encoded quantum state**. The protocol does not ask the sender to sample a classical intensity and transmit the sampled number. A code can use superpositions and correlations. Its mean budget averages over logical messages and channel uses. The hard ceiling restricts the support of each mode of the signal entering the splitter.

## Which rate can actually be approached?

For any fixed budget at or above $`E_*`$, rates strictly below the plateau are attainable with vanishing error. For each desired gap one can first truncate the optimal law to a sufficiently large finite window, then choose a long code on that subspace. The cutoff order concerns error in **rate**. It gives neither a block length for a prescribed fidelity nor a circuit cost.

The Gaussian gap applies when the one-mode marginals of the *average* input are Gaussian. It does not rule out individual Gaussian constituents of an ensemble whose average is non-Gaussian. Nor does it price the hardware needed to prepare the desired state.

## Boundaries and changes to the experiment

- **No counted light.** If $`c=0`$ and $`a>b>0`$, the channel is ordinary pure loss. Its [capacity](https://arxiv.org/pdf/1609.01997) in nats is $`g(aE)-g(bE)`$. The derivative is positive since $`x\ln(1+1/x)`$ increases with $`x>0`$. It approaches $`\ln(a/b)`$ only in the infinite-energy limit. The finite plateau proof loses its positive correction.
- **No unseen loss.** If $`b=0`$ and $`0\lt a\lt1`$, the rate is unbounded. In the [thinning formula](model.md), $`r=1`$ so $`H(U)-H(V)\ge0`$ on a geometric input. The other term is the mean of $`h_X(a)`$, which diverges as the input escapes. At $`a=1`$ the channel is the identity.
- **Symmetric or stronger unseen port.** If $`a\le b`$, the unobserved system together with the copied record can simulate the receiver. Even unlimited energy gives zero rate.
- **Coarser or coherent detection.** Saturating the count display merges detector outcomes. This can only decrease capacity by data processing. A detector that measures superpositions of occupations changes the channel itself. The present converse does not bound all such measurements.

The value of the first saturation energy at a given splitter, the detailed support of the optimizer and the sharp constants in the peak exponent remain interesting quantitative questions. The results do not assume that every number state has positive weight.

[Return to the main result](../README.md) · [Attribution](../references/RELATED_WORK.md)
