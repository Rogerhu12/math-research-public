# R2010 — The exact pole threshold for extracting the original physical class on the modular curve

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-exact-pole-threshold-for-extracting-the-original-physical-class-on-the-modular-curve.md)。以下保留全部证明正文。

# The exact pole threshold for extracting the original physical class on the modular curve

**已证明的中间结论。主问题尚未完成。**

Let $X$ be the fixed fine modular curve of [R1993](../notes/2026-12-11-the-entire-original-angular-class-on-the-affine-curve-of-coefficient-144-and-the-sharp-elliptic-denominator.md), $\mathcal S$ its supersingular divisor lifted by $E_{p-1}$, and $Y,W,Z$ the unreduced physical columns on $X$ itself. Thus
$$
       W=V f^0\,dq/q,\qquad Y=dZ-\beta_*W,\qquad
       f^0\,dq/q=\pi^*\omega/(10c_0)
$$
with $E:y^2=x^3+144$, $\omega=dx/(2y)$, and $\Pi=[p+1]\pi$. Work over a sufficiently large finite unramified coefficient ring $\mathcal O$ at a sufficiently large inert prime $p$. One can pass to a larger such ring to separate the sections and then descend the residue sum. Use the actual width-one cusp and the marking conventions of R1993.

For precision $t\ge1$ and a pole allowance $k$ put
$$
    k\ge36(t+3),\qquad e=\lfloor\log_{p^2}k\rfloor,\qquad 2e\le t .
$$
Consider all integral rows modulo $p^t$ on finitely many coefficients at the cusp which annihilate $dH$ for every integral function with poles bounded by $k\mathcal S$. Equivalently one may first work with the integral differential lattice with poles bounded by $(k+1)\mathcal S$ and at most simple poles at the cusps. Then
$$
    \boxed{\displaystyle
      \{\lambda(W):\lambda\text{ such a row}\}=
                            p^e\mathcal O/p^t\mathcal O .}          \tag{1}
$$
The upper construction uses the first
$L=(2+(k+1)(p-1))\deg\mathcal L$ positive indices, with the constant coefficient allowed, where $\mathcal L$ is the Hodge bundle. The obstruction holds for **every** length. Thus the scaling for extracting $\beta_*$ from $Y$ in this problem has an exact threshold at $k=p^{2h}$. The same obstruction applies to each individual old column $Vf_d$ of [R1992](../notes/2026-12-11-one-fixed-second-kind-differential-and-the-cost-of-extracting-the-original-angular-class.md). The result strengthens the threshold $48(2h+4)p^{2h}$ in that proof. It concerns linear rows on the entire derivative lattice.

## Removing excess poles without changing a differential

Here is the elementary truncation used for the obstruction. Let $m\ge1$, $Q=p^m$, and take an integral ordinary function $B$ with a finite pole bound modulo $p^m$ on $\mathcal S$, not necessarily $Q$. Suppose
$$
      B\bmod p\text{ has pole orders }\le Q,\qquad
      dB\bmod p^m\text{ has pole orders }\le Q+1 .
$$
Then modulo $p^m$, $dB=dH$ for an integral function $H$ with poles bounded by $Q\mathcal S$.

Indeed let $1\le i<m$ and assume orders $>Q$ have been removed modulo $p^i$. In the Laurent expansions at all sections, a term $b_{-j}z^{-j}$ with $j>Q$ satisfies $j b_{-j}=0\bmod p^m$. Thus $b_{-j}/p^i\bmod p$ can be nonzero only when $p^{m-i}\mid j$. Take the $p^{m-i}$-th roots of these coefficients over the perfect residue field and divide the corresponding orders by $p^{m-i}$. They now prescribe all principal terms of orders strictly greater than $p^i$, up to some finite upper bound, with unspecified lower terms. Such a function $G$ exists on the proper special curve with poles only at these sections, since
$H^1(X_{\rm sp},\mathcal O(p^i\mathcal S_{\rm sp}))=0$
by degree, for $p$ sufficiently large compared with the fixed genus. This follows by the exact sequence for the two pole allowances. The function lifts integrally with the enlarged finite allowance by the same vanishing. Subtract
$$
                           p^i G^{p^{m-i}}
$$
using this lift. Its derivative vanishes modulo $p^m$, and it removes exactly the relevant terms modulo $p^{i+1}$ by Frobenius. Induct through $i=m-1$. The resulting section modulo $p^m$ has the required pole bound and lifts with that bound by $H^1(X_{\rm sp},\mathcal O(Q\mathcal S_{\rm sp}))=0$. This proves the assertion, including the case $m=1$. The free lower principal terms at each step are important.

## The obstruction starts exactly at the prime power

Use the integral unit-index primitive of R1992 (8),
$$
           J(q)=\sum_{p\nmid n}\frac{[q^n]f^0}{n}q^n,\qquad
           \theta J=f^0+pV^2 f^0.
$$
Here $Uf^0=-pV f^0$, and the proof of that primitive applies to this fixed form as well. In particular $J\bmod p$ has poles of order at most $p$ on $\mathcal S$. To check the sharper bound, the reduction has the expansion of
$$
                       \frac{\theta^{p-2}\bar f^0}{A^p},
$$
where $A$ is the Hasse invariant and the numerator uses the mod-$p$ modular theta operator. Its weight is $2+(p-2)(p+1)=p(p-1)$, and the expansion identity follows by Fermat's theorem, with zero constant term. Equality on the ordinary curve follows from the expansion principle. Also $V$ on functions reduces to Frobenius pullback with the tame change of marking, so it multiplies this pole bound by $p$.

For $h\ge1$ form the actual integral function
$$
        B_h=\sum_{i=0}^{h-1}(-1)^i p^{h-1-i}V^{2i+1}J .
$$
It has some finite pole allowance modulo every precision by the overconvergence estimate of R1992. Reduction modulo $p$ leaves only the last term, hence has pole order at most $p^{2h}$. The telescoping identity is
$$
      \theta B_h=p^h V f^0+(-1)^{h-1}p^{2h}V^{2h+1}f^0 .
$$
The last summand vanishes modulo $p^{2h}$ on the ordinary locus. Since $W\bmod p^h$ has poles of order at most $36(h+3)$ by the estimates in R1993, the differential of $B_h$ modulo $p^{2h}$ has pole order at most $p^{2h}+1$. Apply the truncation with $m=2h$. We obtain an integral $H_h$ with
$$
            (H_h)_\infty\le p^{2h}\mathcal S,\qquad
                        dH_h\equiv p^h W\bmod p^{2h}.               \tag{2}
$$
For the individual $f_d$ retain exactly the labels $J_{d/p^i}$ of R1992 in the summands. The weight calculation and pole argument are unchanged. Applying any row as in (1) to (2) at $h=e>0$ proves divisibility by $p^e$ since $t\ge2e$. For $e=0$ that inclusion is immediate.

## A sharp integral row before any trace

On the whole disk of each supersingular section $s$ let
$$
        L_s=\log_E\circ\Pi,\qquad
        \Lambda(\eta)=\sum_s \operatorname{Res}_s (L_s\eta).
                                                                    \tag{3}
$$
The logarithm uses $\omega$ and is zero at $O$. All these maps land in the disk of $O$ by R1993. For a differential on the complement with a Laurent expansion, residue means the coefficient of $z_s^{-1}dz_s$ in an integral parameter at the section. For an algebraic column with poles as specified, $p^e\Lambda$ is integral.

Here are the coefficient bounds proving that assertion. In the local coordinate $u=x^{-1/2}$ of [the reference calculation](../notes/2026-12-11-the-exact-frobenius-unit-of-the-full-angular-trace-and-the-elimination-of-the-varying-reference.md) we have
$$
          \log_E=\sum_{j\ge0} b_j\,u^{6j+1}/(6j+1),
                  \qquad b_j=(-36)^j\binom{2j}j .
$$
If $p^r\mid 6j+1$, then for every odd $i\le r$ the residue of $j$ modulo $p^i$ is $(5p^i-1)/6$. Thus the factorial valuation formula gives $v_p(b_j)\ge\lceil r/2\rceil$. In degree $n=6j+1$ the loss is at most $\lfloor v_p(n)/2\rfloor\le\lfloor\log_{p^2} n\rfloor$. On substitution of $u\circ\Pi$ the new series has integral argument with constant term in $p\mathcal O$. A term originally in degree $n$ contributes to degree $b$ with an extra factor $p^{\max(0,n-b)}$. Since the floor of the logarithm increases by at most one per step, the loss in positive degree $b$ is at most $\lfloor\log_{p^2}b\rfloor$, and the constant is integral. This proves the assertion because only degrees through $k$ enter (3).

For a function $H$ as in the row problem, integration by parts gives
$$
        \Lambda(dH)=-\sum_s\operatorname{Res}_s(H\Pi^*\omega)=0
$$
by the residue theorem on $X$. Thus this row kills exactly the required derivative columns, without any condition imposed at a nonordinary branch of the modular parametrization.

For $W,Y$ the convergent value of (3) is
$$
       \Lambda(W)=\mathcal B(\Pi_*W)=(p+1)c_\pi\kappa_p,\qquad
       \Lambda(Y)=-(p+1)c_\pi\kappa_p\beta_* .                      \tag{4}
$$
We detail the trace identity to cover possible ramification. First take a rational differential regular off the lifted sections. At $O$ the functional is residue against $\log_E$ on the boundary annulus. For the polynomial expansion of the traced differential this is precisely $\mathcal B$, by the principal part calculation of [the interpolation formula](../notes/2026-12-11-integral-interpolation-of-the-original-angular-class-on-the-division-fibres-of-one-two-torsion-orbit.md) (4). For a rational trace whose poles may move inside the disk, take the Laurent expansion on the outer annulus of the disk instead. In the coordinate $u$ this residue agrees with the sum of residues at the interior poles against $\log_E$. Indeed subtract the finite principal parts at those poles and expand $(u-u_0)^{-b}$ outside $|u_0|$, or first use polynomial truncations of the logarithm there and pass to the limit on a smaller circle enclosing the poles. Trace of rational differentials preserves the sum of residues over a fibre, as seen in characteristic-zero local parameters by the power map. It applies here with a regular analytic multiplier at each pole, since only finite Taylor jets enter. Hence the residue on the boundary equals (3).

For clarity on passing to overconvergent columns, approximate at precision $p^n$ by rational differentials regular off $\mathcal S$ with pole allowance $36(n+3)$, by the pole bounds of R1993 and lifting by Riemann–Roch. On the source the residues converge by the proved logarithmic loss and linear pole growth. On the target the traced approximants agree with the desired trace modulo $p^n$ on the closed affine tube. At each smaller precision $p^j$, $1\le j\le n$, the bound $36(j+3)+j-1$ applies to them by the parameter and integral trace argument in R1993. For the Laurent tail beyond the precision-$n$ bound, use the following explicit estimate. At a section $s$ with parameter $z_s$, write $u\circ\Pi=z_s B+pC$ with $B,C$ integral. For a rational approximant of pole order at most $k_n=36(n+3)$, multiplying its trace by $u^{k_n+i-1}$ makes it regular modulo $p^i$ near $O$, for **every** $i\ge1$, by expansion of this power before trace. At other points above $O$ the input is regular. Thus beyond $k_n+n-1$ there is valuation at least $n$ growing at least linearly with excess order. The logarithmic denominator bound therefore gives convergence against $\log_E$ on the target as well. For the desired trace its polynomial reductions on the affine curve give the same Laurent residue as $\mathcal B$ by (4) of the interpolation proof, passing to the limit by the same estimate (or the linear bound of R1993). This proves the trace assertion. The last values in (4) follow from the explicit reference and R1993.

At precision $p^t$ the algebraic row $p^e\Lambda$ gives the indicated analytic values modulo $p^t$. Indeed for coefficients through pole order $k+1$ this follows from integrality of the row applied to the difference from an integral lift. For orders $j+1>k+1$ the overconvergent bounds on the two columns give valuation at least $(j+1)/12-2$ in the supersingular parameter, as in R1987 and R1992, using the corresponding integral Hasse frame. One can also use the bound $36(n+3)$ at every precision: for $j>k$ the valuation is at least $t$, and whenever $\lfloor\log_{p^2}j\rfloor>e$ use the preceding annular bound. More explicitly, the tame pullbacks and traces defining $Y$ preserve the Hasse valuation at the outer radius $1/12$ and preserve integral differential frames there, as in R1993. Thus $(j+1)/12-2-\lfloor\log_{p^2}j\rfloor\ge t$ for $j>36(t+3)$ and large $p$. These tails do not contribute.

Finally the expansions through $L$ have an integral left inverse on this lattice by the degree bound. A nonzero section modulo $p$ cannot vanish to order $L+1$ at the cusp, since the line bundle has degree $L$, and an injective matrix over the residue field has a unit maximal minor over $\mathcal O$. Compose the row with the inverse and divide by the unit in (4). This proves attainment of $p^e$ in (1). The constant term at the cusp is zero on the actual columns and on derivatives. In particular for $k=36(t+3)$ this gives the exact loss for every precision satisfying $2e\le t$, including the change at each prime-power threshold. It provides a short linear test for the original scalar with all scaling accounted for. The infinitude of primes where it detects nonzero still needs proof.
