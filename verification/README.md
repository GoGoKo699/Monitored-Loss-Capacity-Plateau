# A finite input above the escape bound

Run the check from the repository root with Python 3.10 or later. It uses only
the standard library and reads the [expected intervals](expected/results.json).

```sh
python3 verification/run_all.py
```

The receiver, unobserved port and counter take fractions 1/5, 1/20 and 3/4.
Restrict the input photon number to 0 through 400 and give level `n` weight
`50^n × 51^(400−n)`. This is a geometric law of mean 50 conditioned on the
cutoff. Its actual mean is slightly lower.

| Quantity | Strict lower bound | Strict upper bound |
|---|---:|---:|
| Mean input photons | 49.857232258227 | 49.857232258228 |
| Achievable qubits per mode | 1.154088189444 | 1.154088189445 |
| Escape bound in bits | 1.123963756721 | 1.123963756722 |
| Excess in bits | 0.030124432722 | 0.030124432723 |

This input alone beats the [escape bound](../science/escape.md) by over
0.03 bits. The example gives a lower bound on capacity. It leaves the
saturation energy and optimizing distribution undetermined.

## How the bounds are certified

[The program](run_all.py) uses the [thinning identity](../science/model.md).
For each retention `t/d`, here 19/20
and 16/20, it counts binomial outcomes by multiplying the current row by
the polynomial `(d−t) + t z`. Write `B(n,k)` for the coefficient of
`z^k` after `n` factors.

For input weights `w(n)` and cutoff `m`, the joint integer mass is
`M(n,k) = w(n) d^(m−n) B(n,k)`. Its output sum is `U(k)` and its grand
total is `Z`. Inside the logarithm for mutual information, the ratio is
`B(n,k) Z / [d^n U(k)]`. The two retentions have the same input law and
the same `d`, so the terms involving only `Z` and `d^n` cancel.
The program divides the difference of the two mass-weighted log sums by
`Z`. It also evaluates the escape bound as half the natural log of 19/4.
Both results are converted to bits at the end.

All masses and interval endpoints use integers or rational numbers. The
logarithms have the following explicit error budget.

1. Set the integer scale to `S = 10^30`. For an integer `x`, split off
   the largest power of two `p ≤ x`. Evaluate `ln(x/p)` by summing
   `2 y^j / j` over odd powers from 1 through 63, where
   `y = (x−p)/(x+p) ≤ 1/3`. Use the same series at 1/3 to obtain `ln 2`.
2. Each scaled power is rounded down, then advanced by multiplying by
   the exact `y²` and rounding down again. Its error is below
   `1 + 1/9 + … = 9/8` scaled units. Each term loses less than four
   units, including the final division. The omitted tail is at most
   `2 S (1/3)^65 / (1−1/9) < 1` scaled unit. Each series therefore
   misses by less than 129 units.
3. Every log argument has at most 5,000 bits, checked at runtime.
   Reconstructing its log costs less than `5000 × 129 / S` in absolute
   error. The factorial expansion of `ln B(n,k)` uses at most `3n`
   such terms with multiplicity. Each retention also uses one log of an
   output mass. Averaging preserves the bound, so the two retentions
   together cost less than `2 × 1201 × 5000 × 129 / S < 10^−20` nats.
4. The program widens each result by that last tolerance and divides
   using the bounds on `ln 2`. It checks that both endpoints lie
   strictly between the reported decimals.

## Independent small cases

For 30 combinations of input law and splitter, the program enumerates
every photon destination and forms the two physical count pairs directly.
Their entropy difference agrees with the thinning calculation within
`10^−12` bits in floating point. The tests include fixed photon numbers,
equal received and unseen fractions, no counter, and no unseen loss.

For an equal vacuum and one-photon mixture with fractions 1/2, 1/4, 1/4,
a click fixes both residual counts to zero. With probability 7/8 there is
no click. The conditional receiver and unseen photon probabilities are
then 2/7 and 1/7. This gives a separate one-photon check using binary
entropies. These tests check the finite formulas. The unrestricted
plateau and the asymptotic cutoff cost require the analytical proofs.

[Return to the main result](../README.md)
