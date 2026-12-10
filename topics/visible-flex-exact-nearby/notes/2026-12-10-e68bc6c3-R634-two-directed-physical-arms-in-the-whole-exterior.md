# Both one-sided physical arms in the complete twelve-group inverse

At the R607 lock take the smaller twelve-group exterior and the two physical material heights and tests of the 37381-coordinate reduction. In its original $\mathbb C^2\oplus P$ physical Wronskian product the **whole solved block** has weak inverse norm below $80.551$, in both orientations. The corresponding inverse in the fourth-order norm $\|(\alpha,w x)\|$, $w(j)=\max(1,|j|/2^{77})^4$, has norm below $584.643$ with southern launch and $656.692$ with northern launch. Both estimates allow arbitrary data in the two physical rows and on the entire infinite exterior. The remaining 37381-coordinate Schur equation and its true control, mean, gauge and phase rows remain in the original reduction. [Actual smaller partition, signed two-dimensional Schur and 680/20 lower form](../results/R634-both-physical-directions-on-the-smaller-twelve-group-complement.md)

Write $T=(P B P)^{-1}$ for the exterior Wronskian inverse. The original raw matching row is $L_P B$ with $|L_j|=1/\sqrt3$; hence $\|T\|\le 50/\sqrt3=t$. Write $P_5$ for the first five bands and $D_*$ for the weights 680 on $[24576,27500)$ and 20 on the next four through 63999. The complete signed real form for $x=Tf$ dominates $\|D_*^{1/2}P_5x\|^2$. Pairing its equation with $x$ and using the weak inverse on the **unrestricted** $f$ gives
$$
 \|D_*^{1/2}P_5Tf\|^2
 \le {1\over\sqrt3}\|f\|\|Tf\|
 \le {50\over3}\|f\|^2 .
$$
The signed unitary and the phases commute with $D_*$. The real form for the adjoint has the same quadratic floor; equivalently move the signing unitary through the two commuting projections after taking the adjoint of the signed equation. This gives the identical estimate for $T^*$. The bound uses both of the established lower forms, the ordinary .020 floor through the bound for $\|Tf\|$, and the separate $D_*$ bound. No sum of those floors is used.

Let $C_S$ map the two incident southern physical coordinates into the northern exterior row and $C_N^*$ be the opposite row on the southern exterior. The prior directed end-to-end proof gives their two column or row norms from 24576 as $(4.713504,4.846848)$, $(108.348536,109.820161)$; above 64000 they are $(3.992,4.105)10^{-24}$, $(9.176,9.300)10^{-23}$, respectively. Each complete arm from 27500 costs at most the 24576 price times
$$
 r=(27501/24577)^{1/6}e^{-.00141(27500-24576)}.
$$
For a pair of arms with Euclidean sums $H_0,H_1$ at 24576 and 64000, the dual $D_*^{-1/2}$ bound on its first five rows is $H_0\sqrt{1/680+r^2/20}$. Split only the end of the arm and use the one-sided inequality on its low end, and $t$ on its high end. This proves
$$
 \|T C_S\| \le s<1.063343,\qquad
 \|C_N^*T\| \le n<24.263820 .
$$
For each arm the price is $\sqrt{50/3}\,H_0\sqrt{1/680+r^2/20}+tH_1$. Every internal visit to every group is allowed. The second bound is on the actual opposite input/output ordering. Reversing both physical incidences exchanges $s,n$.

With $a=1.610$, the original exact two-row Schur inverse has norm below $a$. Block reconstruction for data $(d,f)$ gives bounds on its physical pair $\alpha$ and exterior coordinate $x$:
$$
 \binom{\|\alpha\|}{\|x\|}\le
 \begin{pmatrix}a & an\\sa&t+san\end{pmatrix}
 \binom{\|d\|}{\|f\|}.
$$
The norms of the one-sided products, including the original projected inverse at every occurrence, give both off-diagonal factors. The nonnegative $2\times2$ comparison has largest singular value below $80.550287$. The reverse comparison is its transpose.

For the strong row, apply the [complete fourth-derivative inverse](2026-12-10-e68bc6c3-R634-four-derivatives-on-the-twelve-physical-groups.md) to the actual material field equation with raw source $L_P(f-C_S\alpha)$. Its separate-source estimate gives
$$
 \|wx\|\le7.727839\|x\|+
 {67.710\over\sqrt3}\{\|(w-I)f\|+\|(w-I)C_S\|\|\alpha\|\}.
$$
The second norm in braces is $<10^{-200}$ on both original ends. Indeed it vanishes below $2^{77}$, while past $64000$ each arm costs at most its stated 64000 upper norm times $((1+j)/64001)^{1/6}\exp[-.00141(j-64000)]$ on its entire restricted output above $j$. On dyads starting at $2^{77}$, multiplication by $(1+2j)^4$ and summation cost less than $10^{-200}$, including both columns. Use $\|(w-I)f\|\le\|wf\|$ for arbitrary strong input and the preceding $2\times2$ comparison for $\alpha,x$. Computing its new positive two-row singular value proves the two stated complete strong inverse estimates.

For the [actual one-way source](2026-12-10-e68bc6c3-R633-the-complete-one-way-tail-shooting-row.md), retain the separate $H^{-1/3}_X$ and full positive slow norms. The input $d$ costs at most $1.5\sqrt2$ times the former, while the exterior $f$ costs the latter and $\|(w-I)f\|<10^{-200}$. The resulting upper bounds include the two physical coordinates in the rebuilt initiating material height.

| Starting end | $\|\alpha\|$ | $\|x\|$ | $\|wx\|$ | Initiating $\|Y\|_{H^{1/3}_X}$ |
|---|---:|---:|---:|---:|
| South | $4.321069\,10^{-21}$ | $7.787882\,10^{-21}$ | $6.018350\,10^{-20}$ | $6.299974\,10^{-8}$ |
| North | $1.754478\,10^{-22}$ | $7.215148\,10^{-21}$ | $5.575750\,10^{-20}$ | $5.836663\,10^{-8}$ |

In the last column add the original material $e_2,e_3$ to the complete $m^{-1}d(D)^{-1}x$ recovered in the true optical label. Their individual $H^{1/3}_X$ costs are below 1.5. This bounds the actual initiating height of the direct solved response when the complementary finite coordinates are held zero. In the final block equation the same inverse also acts on their incoming load. All displayed comparisons are evaluated with exact fractions, rational upper roots and a lower exponential sum. [Exact checker](r508_physical_material_integral/r634_two_directed_strong_arms.py)


[Preceding estimate](2026-12-10-e68bc6c3-R634-four-derivatives-on-the-twelve-physical-groups.md).

Sources: [r634_two_directed_strong_arms.py](r508_physical_material_integral/r634_two_directed_strong_arms.py). Run the linked Python calculation with no arguments. Regenerated numerical output SHA-256 eeec9185d8c891fe2fad27db6aa4e205aeb7753e6d9687b41fa97dcaff1a2aed.
