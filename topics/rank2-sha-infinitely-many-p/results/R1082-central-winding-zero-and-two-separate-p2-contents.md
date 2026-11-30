# The central ordinary winding, its exact zero, and two separate contents

**会话核验：2026-11-30。** 依赖[原完整crossing](R1082-exact-transverse-intersections-and-two-eisenstein-convolutions.md)、[同一三权trace](R1082-three-classical-rankin-cohen-weights-and-the-full137-trace.md)和[先投影后除p²](R1082-integral-fixed-weight-components-before-division-by-p2.md)。根核中央两条旧箭的原L(E137,1)=0、全部公共尖点的(j+1)修正及线性核的实际−8n/Y。为与前稿(58)区分，本文两结论顺延为(59)、(60)。

Keep the physical markings and notation of (51)–(57), with $q=137$, $\chi=(\cdot/q)$, $\epsilon=\chi_{-8}$, $\alpha=\chi\epsilon$. Put $a=\chi*\epsilon$, $b=1*\alpha$. The parameter at the central vertex is $pz$. The two projected windings there have representatives $\sum\chi(x)\{x/q,\infty\}$ and $\sum\epsilon(t)\{t/8,\infty\}$ since $\chi(p)=\epsilon(p)=1$. The positive and negative windings are absolute rational cycles after localization. All positive powers of $p$ in this argument are at the same physical prime.

**(59)** The weight-two coefficient $d_0=[1]e_0 F_0$ is exactly zero.

Indeed, the full localized weight-two cohomology of $X_0(32p)$ consists of the two degeneracies of $E_1$ as in the proof of (57). On each degeneracy, pairing the positive winding with the holomorphic form is a fixed scalar times $\tau(\chi)L(E_{137},1)=0$, using $\chi(p)=1$. Complex conjugation gives the antiholomorphic pairing as well. Thus its localized proper homology class is zero in characteristic zero. The Eisenstein boundary is disjoint from this localization.

Here is the central ordinary intersection calculation, which also handles the missing constant terms of the Eisenstein series. Work at $\ell\equiv1\bmod 8q$ as in (57). Omit the factor $(ab)^2/4$ from the signed transverse-intersection count (51) and use the central curve without a last flag at either end. For each single Hecke denominator $y=q\ell^i$ the same matrices with $C>0$ occur and one counts each interior crossing once. In the first branch $137\nmid l$ of (51), the positive product decomposition $m+4pn=q\ell^i$ with $m,n>0$ contributes $a(n)b(m)$. In the second branch $137\mid l$, the decomposition $m+4pn=\ell^i$ contributes $a(m)b(n)$. The reversed orientations double both counts. The exclusions of the preceding denominator telescope over the full Hecke operator as in (51). These counts give exactly
$$
2\bigl(c_0(\ell^j)-g(0)a(\ell^j)\bigr),
\qquad g(0)=L(0,\alpha)/2 ,
$$
for the interiors of the two complete windings. Indeed $[q\ell^j]g\,V_{4p}f$ has no zero-$m$ term since $q\ell^j$ is odd, and $f(0)=0$; at the other coefficient the only nonzero missing summand is $g(0)a(\ell^j)$. This uses $a(\ell^j)=j+1$ for the indicated $\ell$.

The starting cusps of each path with odd denominator and of each target path with denominator 8 are distinct by the gcd of the denominator with the level. At the common cusp $\infty$, close up using the width-one oriented cusp interval, equivalently displace the two windings on a small horocycle. For a single Hecke denominator the contribution is, up to the common choice of orientation, $\sum_t\epsilon(t)\sum_{x<q\ell^i t/8}\chi(x)$. Integer translations of the interval add complete periods of $\chi$, which have sum zero. Because $\ell^i\equiv1\bmod 8$, this value is independent of $i$. For a nonprimitive Hecke numerator the omitted term recovers the preceding denominator with the same weight, as in (51). Thus the full cusp correction for $T_{\ell^j}$ is a fixed multiple of $j+1$. Equivalently one can use the upper triangular Hecke representatives for $ad=\ell^j$, $0\le b<d$, excluding no representative of $T_{\ell^j}$; the $\chi$-weighted starting points for a fixed $d$ run over the full residue system with denominator $qd$, since $(a,q)=1$, with multiplicity and $\chi(a)=1$. The terms with common factors of the numerator and $d$ are included in this count.

For each desired $p$-adic precision choose $\ell$ by (57), including both central weight two and the original proper lattice. The cubic separating polynomial applied to the complete central intersections gives zero to that precision, because the true localized winding is zero. The sequence $j+1$ is the degree-eigenline in the same calculation: the Hecke recurrence at $\ell\equiv1$ to the desired precision has $j+1$ as its values at trace 2, and the polynomial vanishes at 2. Consequently applying the same polynomial to the full $c_0$ gives $d_0=0$ to every precision, as claimed.

**(60)** At the two higher weights $d_1,d_2\in p^2\mathbf Z_p$ individually, and
$$
 B_{p-4}\ne0 \quad\Longleftrightarrow\quad
 (d_2+3d_1)/(96p^2)\in\mathbf Z_p^\times.
$$
Use the degree-one rectangular kernel $\sum ab\,\tau_{a,b}=-N^{p-2}+N^{p-1}/2$ in the residue field. It kills the projected original winding, which belongs to $N^2Q$. The boundary return at infinity has $b=0$ and contributes zero to this kernel. The crossing computation (51) with this linear weight uses $ab=-4n/Y$ in the corresponding branch $m+4pn=Y$. The two oriented copies give $-8n/Y$. The polynomial identity $P_1(x)+P_0(x)=2x$, with $x=4pn/Y$, turns this entire integral sum into $-(c_1(\ell^j)/\ell^j+c_0(\ell^j))/p$. The zero-$n$ terms cancel in $P_1+P_0$. In the second branch use the same reversed Eisenstein factors and normalized trace $q^{-1}U_q$, so the denominator is its actual $Y=q\ell^j$ or $\ell^j$ respectively. Approximate the joint characteristic-zero projectors at precision greater than two before dividing by $p$, using (57). The mod-$p$ annihilation gives $d_1+d_0\in p^2\mathbf Z_p$. Now (57) and (59) imply the assertion for $d_2$. The original sufficiency implication concerns the fixed usual Selmer target. These separate contents do not establish that either of their leading digits is nonzero.


## Precision in the central argument

For each required accuracy in (59), take the maximum of the finite gluing exponents for the Fourier lattice and the central proper Betti lattice, and include both in the same finite Galois quotient. The actual prime-to-p element and the congruence ell=1 then give the indicated projector accuracy on both lattices. The scalar d_0 itself is independent of this newly chosen testing prime. Thus arbitrarily high divisibility proves its exact zero; no fixed finite collection of auxiliary primes or limit of distinct windings is being asserted.
