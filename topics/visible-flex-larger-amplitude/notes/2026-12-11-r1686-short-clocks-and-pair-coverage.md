# Short clocks on the asymmetric aperture

**Sampled test** of [R1686](../results/R1686-shorter-phase-intervals-and-two-label-support.md). We keep exactly the asymmetric aperture and terminal circle of the [contact measurements](2026-12-10-r1685-contact-intervals.md), including length unit $.2505$. The new question is how short an angular sweep would disable the two-label test, compared with how short a sweep still supports the four-mark witness.

Generate the program from [the short-clock driver](../scripts/r1686-short-clocks.py) in the topic directory. The generator uses the same earlier input selectors and runs no optimization over apertures.

```bash
python3 scripts/r1686-short-clocks.py > four.cpp
g++ -std=c++17 -O3 -o four four.cpp
./four | tee four.txt
sha256sum four.txt
```

Run 48682660575 gave standard output SHA-256 `1670a64203e43e7647090ea8a42ad48ea5206f40edeea0015dffe478cce2d907`.

## Measurements

For each mesh use $k=N/2$ steps between the two successive mirrors at $-\pi/4,\pi/4$. Reflect to the full circle. The sign reversal on the reflected transverse tangent is immaterial since it only enters squared. The first two columns after $N$ give the shortest sampled sweep for which $W$ reaches the indicated value. Each remaining pair is the tested half-width $\chi$ and the largest gap $g$ between good middle phases, in radians.

| $N$ | $W\ge2$ | $W\ge2.01$ | $\chi$, $L=2.56$ | $g$, $L=2.56$ | $\chi$, $L=2.60$ | $g$, $L=2.60$ |
|---|---|---|---|---|---|---|
|1152|.89994|.90539|.42269|.72813|.41451|.76086|
|2304|.89994|.90539|.42269|.72404|.41587|.75813|
|4608|.89857|.90539|.42337|.72200|.41656|.75609|

The half-widths round down and gaps round up. The worst separation was at $\delta=0$ in all six cases. At $\tau=\pi/4$ the finest $W$ was only $1.83796$ rounded. At $\tau=\pi/3$ it was $2.17202$. These values alone do not certify a displacement, since the moment and fixed-chord conditions must also hold.

## What was tested

The signed-arc cutoff is a strict margin $.04$ instead of $.013$ in R1686 (3). In the phase test, consider **every** grid separation from $\delta=0$ through $\pi/4$ in steps $h=\pi/(2k)$. This covers at least the full range actually needed at $\tau=.74$, $\chi=.42$. For each separation try every midpoint phase modulo $\pi$ with the same step. The half turn preserves both tests. The resulting gaps include the wrap across the end of the phase grid.

Require $|U|\ge1.06$. Try $\lambda=.2,.25,\dots,3$ with $y$ parallel to $U+\lambda A$, a positive projection over $.08$, and margin $.016+(3.32+3.55\lambda)h/2$. Failing this, test the transverse bound in (4) at a few directions, accepting only projections at least $.04$ and margin $.021+17.3h/2$. Integrate the cosine exactly on each linear piece up to floating point error. The search over directions need not be optimal, since it suffices to find one passing direction.

For the finest grid $h<.000682$. With the angular derivative bounds of R1686 the extra $h/2$ terms cover a separation halfway between samples, the thresholds on $|U|, U\cdot y$ have sufficient slack, and the signed-arc error for angular distance $h$ is at most $(3.32+2.6\cdot3.55)h<.009$. The direction in a passing test stays fixed when paying those bounds.

For $L=2.56$ the measured gaps are below $.74$ and the measured signed widths exceed $.42$. These parameters give $.74+2(.42)>\pi/2$. Thus the two-label obstruction would apply already at a clock of $.74$, well before the sampled four-mark threshold. This comparison is conditional on the actual entrance bounds. It does not pay the numerical error in the reconstruction, does not validate the limiting surface, and gives no upper bound on the true displacement for a shorter clock.
