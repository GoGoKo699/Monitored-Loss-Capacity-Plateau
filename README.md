# Monitored loss capacity plateau

**How much light does it take to send quantum information at the best possible rate when a detector counts some of the lost photons?**

A finite **mean** photon budget suffices. Yet every finite **per-mode ceiling** reduces the rate, even if the sender redesigns the whole code to fit below it. To get within $`\varepsilon`$ qubits per mode of capacity, the smallest sufficient ceiling grows as $`\Theta(\ln^2(1/\varepsilon))`$.

A vacuum splitter sends a fraction $`a`$ of the signal to the receiver, loses $`b`$ irretrievably and sends the rest $`c`$ to a photon counter. The receiver gets the exact count for each use. We assume $`a>b>0`$, $`c>0`$ and fixed fractions summing to one. Every trial counts. Encoding and decoding may act across arbitrarily many modes.

## Mean and peak answer different questions

| Constraint on the signal | Consequence |
| --- | --- |
| Mean at most $`E`$ photons per mode | The rate rises strictly up to a finite threshold $`E_*`$ and stays exactly constant thereafter. |
| At most $`m`$ photons in every input mode | The gap to the plateau is $`\exp[-\Theta(\sqrt m)]`$. This order still holds with the mean limited to $`E_*`$. |
| Gaussian one-mode marginals of the average encoded input | A fixed positive gap to the plateau remains at every energy, even with correlations across uses. |

The unique optimal photon-number distribution at the plateau has unbounded support. Its probability above $`m`$ decays as $`\exp[-\Theta(\sqrt m)]`$. Rare high occupations matter even though their contribution to the average energy is small. The proof characterizes $`E_*`$ as a limit of means of finite optimizers. It gives no simple formula for the threshold or universal constants near the boundaries.

## A finite signal beats the bright thermal limit

Suppose 20% of the light reaches the receiver, 5% is lost unseen and 75% is counted. Thermal light of increasing brightness approaches **1.12396 qubits per mode**. This limit bounds every sequence in which the input photon number tends to infinity in probability.

A thermal photon law of mean 50, conditioned to lie between 0 and 400, has mean **49.85723** and supports **1.15408 qubits per mode**. This [certified example](verification/README.md) is a lower bound on the plateau. The proof explains why a finite signal beats the bright limit for *every* splitter in the stated range.

## Read the argument

1. [Channel and coding theorem](science/model.md) — account for both copies of the count record and reduce arbitrary block codes to a photon law.
2. [Escape bound](science/escape.md) — identify the correction that makes a finite input outperform inputs concentrated at high photon numbers.
3. [Finite attainment](science/plateau.md) — use the noisy count to bound how much probability an optimizer can place in the tail.
4. [Peak cost](science/peak.md) — bound the loss after full reoptimization, derive the optimal tail and rule out Gaussian marginals.
5. [Physical interpretation](science/interpretation.md) — distinguish a source limit from detector saturation and see why the end cases behave differently.

The [related work](references/RELATED_WORK.md) identifies the counting formula inherited from [Optical Detector Capacity](https://github.com/GoGoKo699/Optical-Detector-Capacity) and the additional steps needed to establish exact attainment.

## Study and reproduce

Start with [Wilde's entropy and channel framework](learning/WILDE_BRIDGE.md), then follow the [30 milestones](learning/MILESTONES.md). The [reading guide](llms.txt) maps specific questions to the proofs.

Run the following from the repository root with Python 3.10 or later. Only the standard library is needed.

```sh
python3 verification/run_all.py
```

The program bounds the example using integer arithmetic and compares the reduction with 30 direct path enumerations. The asymptotic results follow from the proofs.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
