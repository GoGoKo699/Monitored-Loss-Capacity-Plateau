# Mean power and peak photon number

[Home](../README.md) · [Wilde bridge](WILDE_BRIDGE.md) · [Scientific starting point](../science/model.md)

The first 13 milestones connect the optical apparatus to a single optimization that applies to arbitrary quantum codes. The remaining 17 explain the two distinct obstacles in that optimization. An optimum might escape to infinite energy, and reoptimizing below a photon ceiling might eliminate the cost of the missing tail. Section numbers refer to [Wilde's textbook](WILDE_BRIDGE.md#reading-wilde-in-the-channels-notation).

## Background and preliminaries

### M01 — Where does a photon go?

Start with one excitation and vacuum auxiliary modes. Distinguish the three amplitudes from the fractions $`a,b,c`$ obtained by squaring them. These fractions determine both the signal and the record in the [splitter model](../science/model.md#the-channel-and-its-costs).

### M02 — What does a click reveal?

Using M01, condition an equal vacuum and one-photon mixture on the detector result. Explain the two residual occupation probabilities conditional on no click and why the click branch still counts toward the rate. [One-photon example](WILDE_BRIDGE.md#one-photon-and-a-click)

### M03 — Who holds the record?

From M02, represent the detector by copying the count basis into two registers. Tracing out either copy makes the other classical. Identify the complete output and complement before taking the entropy difference in §13.5. [Flagged channel](../science/model.md#why-one-use-controls-arbitrary-codes)

### M04 — When can the receiver simulate the complement?

Combine M01 and M03. Split off the detector first and calculate the extra attenuation that reproduces the unseen port for each count. Explain why the simulation reverses at $`a\le b`$. [Degradation](../science/model.md#why-one-use-controls-arbitrary-codes) · §13.5

### M05 — What is the communication task?

Building on M03, track a logical reference through encoding, transmission and decoding. Relate fidelity on all branches to the asymptotic rate, and distinguish the mean budget from the allowed input subspace in each mode. [Resources](../science/model.md#the-channel-and-its-costs)

### M06 — Why can one mode bound a block?

Use M04–M05 and §§11.8, 13.5. Explain how degradation handles a discarded encoder system and contracts the relative entropy to a product of marginals. Together these steps bound a correlated code by its one-mode coherent informations. [Block converse](../science/model.md#why-one-use-controls-arbitrary-codes)

### M07 — Does the coding theorem apply to an oscillator?

With M05–M06, compare a finite photon ceiling with a finite mean. Bound the entropies of both flagged outputs by geometric entropies and check the partition function. These checks justify the energy-constrained theorem used in the [coding argument](../science/model.md#why-one-use-controls-arbitrary-codes).

### M08 — Why is a diagonal average input enough?

Use M04 and M07 with Theorem 13.5.2. Connect concavity to the freedom to average over phase rotations. Explain how the resulting photon distribution can describe coherent quantum coding. [Phase averaging](../science/model.md#reduction-to-a-photon-law)

### M09 — Which two counts retain the needed information?

Combine M01, M03 and M08. Given the input number, either output pair determines all three counts. Given a pair's sum, its split carries no further information about the input. Use these two facts to reduce the entropy difference to two mutual informations. [Count totals](../science/model.md#reduction-to-a-photon-law)

### M10 — Why may we change the joint count law?

From M09, thin with retention $`r=1-b`$, then with $`q=(1-a)/r`$. Check that both required marginal laws survive this change even though the physical totals share a detector count. The new Markov chain enables §10.6. [Recoupling](../science/model.md#mixing-and-strict-concavity)

### M11 — What is the gain from mixing?

Use M10 and §10.6 to express the gain as information about a label given the weaker count. Explain why observing zero there connects every possible stronger count, and how injectivity of thinning yields strict concavity. [Mixing identity](../science/model.md#mixing-and-strict-concavity)

### M12 — Why does a fixed budget admit an optimizer?

Combine M05 and M09. Bound the tail probability by the mean and then its entropy by a conditional geometric entropy. Explain why cutting off a finite-mean law approximates its rate, even though the maximizing laws can change with the cutoff. [Compactness](../science/model.md#fixed-budget-compactness)

### M13 — What exactly remains to optimize?

Synthesize M06–M12. Trace a code to the same objective $`F(P)`$ under a mean budget or a support restriction. Distinguish the existence of each constrained maximum from attainment of the supremum over all budgets. [Capacity formulas](../science/model.md#reduction-to-a-photon-law) · §13.5

## Narrative and innovation

### M14 — How much entropy can thinning remove?

Use M10 and §10.5. Normalize a row of the thinning kernel as a distribution on the possible initial counts, then compare it with the posterior. This produces an entropy bound independent of the input law. [Thinning bound](../science/escape.md#a-bound-uniform-over-input-laws)

### M15 — What does it mean for an input to escape?

Combine M13–M14 with the limiting binomial entropy difference. Explain why the rate is bounded above asymptotically by $`L`$ when every finite window loses mass. Contrast this with a law that keeps half its mass at vacuum while its mean diverges. [Escape criterion](../science/escape.md#a-bound-uniform-over-input-laws)

### M16 — Which correction changes the answer?

From M15, keep the inverse-photon-number term in both binomial entropies. Relate the sign of their difference to $`(a-b)c`$ and explain why this mechanism disappears when nothing is counted. [Entropy expansion](../science/escape.md#the-correction-that-decides-the-sign)

### M17 — How can thermal light beat its own bright limit?

Use M16. Average the positive correction under a geometric law and compare its logarithmically enhanced size with the other errors. Explain why a finite mean suffices to beat $`L`$, and what the [certified example](../verification/README.md) at cutoff 400 establishes. [Thermal witness](../science/escape.md#a-law-above-the-bound-for-escaping-inputs)

### M18 — Is the witness optimal?

Apply M09 and M17 to a transfer of probability among levels zero, one and two. Check mass and mean conservation, and explain why the output entropies are stationary while the remaining term increases. [Thermal variation](../science/escape.md#thermal-inputs-can-always-be-improved)

### M19 — How can a rare bright component pay for itself?

Combine M11, M15 and M17. Split a cutoff optimizer above and below a threshold. The bright part has a uniform rate disadvantage, so its weight is limited by the uncertainty in the threshold flag after observing the weaker count. [Tail constraint](../science/plateau.md#a-constraint-at-every-brightness-threshold) · §10.6

### M20 — Why predict the square root of the count?

Using M19, compare $`\sqrt X`$ with $`\sqrt{V/s}`$, where $`s=1-a`$. Explain why the square root absorbs fluctuations and why a logistic prediction bounds conditional entropy by contributions localized near the threshold. [Prediction loss](../science/plateau.md#predicting-the-flag) · §10.5

### M21 — How does a local estimate control every cutoff?

From M20, integrate the threshold inequality against an increasing exponential. Identify the small parameter that lets the same moment on the right be absorbed on the left. Explain why the proof starts with finite optimizers. [Uniform moment](../science/plateau.md#a-uniform-moment-and-an-attained-maximum)

### M22 — Where does the plateau begin?

Combine M11–M13 and M21. Pass to a limit of cutoff optimizers, justify convergence of their means, and use uniqueness to identify the threshold $`E_*`$. Mixing with the optimum explains strict increase below it. [Finite attainment](../science/plateau.md)

### M23 — Why must the optimum use arbitrarily high levels?

With M09 and M22, add a tiny mass one level above the current support. Compare the entropy created in the two newly accessible outputs. Explain why this forces unbounded support while leaving possible gaps inside it. [New output levels](../science/plateau.md#strict-increase-and-unbounded-support)

### M24 — What rate does truncation guarantee?

Use M11 and M21–M23. Condition the optimal law on the permitted levels and price the discarded binary flag. This bounds the loss of one construction at mean at most $`E_*`$ and sets the target for a converse. [Truncation](../science/peak.md#what-truncation-achieves)

### M25 — How can a converse handle reoptimization?

From M23–M24, mix the best capped law with a small freely chosen component on a larger finite range. Explain why its optimizer reaches the enlarged top level, making both output laws positive for the derivative calculation. [Extended range](../science/peak.md#testing-a-small-extension-of-the-allowed-range)

### M26 — Why choose the mixing weight equal to the gap in nats?

Apply M25 and §§10.5, 11.8. Express a directional derivative through two relative entropies, then use contraction of relative entropy under thinning. Track how the choice of weight yields a bound independent of the unknown gap. [First variations](../science/peak.md#testing-a-small-extension-of-the-allowed-range)

### M27 — How can two changes in retention cancel?

With M15, M17 and M26, remove order $`\sqrt n`$ trials on average and compensate in the last thinning. Explain why this leaves the weaker distribution unchanged at bounded divergence cost and yields a square-root bound by induction. [Compensating thinnings](../science/peak.md#a-bound-that-grows-only-as-the-square-root) · §10.5

### M28 — Which observation proves the ceiling is costly?

Combine M24–M27. The stronger count can exceed the old ceiling only through the new component. Apply relative entropy to this binary event, then use the truncation bound in reverse to constrain the optimal tail. [Peak converse](../science/peak.md#an-event-excluded-by-the-cutoff) · §11.8

### M29 — Could Gaussian average inputs approach the plateau?

Use M06, M15, M22 and M28. Follow the finite-window mass bound through the Husimi density to a uniform exponential photon moment. Contrast it with the optimal tail and identify the precise marginal condition needed for a block. [Gaussian gap](../science/peak.md#a-uniform-gap-for-gaussian-average-inputs)

### M30 — What resources buy the last fraction of a qubit?

Synthesize M13, M17, M22 and M28–M29. Explain why a finite mean suffices while the required per-mode ceiling grows as $`\Theta(\ln^2(1/\varepsilon))`$ for a gap $`\varepsilon`$. State the splitter assumptions, the order of the coding and accuracy limits, and why neither a detector ceiling nor the numerical value of $`E_*`$ follows. [Plateau](../science/plateau.md) · [Peak cost](../science/peak.md)

[Home](../README.md) · [Wilde bridge](WILDE_BRIDGE.md)
