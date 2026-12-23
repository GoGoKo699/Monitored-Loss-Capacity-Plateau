# Why very bright inputs miss the optimum

[Home](../README.md) · [Previous — channel](model.md) · [Next — finite attainment](plateau.md)

For fixed $`a>b>0`$ and $`c=1-a-b>0`$, define the **escape bound** in nats by

```math
L=\frac12\ln\frac{a(1-b)}{b(1-a)}.
```

If the input photon number goes to infinity in probability, the limiting upper rate is at most $`L`$. A thermal input approaches $`L`$ as its brightness increases. But some finite thermal inputs already exceed it. The sign of a small entropy correction will make the inequality strict for every interior splitter.

## A bound uniform over input laws

Use the [recoupled counts](model.md) $`X\to U\to V`$ and the thinning kernel $`K_q(v|u)`$ from $`U`$ to $`V`$. At fixed $`v`$ the row sum over $`u\ge v`$ is $`1/q`$, by the negative binomial series. Compare the posterior law of $`U`$ given $`V=v`$ to the probability law $`qK_q(v|u)`$ on $`u`$. Nonnegative relative entropy, averaged over $`v`$, yields

```math
0\le H(V)-H(U)-\ln q.
```

Consequently $`F(P)\le\mathbb E[\ln(r/s)+w(X)]`$. The term inside the expectation tends to $`L`$ since

```math
w_\infty=\lim_{n\to\infty} w(n)
=\frac12\ln\frac{a(1-a)}{b(1-b)}.
```

It is bounded, so $`C`$ is finite. Every law supported strictly above $`m`$ has $`F(P)\le L+o(1)`$ uniformly as $`m\to\infty`$. The same upper limit holds along any sequence placing vanishing mass in every fixed finite window. Divergence of the mean alone would be insufficient for that conclusion.

## The correction that decides the sign

For $`0\lt t\lt1`$ fixed, put $`v=t(1-t)`$. The [binomial entropy expansion](../references/RELATED_WORK.md) in nats is

```math
h_n(t)=\frac12\ln(2\pi e n v)
+\frac{4-1/v}{12n}+O_t(n^{-2}).
```

For completeness, let $`B`$ be binomial with parameters $`n,t`$, $`\mu=nt`$ and $`u=1-t`$. In Stirling's formula for $`\ln B!`$, expand about $`\mu`$ on $`|B-\mu|\le\mu/2`$. The discarded event has exponentially small probability by the binomial tail bound. The centered second, third and fourth moments are $`\mu u`$, $`\mu u(1-2t)`$ and $`3\mu^2u^2+O_t(n)`$. This gives

```math
\begin{aligned}
\mathbb E\ln B!
&=(\mu+\tfrac12)\ln\mu-\mu
   +\tfrac12\ln(2\pi)+\tfrac u2\\
&\quad+\frac{1-u-u^2}{12\mu}
   +O_t(n^{-2}).
\end{aligned}
```

The four contributions to the coefficient of $`1/\mu`$ are $`1/12`$ from Stirling, $`-u/4`$ from the variance term, $`-u(1-2t)/6`$ from skewness and $`u^2/4`$ from the fourth moment. To control the error, expand the smooth Stirling terms through order five. The signed fifth moment is $`O_t(n^2)`$ and the sixth moment is $`O_t(n^3)`$, since singleton indices drop out of products of independent centered trials. The fifth and sixth derivatives are respectively $`O_t(n^{-4})`$ and $`O_t(n^{-5})`$ on the indicated window. The excluded tails contribute exponentially little even after polynomial factors. Adding the expansion for $`n-B`$ and subtracting $`\ln n!+n[t\ln t+u\ln u]`$ proves the formula.

Subtract the two binomial entropies to obtain, for $`n\ge1`$,

```math
\begin{aligned}
w(n)&=w_\infty+\frac{A}{n}+O_{a,b}(n^{-2}),\\
A&=\frac1{12}\left(\frac1{b(1-b)}-\frac1{a(1-a)}\right)>0.
\end{aligned}
```

The sign follows from $`a(1-a)-b(1-b)=(a-b)c`$. It disappears if the counter collects nothing.

## A law above the bound for escaping inputs

For a thermal average state with mean $`N`$, the photon law is geometric, $`P_N(n)=N^n/(1+N)^{n+1}`$. Thinning preserves the geometric family, so

```math
H(U)-H(V)=g(rN)-g(sN)=\ln(r/s)+O(1/N).
```

The term at zero costs only $`O(1/N)`$. On positive integers, summing the geometric series after integration gives

```math
\sum_{n\ge1}\frac{P_N(n)}{n}=\frac{\ln(1+N)}{1+N}.
```

The sum with $`1/n^2`$ is $`O(1/N)`$ by comparison with the convergent reciprocal-square series. Thus

```math
F(P_N)=L+A\frac{\ln N}{N}+O(1/N).
```

For sufficiently large finite $`N`$, the positive term dominates. In particular **$`C>L`$**. This proves a strict gain without assuming any particular law is optimal.

For a concrete example take $`(a,b,c)=(1/5,1/20,3/4)`$. Condition the geometric law of mean 50 on $`X\le400`$. Its mean is below 49.858 photons and its rate exceeds 1.1540 qubits per use, while $`L/\ln 2`$ is below 1.1240. The [integer certificate](../verification/README.md) encloses all three numbers. It does not identify the saturation energy.

## Thermal inputs can always be improved

At every $`N>0`$ change the probabilities on levels zero, one and two by $`\delta(-1,2,-1)`$ for small positive $`\delta`$. This preserves total mass and mean. Both thinned geometric entropies have zero first derivative because their log probabilities are affine in the output count. Only three coordinates change in each law. The derivative of the remaining term is

```math
2w(1)-w(2)=2(a-b)c\ln 2>0,
```

using $`h_2(t)=2h_1(t)-2t(1-t)\ln2`$. Thus no positive-mean thermal law is optimal, even under its own mean constraint.

[Next — how the weaker count controls rare bright signals](plateau.md)
