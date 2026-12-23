# Why a finite mean suffices

[Home](../README.md) · [Previous — the escape bound](escape.md) · [Next — the peak cost](peak.md)

Fix the [channel and notation](model.md) with $`a>b>0`$ and $`c>0`$. Rates here are in nats per mode.

**Plateau theorem.** A unique photon-number law $`P_*`$ maximizes $`F`$ over finite-mean laws. Its mean $`E_*`$ is positive and finite. The capacity $`C(E)`$ increases strictly up to $`E_*`$ and equals $`C`$ thereafter. The law has unbounded support, yet for some $`\lambda>0`$,

```math
\mathbb E_{P_*} e^{\lambda\sqrt X} \lt \infty.
```

The [strict inequality](escape.md) $`C>L`$ rules out putting all the mass at very high photon numbers. A small amount of mass at enormous photon numbers could still make the mean diverge. We control that possibility by asking how well the weaker count $`V`$ can identify a bright input.

## A constraint at every brightness threshold

Let $`P_m`$ maximize $`F`$ on levels $`0,\ldots,m`$. Under this law, put $`R=\sqrt X`$ and let $`Z_t`$ indicate $`R>t`$. The [mixing formula](model.md) bounds the information gained by combining the two conditional laws by $`H(Z_t\mid V)`$.

Set $`\Delta=(C-L)/3`$. For all sufficiently large $`m`$, we have $`C_m\ge C-\Delta`$. For all $`t\ge t_0`$ with $`t_0`$ large enough, the conditional law above the threshold has value at most $`L+\Delta\le C_m-\Delta`$. The lower part has value at most $`C_m`$ since it obeys the same cutoff. Dropping any zero-weight part, we obtain

```math
\Delta\,\Pr(R>t)\le H(Z_t\mid V).
```

Thus a bright tail must earn back its loss through uncertainty about the threshold flag.

## Predicting the flag

Given $`V`$, predict the event $`Z_t=1`$ with probability $`1/(1+e^{t-Y})`$, where $`Y=\sqrt{V/s}`$. Conditional entropy is bounded by the expected logarithmic loss of this predictor. On either side of the threshold the loss is at most

```math
\exp\big(-|R-t|+|Y-R|\big),
```

by $`\ln(1+u)\le u`$ and the triangle inequality. Given $`X=n>0`$, we have $`V\sim\mathrm{Bin}(n,s)`$ and

```math
|Y-\sqrt n|\le \frac{|V-sn|}{s\sqrt n}.
```

Hoeffding's lemma for the independent Bernoulli trials gives $`\mathbb E[e^{z(V-sn)}\mid X=n]\le e^{nz^2/8}`$. One direct proof bounds the second derivative of the log moment generating function by $`n/4`$ since it is a binomial variance under exponential tilting. The value and first derivative vanish at zero. Sum the estimates for $`z=\pm 1/(s\sqrt n)`$. Since $`Y=R=0`$ when $`n=0`$, we obtain a bound independent of $`n`$ and $`m`$,

```math
\begin{aligned}
B_s &=2 e^{1/(8s^2)},\\
\Delta\,\Pr(R>t)&\le B_s\,\mathbb E e^{-|R-t|}.
\end{aligned}
```

The square root in the threshold absorbs the growth of the count fluctuations. Inputs far from the threshold contribute exponentially little to the prediction loss.

## A uniform moment and an attained maximum

Multiply the last inequality by $`e^{\lambda t}`$ for $`0\lt\lambda\lt 1`$ and integrate from $`t_0`$ to infinity. For fixed $`R`$, the left integral contributes $`\Delta(e^{\lambda R}-e^{\lambda t_0})_+/\lambda`$. On the right, extending the integral to the real line yields $`2 B_s e^{\lambda R}/(1-\lambda^2)`$. Writing $`M_m=\mathbb E_{P_m}e^{\lambda R}`$, we get

```math
M_m-e^{\lambda t_0}
\le \frac{2 B_s\lambda}{\Delta(1-\lambda^2)} M_m.
```

Choose $`\lambda`$ small enough that the coefficient is at most one half. Each $`M_m`$ is finite by the cutoff, so $`M_m\le 2e^{\lambda t_0}`$ for all large $`m`$.

This estimate gives tightness. Along a subsequence the laws converge in total variation to a probability law $`P_*`$ with the same moment bound by Fatou's lemma. To see continuity of $`F`$ here, both thinned outputs are bounded by $`X`$ in the thinning construction. Their masses at level $`j`$ are at most $`2e^{\lambda t_0-\lambda\sqrt j}`$. The bound $`-p\ln p\le 2\sqrt p`$ supplies a summable majorant for the entropy series. The remaining term $`\mathbb E w(X)`$ converges because $`w`$ is bounded. Hence

```math
F(P_*)=\lim_{m\to\infty} C_m=C.
```

Strict concavity gives uniqueness among photon-number laws, so the whole sequence converges. Uniform integrability also gives $`E_*=\lim_m\mathbb E_{P_m}X`$. This characterizes the threshold through finite optimizations.

## Strict increase and unbounded support

Since $`C>L>0`$ and vacuum gives zero, $`E_*>0`$. Any budget below $`E_*`$ has an optimizer by [fixed-budget compactness](model.md). Its value is strictly below $`C`$ by uniqueness. Mixing it with $`P_*`$ in a sufficiently small positive proportion gives a strictly better feasible value at any larger budget. From $`E_*`$ onward, $`P_*`$ itself is feasible.

Suppose a law has largest occupied level $`k-1`$. Move a fraction $`u`$ of that law to level $`k`$. At retention $`t\in\{r,s\}`$, all output levels through $`k-1`$ already had positive mass. Their total entropy change is $`O(u)`$, while the new level has probability $`ut^k`$. The term involving $`w`$ is linear. Thus the gain in $`F`$ is

```math
(r^k-s^k)u\ln(1/u)+O(u),
```

positive for sufficiently small $`u`$ at fixed $`k`$. This proves $`C_{m+1}>C_m`$ for every $`m`$ and rules out finite support for $`P_*`$. It leaves open which individual levels carry mass.

[Home](../README.md) · [Next — the peak cost](peak.md)
