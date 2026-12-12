# Unconditional in the inert level: nearly quadratic singular multiplicity

**Theorem (proved).** Use the actual hypotheses of [the angular fibre theorem](R2119-retaining-three-power-angular-fibres-at-the-entire-actual-conductor.md), in particular $K=\mathbf Q(\sqrt{-3})$ and cubic local unit characters at all conductor primes away from $6p$. For **every** sufficiently large inert $p$ let $L_1=\log p$, $L_{i+1}=\log L_i$, $A_*=\exp(L_2^2)$. Write $e_s=e_{\xi^s}$ for the number of failing eigenlines of that theorem with primitive principal generator $\xi$. Then
$$
             \sum_{\substack{s\bmod p-1\\ \gcd(s,p-1)\le A_*}} e_s
                         \ge p^2\exp(-C L_2 L_3)                     \tag{1}
$$
for an absolute $C$. No distribution or size assumption on the primes in the conductor is used. This removes the small three-part restriction from [the earlier multiplicity theorem](R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level.md), enlarging the range of principal indices slightly. In particular any of these actual branches with conductor one away from $6p$ is excluded.

## 1. Sampling in the presence of fibre labels

We first extend [the radial sampling theorem](R2119-linear-rank-from-sampling-the-principal-series-exponent-on-two-angular-sets.md). Index angular rows and columns by the same progressions as there, **each with all the indicator labels** in (2) of the angular fibre theorem. Write $H=\operatorname{ord}\nu$ as there, $g_0=N/(dH)$. The conclusions and the probability $3/4$ for the rank lower bound hold with $g_0$ in place of $g$, assuming $dH/D$ sufficiently large. Here $D$ is the bounded step dividing $d$. This includes $d=1$; progressions may repeat positions.

Indeed, group the edges at fixed radial value now by the pair $(z,i)$ consisting of the old label $z=\kappa(x)^D$ and the indicator label $i$ of $x$, and similarly on the right. Multiplicity per pair is at most $M g_0 D$. Collision counting on the isolated graph uses the kernel of both labels, of size $g_0 D$, so the same middle rank follows. In the submodular proof replace the angular diagonal $Z$ by the diagonal with entries $c_i z$, for nonzero scalars $c_i$ chosen in the algebraic closure so that all distinct pairs have different values. Multiplication by its $j$th power still changes a start row to a progression row times a scalar, since each row sees just one label $i$. On the right use inverse angular labels. Interpolation on each radial block still costs at most $l=2M$ steps. On the resulting coordinate axes the start rows have rank at least $|A|/(d/D)$ times the number of distinct pairs: apply the translated Fourier basis argument separately for each indicator label and add, by disjoint support. These changes give expansion $\rho/(lM g_0)$ on the left, and the analogous one on the right, proving the extension.

In what follows the initial matrix always has this form. When the two prime-to-three angles differ up to inversion, normalizer terms vanish by summation in the $d$ coordinate, unaffected by the indicators because $d$ and $H$ are coprime. When $9\mid g_0$ they vanish for all angles, as in §2 of [the high three-part theorem](R2119-a-high-three-part-obstruction-in-each-individual-principal-series.md). In both cases the same isolated graphs and radial powers apply.

## 2. Large residual order, $d\ge p^{1/2}$

Take $B=3$ in the fibre theorem, so $g_0\le324$. Project $\Gamma_1$ to the unit group modulo $d$ and use the construction of §§1–2 of the earlier multiplicity theorem. Here are the details of the changes. The lower bound $\log\lambda(d)\ge c_0 L_2L_3$ uses only $\log d\gg L_1$, and the proof there is unchanged. Use $W=\exp(c_0 L_2 L_3/3)$, the principal index cutoff $H_0=\exp(bL_2L_3)$ with sufficiently small absolute $b>0$, and the two sets $U,V$ with start densities
$$
                    \rho\ge W^{-1/16}L_2^{-C_1},\qquad
                    \sigma\ge\tfrac12 L_2^{-C_1}.
$$
These sets avoid all forbidden projected ratios, including the two signs. Confluence uses **all** lifts at each prime-to-three exponent within $\Gamma_1$. It does not enlarge the allowed projected ratios: if a system occurs on both sides, two of its actual exponents still have such a ratio. Systems with stabilizer of size $\ge W^{1/2}$ in $\Gamma_1$ number at most $O(N\log p/W^{1/2})$ for each admissible $s$. The count of incidences uses the original exponents, before taking the indicator combinations. Thus (3) of the fibre theorem gives the upper bound
$$
                        e_s+O(N\log p/W^{1/2})
$$
for the whole block including all indicators.

Sample by §1. The list lengths have product $\ll g_0^2 W^{1/16}L_2^{2C_1}\le W^{1/8}$. A block outside the index cutoff costs at most $l\rho dH$ in rank. Consequently their total expected cost is
$$
          \ll N g_0 L_2^{C_1}\exp(-c_b L_3 L_4)=o(N)
$$
by the gcd tail (2) of the earlier theorem. The same expected-rank comparison as there gives $\sum_{\gcd(s,p-1)\le H_0} e_s\gg p^2 W^{-1/8}$, sufficient for (1).

## 3. Small residual order, $d<p^{1/2}$

Here $P=3^{v_3(N)}\ge N/(108d)\gg p^{1/2}$. Let $B$ be a power of three of size $\asymp(\log p)^2$ large enough to exceed $30(1+t_s)^2$ for every admissible $s$, where $t_s\ll\log p$ is the actual good count. Then $B\mid P$ and $B\mid g_0\le108B$. For each $s$ use separately the two three-adic classes of §1 of the high three-part theorem, with all primitive $d$-exponents on both sides. Their common support has size $O(N B\log p/P)$. The second class $v$ may depend on $s$: **the initial reduced matrix does not depend on $v$**. In fact the prime-to-three exponent and the indicator in the fibre formula are the entire remaining data after reduction of the phases. At the marked low types both classes are one modulo three. The sign at the ramified prime is unchanged, and the dual line is fixed. This gives, on precisely the same sets of angular and indicator coordinates for the stack, the rank bound
$$
                             e_s+O(N B\log p/P).
$$
The removal of normalizer terms uses $9\mid B$ as above.

Take $U,V$ equal to all primitive $d$-exponents. Use the bounded step $D$ from §2 of [the stacked proof](R2119-a-carmichael-bound-for-unbounded-conductors-by-stacking-principal-series.md). The start densities are at least $L_2^{-C_1}$ after increasing the constant, also for bounded $d$ by the same product count. We have $dH/D=N/(Dg_0)\gg p/(\log p)^2$. Hence §1 supplies a stack of expected rank $\gg p$ with $k_1k_2\ll (\log p)^4 L_2^{2C_1}$. Now
$$
               \Pr(\gcd(s,p-1)>A_*)\le \exp(-c' L_2 L_3)
$$
for uniform $s$: use §2 of the earlier multiplicity theorem with $u=L_2$, $t=\log u/(4L_2)$, whose log moment is $O(\sqrt u\log u)$ while $t\log A_*=u\log u/4$. Thus even charging $O(N)$ per omitted block gives expected loss $o(N)$, and $k_1k_2 N B\log p/P=o(N)$. Summing the remaining rank bounds and using uniformity of every sampled sum index gives
$$
                     \sum_{\gcd(s,p-1)\le A_*} e_s
                           \gg p^2/((\log p)^4 L_2^{2C_1}).
$$
This finishes (1), including trivial prime-to-three angular order.
