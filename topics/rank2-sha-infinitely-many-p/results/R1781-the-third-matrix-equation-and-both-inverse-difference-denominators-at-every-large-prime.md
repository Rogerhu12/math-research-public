# R1781 — The third matrix equation and both inverse difference denominators at every large prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-third-matrix-equation-and-both-inverse-difference-denominators-at-every-large-prime.md)。以下保留全部证明正文。

# The third matrix equation and both inverse difference denominators at every large prime

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and use the original Cartan marking. Fix **any sufficiently large prime** $p$, without requiring ordinary reduction or splitting in an auxiliary field. Put $m=p^a$, $R=\mathbf Z/m$, $M=E(\mathbf Q)^\wedge_p$ and $g_p=v_p(\gamma_p)$, possibly infinite, for [the original alternating scalar](../notes/2026-12-10-one-integral-split-scalar-and-simultaneous-square-divisibility-of-all-tame-traces.md). Let $T_-$ generate the completed negative point line over $F$.

Take the degree-$m$ direction $\chi$ on any finite support $J$ of split acyclic conductors, so $q$ is good and split in $F$, $m\mid q-1$ and $A_q=a_q(E)-2$ is a $p$-unit for each $q\in J$. Use the actual full conductor trace $P$ to $D/F$ cut out by $\chi$, with generator $\sigma$ of value one. Put $z=(\sigma-\sigma^{-1})/2$, let $L$ be the trace-zero completed point lattice, and write $d_i$ for the least $t\ge0$ such that $p^tP\in z^i L$.

In the ordinary alternating graph at precision $m$ let $l_\chi$ be the linear mixed row and $Q_\chi$ the quadratic positive block. Set $c_1$ equal to the valuation of the row restricted to the rational plane $M/m$, and $c_2$ to that of $Q_\chi(P_1,P_2)$ for an integral basis of this plane. Use valuations capped at $a$. Then
$$
 \boxed{\quad
       d_1=(a-g_p-c_1)_+,\qquad
       d_2=(a-g_p-\min(c_1,c_2))_+ .
       \quad}                                                       \tag{1}
$$
The two exponents are zero for $g_p=\infty$. When $l_\chi|_{M/m}=0$, the actual second moment
$$
                 \sum_{j=0}^{m-1}\binom j2 \sigma^jP\bmod m           \tag{2}
$$
is the restriction of an old negative point class generating $p^{\min(a,g_p+c_2)}R T_-$. The same assertions allow zero coordinates of $\chi$ on $J$ with the full conductor trace retained.

This extends the two-denominator formula of [the original length calculation](../notes/2026-12-10-exact-original-length-in-the-inert-scalar-and-both-split-difference-denominators.md) to every large $p$ with $g_p$ in place of the half length. Its equality to the half length there still uses the hypotheses stated in that calculation. Here only the first moment formula and the equation of the actual point in degree three are needed. In particular we do not compare the entire point with a Pfaffian.

## The finite graph and the two moments

Use the finite integral presentation of [the compact class construction](../notes/2026-12-10-a-compact-pfaffian-class-with-the-full-residual-vector-on-every-split-abelian-p-extension.md) over the product of the conductor fields, at precision $m$. The graph part of that construction, before forming a Pfaffian, uses neither a dimension bound nor a nonvanishing direction. In particular it comes from the strict socle test and the self-dual relaxed coordinates over the group algebra. The parameter projection is compatible with trace to a quotient by summing over the fibers. On the free parameters restriction from $F$ is multiplication of a constant column by the group norm. These follow by the split auxiliary localization, or by the permutation module maps in Shapiro's lemma. The three old point vectors give primitive independent coordinates by their residual Kummer injection. Use $T_-$ as the negative basis vector.

For a cyclic specialization work through degree three in $z$. This truncation is valid over $R$, since all coefficients of $(1+v)^m-1$ of degree below $p$ vanish modulo $m$, with $v=\sigma-1$. The inversion symmetry of the signed graph gives the matrix
$$
          \begin{pmatrix}
                 A+z^2 Q_\chi& z l_\chi^{\rm t}+z^3 L_\chi\\
                 -z l_\chi-z^3 L_\chi^{\rm t}&0
          \end{pmatrix} \pmod {z^4},                                \tag{3}
$$
where $A$ kills $M/m$. Its degree-one row on the old points is the first obstruction against $T_-$ up to a fixed unit. To see this integrally, take the relaxed lift with constant finite parameters of an old point and zero complementary singular parameters, through degree one. Its only discrepancies from local finite lifts occur at the auxiliary places. Pairing these singular coordinates with the old negative class evaluates exactly the degree-one row there. This is the same calculation as in [the residual graph](../notes/2026-12-10-an-alternating-matrix-over-the-full-split-group-algebra-with-the-prescribed-first-two-blocks.md) over $R$, since the local coordinates are free dual pairs, and it uses the very discrepancy defining the first obstruction. The normalization is independent of the direction.

Center the actual point in the product field by a single translation so that reflection acts by $-1$. This is possible by inversion of the class group and the odd degree of the product, since reflection gives the negative of a translate up to fixed torsion. Such translation changes neither denominator, nor (2) when the first moment is zero, by shifting the summation index. The augmented point vanishes by the conductor-one normalization. Hence in the signed parameters its cyclic projection is of the form
$$
                      \binom{z x_1+z^3 x_3}{z^2 v_2}\pmod {z^4}.
$$
Indeed the positive coordinates are odd under inversion and the negative coordinate even. Both $Q_\chi$ and $v_2$ are homogeneous quadratic in the direction on this fixed support. In centered variables each generator specializes by $z_i\mapsto\chi_i z\bmod z^3$, with no quadratic term.

For clarity put $D_h=\sum_j\binom jh\sigma^j$, $N=\sum_j\sigma^j$. Modulo $m$ one has $D_1 z=-N$, $D_2 z^2=N$ and $D_2z^3=0$. These follow by shifting the index and using $z=v-v^2/2+\cdots$. Consequently the old first moment in the graph is $-x_1$. By the simultaneous split formula there is a common $\lambda_J\in R$ with valuation $\min(a,g_p)$ such that
$$
             x_1=\lambda_J\,\mathcal J(l_\chi|_{M/m}) .               \tag{4}
$$
The factors $\prod_{q\in J} A_q$, the row convention and the sign are absorbed into $\lambda_J$. Here $\mathcal J$ denotes alternating rotation in the chosen basis. If $p^t x_1=0$, then the second moment of $p^t P$ is exactly the restriction of $p^t v_2 T_-$ by the same identities. This equality of Kummer parameters is an equality modulo $m$ of point classes by Kummer injectivity.

## Pairing the equation in degree three

The positive equation from (3) in this degree is
$$
                         A x_3+Q_\chi x_1+l_\chi^{\rm t}v_2=0 .
$$
Pair with the two old rational points. Since $A$ is alternating and kills both, equation (4) gives
$$
              \big(v_2\ \pm\lambda_J Q_\chi(P_1,P_2)\big)
                            \,l_\chi|_{M/m}=0,                       \tag{5}
$$
with a fixed sign. Consequently at every direction with primitive restriction the first factor is zero, at full precision.

This gives the same identity of the first factor at a direction where neither entry is a unit. If necessary first enlarge the support by a fresh prime with primitive row on the rational plane, available from [the split prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md). In the common graph of the enlarged support translate the original direction by $s$ times this fresh one. These are still surjective directions, and at most one residue of $s$ modulo $p$ fails primitivity on the plane. The first factor of (5) is a polynomial of degree at most two in $s$. Three distinct allowed residues give an invertible Vandermonde matrix over $R$, so it vanishes also at $s=0$.

At zero fresh slope the point is the original one acted on by the extra Euler operator $a_r-\Phi_r-\Phi_r^{-1}$, a unit by augmentation. It preserves both divisibilities since the group algebra is local and it commutes with $z$. The graph projects to a valid graph on the old support. There is no dependence on the chosen graph in $\min(c_1,c_2)$. Indeed $c_1$ is intrinsic by the first discrepancy. When $c_1>0$, reduce to precision $p^{c_1}$. Each rational point has first row zero there, so its fixed-parameter relaxed lift is finite through degree one. Its second discrepancy evaluated against the other rational point is the indicated entry of $Q_\chi$ up to a unit, by pairing the auxiliary singular coordinates as above. A change of finite first lift adds the first obstruction of an old class evaluated against that rational point, which vanishes. In graph terms the first row is zero on the rational plane at this precision and the linear matrix has only mixed entries. Thus the valuation of the second entry capped at $c_1$ is intrinsic. Coefficient reduction of the relaxed graph gives the lower precision graph, since all free parameters lift and the same local conditions project as in the finite presentation.

## Divisibility in the actual point lattice

For a trace-zero point $W$, the vanishing of $D_1 W\bmod m$ is equivalent to $W\in zL$. Indeed $(\sigma-1)D_1W=mW$. Divisibility of $D_1W$ by $m$ gives a trace-zero quotient by torsion-freeness of the completion, and $z$ and $\sigma-1$ differ by a unit. Conversely $D_1(\sigma-1)W=-NW=0\bmod m$. If $W=zW'$ with $W'\in L$, then $D_2W=-D_1W'\bmod m$ by the shift identity on $L$. Thus $W\in z^2L$ precisely when both moments vanish.

For the centered point multiplied by $p^t$ the two tests are therefore $p^t x_1=0$ and $p^t v_2=0$. In the enlarged graph the latter coefficient is $\pm\lambda_J Q_\chi(P_1,P_2)$ by interpolation. This proves (1), including passage back across the extra Euler unit. If $x_1=0$ the second moment is negative also in the original graph, and its order is the second denominator. The negative line has a unique subgroup of that order. This proves (2).