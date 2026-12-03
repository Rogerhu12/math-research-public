# R3. Two fixed characteristic-zero germs for the original divided elliptic coefficient

**Proved intermediate result.** The fixed-germ identity below does not assert nonvanishing for infinitely many primes.

For each numerator on the common target $A:y^2=x^3-5x$ of #14 R67, write $J_d$ for the **actual** based elliptic logarithm pulled back by its specified finite test vector, $X_b=tU_b/B_b$ for the period coordinate, and $j_{d,m}=[X_b^m]J_d$. Put $V=B_b/U_b$, $D=t\,d/dt$, $G_d=V\, dJ_d/dt$. All constants are taken in the same embedding and algebraic chart as R67. In particular the derivative is that of the map with the quadratic Gauss test at $\ell$, not the unprojected spherical differential. One can do everything on $b=1$ by R67's transport $t_b=b^3t$, $X_b=b^3X_1$. Re-expressing an original expansion in $X_b$ as an expansion in $X_1=X_b/b^3$ multiplies its coefficient $j_{d,m}$ by $b^{3m}$ (a unit at the primes considered). The following formulas in each row use its original chart and so need no power of $b$.

For each fixed integer $h\ge1$ form the **fixed** germ
$$
 S_{d,h}(t)=\sum_{r=0}^{h-1}D^r\left(G_d(t)\frac{(\log V(t))^r}{r!}\right).
$$
For every sufficiently large inert $p$ and in fact every $h\ge1$ (with $p$ fixed and good for the differential and chart),
$$
 (p+1)j_{d,p+1}\equiv [t^p]S_{d,h}(t)\pmod {p^h}.
 \tag{1}
$$
The $[t^p]$ entries of (1) are integral even if the unrestricted series has denominators. The construction uses characteristic-zero $V$, not an unspecified lift of a finite-field coordinate.

**Proof.** Write $a=dJ_d/dt$. This is the fixed regular algebraic differential coefficient at the mark after clearing a fixed denominator. It has order three by the proved fourth contact of the two actual maps. Lagrange inversion, or the formal residue of $X_b^{-m}dJ_d$, gives
$$
 m j_{d,m}=[t^{m-1}]a(t)V(t)^m .
$$
Put $m=p+1$. In the coefficient under consideration only $V\bmod t^{p-2}$ occurs. The Picard–Fuchs equation for $B,T=tU$ is $((1-ct^2)y')'=(5c/36)y$, $c=27/(4b^6)$. Its coefficient recurrence for $k\ge0$ is
$$
 (k+2)(k+1)y_{k+2}=c(k(k+1)+5/36)y_k.
$$
Thus $B$ through degree $p-3$ and $U$ through degree $p-3$ are $p$-integral (for $U$ one needs $T$ through $p-2$). Both are units with constant one, and $V\in1+t^2K[[t]]$. In $W[t]/t^{p-2}$ the logarithm of $V$ is integral: its nonzero terms from the logarithm series have index $<p$, and its constant is zero. In characteristic zero $V^p=\exp(p\log V)$. For the desired coefficient only $r\le\lfloor(p-3)/2\rfloor<p$ occurs. Every surviving $r!$ is a unit. Keeping $r<h$ therefore gives the value modulo $p^h$, for arbitrary $h$. Finally $[t^p]D^rH=p^r[t^p]H$ exactly. This proves (1). The differential $a$ has no integration denominators here. This was the reason for doing Lagrange inversion before applying the truncation.

For $S_d=S_{d,2}=G_d+D(G_d\log V)$, the actual first divided digit on $A$ is
$$
 \frac{K_{d,p}(x_*)}{p^2}\equiv
 -\frac{x_*}{p(p+1)}[t^p]S_d(t)\pmod p.
 \tag{2}
$$
Indeed R67's first divided digit gives $K_{d,p}(x_*)/p^2\equiv -x_*j_{d,p+1}/p\bmod p$. It applies to the actual common-target numerator by the common-800 fourth-contact result. The unconditional rank-two divisibility and the unit $x_*$ give $[t^p]S_d\in pW$. The modulus $p^2$ in (1) permits the division in (2). Nonvanishing of either right side is sufficient for ordinary Kummer-condition finiteness over $\mathbf Q$ for that row, by R67's relative square and #17 R16 §5. More generally, reference cancellation is allowed in the *quotient* of (2)'s characteristic-zero $j$'s (next paragraph). A nonzero higher digit of $j_{d,p+1}$ alone need not yield a nonzero $K_{d,p}(x_*)$.

**A reference-sensitive test that allows unbounded common depth.** The same construction for the reference $G_d^{\rm map}$ on $A'_d$ gives its $S'_{d,h}$ and $j'_{d,m}$. This reference has order exactly four as well. For all sufficiently large inert $p$ it has $j'_{d,p+1}\ne0$ by the common-800 positive-weight comparison and Greenberg nonvanishing in the allowed weight progression. R67 (2) of the common-800 comparison and the original R23 give, outside fixed bad primes and at nonzero references,
$$
 v_p(R^\theta_{p+1})=v_p(j_{d,p+1})-v_p(j'_{d,p+1}).
$$
Here the phase $\bar u^{p+1}$ is a unit, as is the fixed calibrating scalar. #14 R33 (and #17 R16's exact integral specialization) give $v_p R^\theta_{p+1}\ge2$ whenever the usual primary group is infinite. To see the latter directly, that hypothesis gives $\dim\mathrm{Sel}\ge3$ by rank two and positive corank of the usual primary group. The signed integral Rubin element has central order at least this dimension, and its order is even by #17 R16 §6, hence at least four; its value at the depth-one specialization belongs to $p^4$, and its valuation is $2v_pR^\theta_{p+1}$ as in R16 §4. Thus at any prime at which $v'=v_p(j'_{d,p+1})$, the fixed-germ computations with $h=v'+2$ suffice to distinguish the possible difference one; detecting it proves usual finiteness even when the ordinary divided digit (2) vanishes because $v'>0$. The construction uses arbitrary finite accuracy for two *first-weight* coefficients. It does not supply the arbitrary-depth characteristic-zero secondary endpoint or a uniform bound for $v'$.

**Scope of the comparison check.** R67 constructs each numerator and reference from the same adjacent factor $L_{5d}(m-1)$ at positive $4\mid m$; its two base-change pairs are $(\rho^{2m+1}\chi_d,\rho^{2m-1}\chi_{5d})$ and $(\rho^{2m+1}\chi_b,\rho^{2m-1}\chi_{5d})$. At $\ell$ the former has the two conductor-one factors and the finite Gauss vector, with Whittaker restriction to the torus proportional to the quadratic character on units; the reference has one ramified factor and the full local zeta test. The conductor-exponent difference accounts for the surviving relative phase, which is a unit at the inert research prime. This agrees with the primary split zeta formula in M.-L. Hsieh, *Special values of anticyclotomic Rankin–Selberg L-functions*, Doc. Math. 19 (2014), Lemma 3.4. The based $J_d$ has zero first-node mean by $a_p(A)=0$, cusp torsion of the Hecke trace and torsion of the central numerator image; the reference mean is nonzero. Applying the residue identity to $m=(p+1)p^\nu$ in the R67 companion gives the square of $K$/reference equal, up to its displayed fixed and period factors, to the square of the original Cauchy slope. Only its zero set is used for (2). Neither the common adjacent factor nor the shared target identifies the finite tests of the two numerators. This note does not reprove the global toric or Gross–Zagier formula.

**Remaining horizontal step.** Even after fixing $V$ and both $G_d$, no proof is available here that the two actual coefficients $[t^p]S_d$ fail simultaneous $p^2$ divisibility for infinitely many inert primes, or that their reference-adjusted differences equal one infinitely often. No assertion about the frequencies is used in (1)–(2).

**Precise source pointers.** Throughout use good $p\equiv3\bmod4$ outside the fixed finite exceptional sets of the cited theorems, including the primes of bad reduction of the marked maps, ramification of their coefficient field, and nonunits among the fixed calibrations. Keep both markings and the embedding simultaneously transported. The reference-sensitive valuation test is used at $j=1$ with nonzero original signed reference and nonzero elliptic reference. Both hold for all sufficiently large inert $p$ by the positive-weight nonvanishing cited in the common-target paper; no quotient at a zero reference is asserted.

- [R63, Gauss–Manin foliation](../../Astra-TwoSha-421b40c0-20261203/results/R63-original-gauss-manin-foliation-and-relative-hasse-curvature.md) and [R64, original Cartier evaluation, proof of (1)](../../Astra-TwoSha-421b40c0-20261203/results/R64-original-central-cartier-evaluation-and-the-two-cusp-logarithm.md) give the marked Picard–Fuchs equation and the integral truncation of $B,U$.
- [R67, common conductor-800 comparison, (1) and (2)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md) identifies the relative square and the actual target maps. [R67, secondary primitive, (3)–(5)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-original-inert-slope-as-a-second-primitive-at-the-torsion-heegner-projection.md) identifies the radial residue and includes the derivative factor $m$.
- [R67, divided first digit, (1)](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-first-divided-digit-on-the-elliptic-miller-divisor.md) gives the sign and $p^2$ normalization; [common fourth contact, (1) and conclusion](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-fourth-contact-on-the-common-conductor-800-curve.md) extends this use to both numerator maps on $A$.
- [R33 supplement, (1)](../../Astra-TwoSha-421b40c0-20261203/results/R33-all-inert-central-weights-under-usual-infinity.md) gives the valuation implication above. [#17 R16 §§4–6](../../Astra-ShaPair-4ec5e805-20261203/results/R16-central-cauchy-slopes-and-the-original-usual-selmer-group.md) gives the specialization and usual Selmer bound with the corrected smoothing and the even-order argument.
- [Hsieh 2014, Lemma 3.4](https://ftp.gwdg.de/pub/misc/EMIS/journals/DMJDMV/vol-19/24.pdf).
