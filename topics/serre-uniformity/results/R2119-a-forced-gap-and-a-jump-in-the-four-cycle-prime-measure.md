# A forced gap and a jump in the four-cycle prime measure at the quadratic transition

Use $H=10+VT$, $P$, $M=\mathbf Q(\sqrt{-3})$ and the actual fields as in [the forced Eisenstein sign theorem](R2119-the-eisenstein-sign-is-forced-with-polynomial-separation-from-every-other-sign.md). Throughout $J$ is a noncube. Consider a sequence with $P\to\infty$ and $H=P^{2+o(1)}$. Put $R=6VTP$ and let $a(n)$ be the coefficients of the positive series $1\oplus\rho$ of [the octahedral theorem](R2119-an-octahedral-positive-series-charges-all-actual-quotients-at-once-for-every-noncube.md) with Euler factors over $R$ removed. Let $\mathcal R$ be its residue at one **after** deletion.

For each sign of $M$ consider the locally finite measures on $[0,\infty)$
$$
 \mu_{\pm,H}=\frac1{\mathcal R\log H}
    \sum_{\chi_M(n)=\pm1}\frac{a(n)}n\,\delta_{\log_H n},\qquad
 \omega_{\pm,H}=\sum_{\chi_M(q)=\pm1}
                \frac{a(q)\log_H q}{q}\,\delta_{\log_H q},
$$
where $q$ runs over rational primes. Here $a(q)$ on the negative side is two on undeleted four-cycles and zero otherwise. In particular we distinguish positive prime measure from the measure of general integers.

**Theorem (proved).** Pass to any simultaneous vague subsequential limits $\mu_\pm,\omega_\pm$ and let $\tau=\lim\log_H(T^2)$ on the subsequence. Such limits exist after extraction. There is an absolute $e>0$ with $e<\tau<1-2e$. The following hold.

* On $(1,\infty)$ we have $\mu_+=\mu_-=dt/2$. On $(1-e,1)$ we have $\mu_-=0$. Moreover $\omega_-$ vanishes on $(0,1-\tau)$ and $(1-e,1)$.
* There is a mass $m=\mu_+(\{0\})\ge1/2$ and $\mu_-(\{0\})=0$.
* The measure $\omega_-$ has density $h_-$ with
$$
                 0\le h_-\le1,\qquad
                 \operatorname*{ess\,lim}_{t\downarrow1} h_-(t)
                                 =\frac1{2m}.                       \tag{1}
$$
Thus four-cycle primes would have to contribute a positive density immediately to the right of the transition even though they have zero limiting measure immediately to its left.

## 1. Removing all negative integers before the threshold in the limit

Use the positive and twisted series and local boundedness estimates of [the bounded-rank continuity theorem](R2119-continuity-at-the-joint-octahedral-transition-for-bounded-sign-rank.md), prior to the short-prime minorant there. They give $\mathcal R\gg (\log H)^{-C}$, local boundedness for $\mu_++\mu_-$ before passing to limits, and the stated densities above one. These inputs use just the conductor and residue bounds of the genuine octahedral series, without any assumption of large Eisenstein or Gaussian product. Here $M$ occurs in the sign compositum by the forced sign theorem. The number of fields is bounded by [the bounded-rank theorem at transition](R2119-bounded-sign-rank-and-a-common-frobenius-pattern-at-transition.md). The measures $\omega_{\pm,H}$ have limits after extraction by the prime number theorem. They have no atom at zero and are dominated in the limit by $2dt$ and $dt$ respectively, since on split primes $a(q)\le4$, on inert primes $a(q)\le2$, and each progression has density one half.

Let $G$ be the group of all the fields, identical to the one obtained by discarding $M$. Choose $e$ small in terms of the absolute exponents in [strict separation](R2119-strict-separation-of-the-ternary-and-quartic-radicals-at-transition.md), [the small cubic conductor theorem](R2119-octahedral-power-saving-with-a-small-cubic-resolvent-conductor.md) and the forced sign theorem. The bounds on $\tau$ follow. Every character of $G$ outside $\{1,\chi_M\}$ has conductor at least $P^{c}$ for some absolute $c>0$. Consequently by (2) of [the nonprincipal cancellation theorem](R2119-a-small-conductor-relation-among-actual-rotation-signs-at-transition.md) the corresponding weighted sums of $a(n)/n$ against a smooth compactly supported test in $(1-e,1)$ in the $\log_H$ coordinate are power-saving in $P$. Indeed one can require $H^e<P^{c/8}$ and sum over dyadic blocks. Projection onto complex conjugation therefore gives $2/|G|$ times the $\mu_{-,H}$ test, up to a vanishing error after normalization. But complex conjugation contributes nothing in the limit below one. True poles cost $P^{-1/2+o(1)}$ on compact intervals by the divisor estimate of the octahedral theorem. At every remaining positive coefficient in this class $P\le2^{\omega(n)}\sqrt n$, impossible in a compact subinterval of $(0,1)$. Thus $\mu_-=0$ on $(1-e,1)$.

At zero the negative side has no atom. Indeed positive coefficients with negative sign have an odd-multiplicity prime of negative sign. Away from poles the trace test of the bounded-rank theorem excludes every such prime below a fixed power of $P$, and poles themselves are $\ge\sqrt P$.

## 2. The jump

The logarithmic derivative as in the bounded-rank continuity theorem gives the two convolution identities
$$
         t\mu_+=\mu_+*\omega_++\mu_-*\omega_-,
         \qquad t\mu_-=\mu_+*\omega_-+\mu_-*\omega_+ .              \tag{2}
$$
Indeed the higher prime powers omitted in $\omega$ have total scaled mass $O(1/\log H)$, and the identities pass to limits by local boundedness. Thus both $\mu_\pm$ are absolutely continuous away from zero. Their densities are locally integrable even across zero after removing $m\delta_0$ from $\mu_+$, where $m\ge0$.

Write $h_-=d\omega_-/dt$. On $(0,\infty)$ the density of the second right side in (2) has the form
$$
                              m h_-(t)+F(t)
$$
with $F$ continuous and nonnegative. This follows by convolution of the remaining locally integrable densities with locally bounded densities, truncating on compact intervals and translating the integrable factor in $L^1$. Hence $F$ vanishes on $(1-e,1)$ and at one. On the right of one $m h_-(t)+F(t)=t/2$ almost everywhere. Since $h_-\le1$, we obtain $m\ge1/2$ and (1). We also obtain $h_-=0$ almost everywhere in $(1-e,1)$.

## 3. The earlier gap

The support of $\mu_+$ contains every real number greater than $\tau$. To see this, let $S$ be the positive support of the limiting admissible prime measure in [the three-cycle product theorem](R2119-products-of-three-cycle-primes-in-every-logarithmic-interval-above-the-cubic-threshold.md), passing to a further subsequence if necessary. In its notation $4b=\tau$. The argument of §2 there shows that finite sums of points of $S$ are dense in $(\tau,\infty)$. The deletion of $R$ is harmless. At all those undeleted primes $a(q)=1$, so $S$ lies in the support of $\omega_+$. By (2), starting from the positive mass at zero, the support of $\mu_+$ contains every such finite sum. This proves the assertion by closedness.

If $s\in(0,1-\tau)$ belonged to the support of $\omega_-$, adding a point of $(\tau,\infty)$ would give a point of $(1-e,1)$. By the second equation in (2) this contradicts the gap in $\mu_-$.
