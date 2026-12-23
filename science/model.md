# From a lossy optical mode to two counts

[Home](../README.md) · [Next — the escape bound](escape.md)

What changes if we count part of the light leaking out of a communication line? The receiver gains a record. The same record also tells the environment something about the signal. Accounting for both copies leads to an optimization over the input photon number.

## The channel and its costs

In each use one bosonic input mode meets vacuum auxiliary modes in a passive splitter. The creation operator of the signal transforms as

```math
A^\dagger\mapsto
\sqrt a\,B^\dagger+\sqrt b\,W^\dagger+\sqrt c\,D^\dagger.
```

The fractions sum to one. The receiver gets $`B`$, port $`W`$ is inaccessible and an ideal detector measures the occupation $`K`$ of $`D`$. It sends the exact integer to the receiver, for free. The splitter is known and memoryless. We take $`a>b>0`$ and $`c>0`$ throughout the main proofs.

The sender encodes half of a maximally entangled state of dimension $`d_l`$ into $`l`$ modes. The receiver decodes jointly from all transmitted modes and records. The entanglement fidelity, averaged over **all** outcomes, must tend to one. There is no feedback, initial shared entanglement, other classical link or further access to the environment. Encoding and decoding may use arbitrary quantum operations. We count input photons, with no constraint on local processing.

Rates in the proofs use natural logarithms. Divide $`\liminf_l(\ln d_l)/l`$ by $`\ln 2`$ for qubits per use. We consider three suprema.

- $`C(E)`$ imposes mean photon number at most $`E`$, averaged over the encoded maximally mixed logical input and the $`l`$ modes.
- $`C=\sup_{E\lt\infty} C(E)`$ is the best rate over finite mean budgets.
- $`C_m`$ restricts **each input mode** to the span of number states from zero through $`m`$, with no further mean constraint. Support of the average input in this tensor product implies the same for every code input by positivity.

A cap on the **detector readout** would define a different channel.

## Why one use controls arbitrary codes

An isometry replaces $`|k\rangle_D`$ by $`|k\rangle_K|k\rangle_{K'}`$. Write $`Y=BK`$ for the output and $`Z=WK'`$ for its complement. Tracing either copy of the record gives the required classical flag on the other side.

The channel is degradable. Split off the fraction $`c`$ first. Conditional on any count, the residual mode goes through a vacuum splitter with fractions $`a/(a+b)`$ and $`b/(a+b)`$. Attenuating the first output with retention $`b/a`$ reproduces the second, since pure-loss retentions multiply. Copy the classical value unchanged. This simulates the complementary channel on arbitrary inputs, including their correlations with any reference. At $`a\le b`$ the simulation reverses and quantum capacity vanishes by antidegradability.

Write $`g(x)=(x+1)\ln(x+1)-x\ln x`$, with the continuous value at zero. A single mode or integer count of mean at most $`x`$ has entropy at most $`g(x)`$, by comparison to the thermal or geometric law. Thus

```math
\begin{aligned}
S(Y)&\le g(aE)+g(cE),\\
S(Z)&\le g(bE)+g(cE).
\end{aligned}
```

The number observable has finite partition function at every positive inverse temperature. These bounds verify the Gibbs and finite-output-entropy hypotheses of [Wilde and Qi, Theorem 3](https://arxiv.org/pdf/1609.01997#page=16). Their coding theorem gives the maximum single-use coherent information $`I_c=S(Y)-S(Z)`$ under the mean constraint, with attainability in the sense of rates below capacity. Restriction to the finite input space through $`m`$ preserves degradation and gives the same formula for $`C_m`$.

Here is the converse detail used later for a restriction on Gaussian marginals. Purify an arbitrary encoder with a discarded system $`F_0`$ and call the logical reference $`R`$. Before decoding,

```math
I_c(\rho_l)-I(R\rangle Y^l)
=S(F_0\mid Z^l)\ge0,
```

where $`\rho_l`$ is the average encoded input, $`I_c(\rho_l)=S(Y^l)-S(Z^l)`$ and $`I(R\rangle Y^l)=-S(R\mid Y^l)`$. Purity gives the identity. Apply the degrading channel to $`Y^l`$ to make a second system with the same marginal with $`F_0`$ as $`Z^l`$. Weak monotonicity of conditional entropy makes the sum of the two equal conditional entropies nonnegative. All needed entropies are finite at finite block energy since $`R`$ is finite and the input entropy is bounded.

Decoding cannot increase the reference coherent information. Fidelity tending to one makes its decoded value at least $`(1-o(1))\ln d_l-o(1)`$ by [conditional entropy continuity](https://arxiv.org/abs/1507.07775), with dimension dependence only on $`R`$. Finally,

```math
I_c(\rho_l)\le\sum_{i=1}^l I_c(\rho_i).
```

The difference between the right and left sides is the decrease of total correlation under local degradation. Total correlation is relative entropy to the product of the marginals. This argument allows correlations and arbitrary energy allocation.

## Reduction to a photon law

Coherent information is concave for a degradable channel. The mixing gain is the difference of the two outputs' mutual informations with the mixture label, nonnegative by data processing. Phase rotation of the input only rotates the optical outputs and preserves the flags. Averaging rotations therefore permits a diagonal input. One may first average over finitely many roots of unity and pass to complete dephasing by trace-norm convergence and energy-bounded entropy continuity. The two output registers on either side have bounded total occupation, so the oscillator continuity bound applies to each pair.

Let $`X`$ have the resulting law $`P`$. Given $`X=n`$, the receiver, unseen and measured occupations $`(J,W,K)`$ have multinomial probabilities with parameters $`(n;a,b,c)`$. The output and complementary states are diagonal. Their entropy difference is

```math
F(P)=H(J,K)-H(W,K).
```

Each pair determines the whole triple given $`X`$, so their conditional entropies given $`X`$ cancel. For inference about $`X`$ each pair can be replaced by its sum. For instance, given $`J+K=u`$, the conditional law of $`J`$ is binomial with parameters $`u,a/(a+c)`$ independently of $`X`$.

Define $`T_tP`$ as the law of a binomial count with random trial number $`X`$ and retention $`t`$. Write $`r=1-b`$, $`s=1-a`$, $`q=s/r`$. The totals $`U=J+K`$ and $`V=W+K`$ have laws $`T_rP`$ and $`T_sP`$. With $`h_n(t)=H(\mathrm{Bin}(n,t))`$,

```math
\begin{aligned}
F(P)&=I(X;U)-I(X;V)\\
&=H(U)-H(V)+\mathbb E w(X),\\
w(n)&=h_n(a)-h_n(b).
\end{aligned}
```

The last line uses the symmetry of binomial entropy. This [established counting reduction](../references/RELATED_WORK.md) gives

```math
\begin{aligned}
C(E)&=\max_{\mathbb E X\le E} F(P),\\
C_m&=\max_{P(X\le m)=1} F(P).
\end{aligned}
```

The law specifies the average state for quantum coding. Measuring the input photon number before transmission would destroy quantum coherence.

## Mixing and strict concavity

Only the two marginal channels from $`X`$ enter $`F`$. For the rest of the proof **recouple** them by first drawing $`U`$ and then $`V\mid U\sim\mathrm{Bin}(U,q)`$. This gives the same individual laws given $`X`$ even though the physical counts share $`K`$. For a finite mixture with label $`A_0`$, weights $`p_i`$ and laws $`P_i`$, the chain rule gives

```math
\begin{aligned}
F(P)-\sum_i p_i F(P_i)
&=I(A_0;U\mid V)\\
&\le H(A_0\mid V).
\end{aligned}
```

Equality to zero in the first line forces the posterior of the label given any possible $`U=u`$ to be the same as given $`V=0`$. Indeed every $`u`$ can yield zero, and the chain is Markov. Thus $`U`$ is independent of the label. Thinning is injective on probability laws since it evaluates their generating functions at $`1-r+rz`$ for $`0\lt z\lt1`$, which determines each analytic function on the open unit disk. All positive-weight input laws then coincide. This proves strict concavity for number laws.

## Fixed-budget compactness

At fixed mean bound the laws are tight by Markov's inequality and limits retain the bound by Fatou's lemma. Entropy is continuous here. For an integer variable of mean at most $`E`$, the tail beyond $`k`$ has mass $`u\le E/(k+1)`$ and contributes at most $`-u\ln u+u g(E/u)`$ to entropy, uniformly vanishing with $`u`$. This applies to both thinnings. The remaining term is continuous because $`|w(n)|\le\ln(n+1)`$ grows sublinearly. This proves existence at fixed budget. Conditioning any finite-mean law on $`X\le m`$ lowers its mean and approaches its value. Consequently $`C_m\uparrow C`$.

[Next — why a very bright input can lose rate](escape.md)
