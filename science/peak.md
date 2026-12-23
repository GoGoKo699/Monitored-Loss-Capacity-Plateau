# The cost of a per-mode photon ceiling

[Home](../README.md) · [Previous — finite mean](plateau.md) · [Model](model.md)

**Peak theorem.** For fixed $`a>b>0`$ and $`c>0`$, the capacity loss in nats and the optimal photon-number tail satisfy

```math
\begin{aligned}
C-C_m &=\exp[-\Theta(\sqrt m)],\\
\Pr_{P_*}(X>m)&=\exp[-\Theta(\sqrt m)].
\end{aligned}
```

Each quantity lies between $`e^{-A\sqrt m}`$ and $`e^{-B\sqrt m}`$ for all sufficiently large $`m`$, with positive constants depending on the splitter. The two bounds need not have the same exponent constant.

## What truncation achieves

Write $`u_m=\Pr_{P_*}(X>m)`$, and let $`P^-_m`$ be the law conditioned on $`X\le m`$ for sufficiently large $`m`$. The [plateau theorem](plateau.md) gives $`u_m=O(e^{-\lambda\sqrt m})`$. Split the optimal law at $`m`$. The upper part has value at most $`C`$, and the information from mixing is bounded by the binary entropy $`h(u_m)`$ in nats. Hence

```math
C-C_m\le C-F(P^-_m)\le\frac{h(u_m)}{1-u_m}.
```

This gives the desired upper bound on the gap, since $`h(u)=O(\sqrt u)`$ near zero. The truncated law still has mean at most $`E_*`$. The converse must also cover a sender who reoptimizes all the probabilities below the ceiling.

## Testing a small extension of the allowed range

Set $`d=C-C_m`$ in nats, with $`m`$ large enough that $`0\lt d\lt 1/2`$. Starting from a cutoff optimizer $`P_m`$, give the sender a fraction $`d`$ of probability to place anywhere through level $`M=\lceil 2m/r\rceil`$. Choose a law $`Z`$ on those levels maximizing $`F(P)`$ for

```math
P=(1-d)P_m+dZ.
```

A maximum exists on this finite simplex. It has $`Z(M)>0`$. Indeed, if the largest occupied level of $`P`$ were $`k-1\lt M`$, replace a fraction $`u`$ of $`Z`$ by a point mass at $`k`$. The [new output level](plateau.md) would gain $`d(r^k-s^k)u\ln(1/u)+O(u)`$ in $`F`$, contradicting maximality.

Write $`B_{n,t}=\mathrm{Bin}(n,t)`$ as a probability law. Both output laws are positive throughout $`0,\ldots,M`$. Define

```math
\begin{aligned}
D_t(n)&=D(B_{n,t}\Vert T_tP),\\
\ell_n&=D_r(n)-D_s(n).
\end{aligned}
```

Here $`D`$ denotes relative entropy. A variation of $`Z`$ toward a point mass at $`n`$ has directional derivative $`d(\ell_n-\mathbb E_Z\ell)`$ for $`F(P)`$, by differentiating the two output entropies and the linear term. Thus $`\ell_n\le\mathbb E_Z\ell`$. For any law $`R`$ on these levels, expanding the divergences gives

```math
\begin{aligned}
\mathbb E_R\ell &= F(R)+D(T_rR\Vert T_rP)\\
&\quad-D(T_sR\Vert T_sP)\ge F(R).
\end{aligned}
```

The inequality follows by applying the same thinning $`T_q`$, $`q=s/r`$, to both stronger output laws. Equality holds for $`R=P`$. Therefore

```math
\begin{aligned}
C &\ge F(P)\ge (1-d)C_m+d\mathbb E_Z\ell,\\
\ell_n &\le C_m+1\quad(0\le n\le M).
\end{aligned}
```

The choice of the fraction $`d`$ has made this bound independent of how small the gap is.

## A bound that grows only as the square root

We first bound $`D_r(0)=-\ln (T_rP)(0)`$ uniformly in $`m`$. Any sequence of laws with values tending to $`C`$ has a fixed positive mass in some fixed finite window $`0,\ldots,j_0`$ for all large indices. Indeed, the [thinning bound](escape.md) gives

```math
F(R)\le \mathbb E_R[\ln(r/s)+w(X)].
```

The expression in brackets is bounded and tends to $`L\lt C`$. Apply this observation to $`P_m`$. Its mass in the window is retained with weight $`1-d\ge 1/2`$ in $`P`$, and every level there produces zero output with probability at least $`(1-r)^{j_0}>0`$.

Now fix $`0\lt\eta\lt 1-q`$. For $`1\le n\le M`$, set $`p=1-\eta/\sqrt n`$ and generate three counts,

```math
\begin{aligned}
X'&\sim B_{n,p},\\
U'\mid X'&\sim B_{X',r},\\
V'\mid U'&\sim B_{U',q/p}.
\end{aligned}
```

The first thinning removes an average of $`\eta\sqrt n`$ photons. The last thinning compensates exactly, giving $`V'\sim B_{n,s}`$. Compare the pair $`(U',V')`$ to the reference pair obtained from $`T_rP`$ followed by ordinary thinning with retention $`q`$. Relative entropy decreases on dropping the first coordinate. Its chain rule and convexity in the first argument give

```math
\begin{aligned}
D_s(n)&\le \mathbb E D_r(X')\\
&\quad +\mathbb E[U']\,D(B_{1,q/p}\Vert B_{1,q}).
\end{aligned}
```

In detail, the marginal law of $`U'`$ mixes $`B_{X',r}`$, and for a fixed count $`j`$ the conditional binomial divergence is $`j`$ times the Bernoulli divergence. The latter is at most $`(q/p-q)^2/[q(1-q)]`$ by $`\ln x\le x-1`$. This costs $`O(1/n)`$ per trial, with $`U'\le n`$.

Combining with the bound on $`\ell_n`$ gives a constant $`\kappa`$ independent of $`m,n`$ such that

```math
D_r(n)\le \mathbb E D_r(X')+\kappa.
```

By concavity, $`\mathbb E\sqrt{X'}\le\sqrt{np}\le\sqrt n-\eta/2`$. Subtract $`(2\kappa/\eta)\sqrt n`$ from $`D_r(n)`$. The resulting quantity at $`n`$ is at most its average over $`X'\le n`$. Since $`\Pr(X'=n)\lt1`$, moving that atom to the left and inducting gives

```math
D_r(n)\le D_r(0)+(2\kappa/\eta)\sqrt n.
```

## An event excluded by the cutoff

For input $`M`$, the stronger output has mean at least $`2m`$ and variance $`O(m)`$, so it exceeds $`m`$ with probability at least one half for large $`m`$. Under $`T_rP`$ this event has probability at most $`d`$, since only the new fraction can produce it. Keeping just this event in the divergence yields

```math
\tfrac12\ln(1/d)-\ln 2\le D_r(M)=O(\sqrt m).
```

This proves the lower bound on the gap. The truncation inequality then gives the lower bound on $`u_m`$ as well, since $`d=O(\sqrt{u_m})`$.

Consequently the least input ceiling for a gap at most $`\varepsilon`$ is $`\Theta(\ln^2(1/\varepsilon))`$ as $`\varepsilon\downarrow0`$, also when the mean budget is fixed at $`E_*`$ or above. Changing from nats to qubits divides rates by $`\ln 2`$ and leaves this order unchanged.

## A uniform gap for Gaussian average inputs

A Gaussian state cannot reproduce the optimal tail. In fact, even allowing arbitrary finite energy, there is a constant $`\gamma>0`$ such that every one-mode Gaussian input has coherent information at most $`C-\gamma`$.

Suppose instead that a sequence approaches $`C`$. By [phase averaging](model.md), the photon laws $`R`$ also satisfy $`F(R)\to C`$. For the Husimi density $`Q(\alpha)=\langle\alpha|\rho|\alpha\rangle/\pi`$, angular integration of the coherent-state expansion gives, for real $`z\lt 1`$,

```math
\int e^{z|\alpha|^2}Q(\alpha)\,d^2\alpha
=\sum_{n\ge0}\frac{R(n)}{(1-z)^{n+1}}.
```

Indeed the angular average leaves the radial densities $`e^{-x}x^n/n!`$ for $`x=|\alpha|^2`$. At $`z=-1`$ the right side is bounded below by a positive constant by the fixed-window mass bound above.

For a Gaussian state the [Husimi density is Gaussian](https://arxiv.org/pdf/2107.09380#page=6). In each principal direction with mean $`\mu`$ and variance $`v`$, the contribution to the integral at $`z=-1`$ is

```math
(1+2v)^{-1/2}e^{-\mu^2/(1+2v)}.
```

The two directional factors are at most one, so the lower bound keeps all means and variances bounded. The integral is therefore uniformly bounded for some fixed $`z>0`$. The photon laws have a uniform exponential moment in $`X`$. The [compactness argument](plateau.md) gives a subsequence converging to the unique optimizer with this moment, contradicting its lower tail bound.

For a block, degradability bounds coherent information by the sum of the one-mode values, since the degrading map contracts total correlation. The same gap per mode therefore holds if **each marginal of the average encoded input** is Gaussian, including correlated Gaussian blocks. The [coding converse](model.md) carries this bound to reliable rates under that constraint. Mixtures of Gaussian states need not satisfy this marginal condition.

[Home](../README.md) · [Previous — finite mean](plateau.md)
