# R2927 — Square-root rank of the actual same-sign Steinberg tangent on two sets of parallel norm-prime arrows

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-square-root-rank-of-the-actual-same-sign-steinberg-tangent-on-two-sets-of-parallel-norm-prime-arrows.md)。以下保留全部证明正文。

# Square-root rank of the actual same-sign Steinberg tangent on two sets of parallel norm-prime arrows

Let $q$ be a good auxiliary prime at a fixed projectively neat definite quaternionic level. Use the Iwahori edge graph and the compact Weyl operator $S$ and reversal $W$ of the [same-sign augmentation calculation](../notes/2026-12-13-a-same-sign-integral-steinberg-cycle-for-every-bounded-nonzero-horizontal-source-and-the-two-alternatives-at-a-genus-packet.md). Take a sufficiently large odd prime $p$ with $n=p^b\mid q-1$, a fixed surjective multiplicative index $\operatorname{ind}_n:\mathbf F_q^\times\to\mathbf Z/n$, and $s\in\{1,-1\}$. Work to first order over $R=(O/n)[X]/(X^2)$, with $[g]=1+X$ for the generator of the diamond quotient. Put $E_s=(1+sW)/2$.

Choose an old vertex $a$ and two different available endpoint vertices $c,d$, both distinct from $a$. The number of $q$-arrows from $a$ to each of them is at least $\delta q$ for $\delta>0$ depending only on the old level, for all sufficiently large $q$ in the prescribed norm component. This follows from the fixed Brandt adjacency estimate in the linked calculation. Such a choice is possible whenever the accessible component contains at least three old vertices. If desired one can ensure this once by a fixed further old Iwahori depth at a different good prime, with unrestricted unit determinant and growing index; on a projectively neat old set this enlarges the number of vertices above each old vertex while preserving the norm component.

The genuine first-order pairing of the short crossing $E_{-s}S E_s$ on ordinary integral $q$-new cycles of sign $s$ has at least
$$
                              c_U\sqrt q
$$
unit elementary divisors over $O/n$, with $c_U>0$ depending only on the fixed level. More precisely one may take the test cycles in the two specified parallel families, each supported on at most four directed edges. The derivation is the same at both signs. It detects an actual nonzero part of the geometric complementary space, even when the localized original CM summand is split off integrally. It does not assert the same rank after applying an additional fixed good Hecke polynomial or after evaluating on one prescribed toric source and target.

## A pairing on the integral augmented cycles

Write $\mathcal B(y,x)=\sum_{\gamma\in\Delta}\langle y,\gamma x\rangle[\gamma]$ for the unscaled counting pairing on the marked lifts and use its reduction to $R$. Denote diamond inversion by $\iota$, so $\iota X=-X$. Simultaneous reversal satisfies $\mathcal B(Wy,Wx)=\iota\mathcal B(y,x)$. For ordinary integral $q$-new cycles $x_0,y_0$ of sign $s$, choose lifts $x,y$ in the ratio module of that sign, possible using $E_s$. Since $S_0x_0=-x_0$ on the new cycles, $E_{-s}Sx$ has augmentation zero. Define
$$
              K_s(y_0,x_0)=[X]\mathcal B(y,E_{-s}S E_s x).
$$
Changing $y$ by an $X$-multiple has no effect. A change $x\mapsto x+Xz$ preserving sign has $Wz_0=-s z_0$. The resulting first-order pairing, up to the sign from $S X=-XS$, is the ordinary pairing of $y_0$ with $E_s S_0z_0$. It vanishes because $S_0$ is self-adjoint, $S_0y_0=-y_0$ and the two $W$-signs are orthogonal. Thus this is an actual bilinear form on the augmentation cycles. Equivalently for the chosen sign lifts
$$
        \mathcal B(y,E_{-s}Sx)=
                  \tfrac12\big(\mathcal B(y,Sx)-\iota\mathcal B(y,Sx)\big).
                                                                         \tag{1}
$$
In the [non-scalar original localization](../notes/2026-12-13-the-full-integral-torus-ratio-tower-at-non-scalar-split-primes-is-exhausted-by-cm-forms-with-a-fixed-old-packet-for-the-isolated-native-central-value.md), the original marked summand is integrally separated, is adjoint-stable as a full packet, and its augmentation at Iwahori level is old. Both new cycles project to zero in that augmentation. The components of their lifts on this summand therefore lie in $X$ and make zero contribution to (1). This observation only uses the full summand before splitting its two refinements.

## A single four-flag cross ratio in the real graph

At $a$ identify outgoing arrows with $\mathbf P^1(\mathbf F_q)$. Fix two arrows to $c$ with lines $x_0,x_1$, and two to $d$ with lines $y_0,y_1$. Let
$$
 u=(1+sW)(\delta_{x_1}-\delta_{x_0}),\qquad
 v=(1+sW)(\delta_{y_1}-\delta_{y_0}).
$$
Each difference before reversal has both endpoint traces zero, so these are genuine integral cycles of the required sign. Choose arbitrary marks on the four edges and use their $W$-reversals on the opposite edges. Only the common vertex $a$ contributes to $\mathcal B(v,Su)$: the reversed halves have distinct sources $c,d$, and neither has source $a$. Every compact Weyl step between the distinct lines gives one marked edge with multiplicity one. The [joint determinant marking of the compact Weyl step](../notes/2026-12-13-a-nonzero-fixed-oriented-cm-divisor-and-the-distribution-of-its-residual-weyl-marking-on-the-bare-norm-prime-arrows.md) gives
$$
  K_s(v,u)=
       \pm2\operatorname{ind}_n
       \frac{\det(x_1,y_1)\det(x_0,y_0)}
            {\det(x_1,y_0)\det(x_0,y_1)} .                               \tag{2}
$$
All independent initial and terminal mark factors cancel in the four terms, and (1) retains this same first-order coefficient. The overall sign only depends on the uniform marking convention. The second vertex cannot supply an opposite cross ratio because the terminal colors are different.

With $x_0,x_1,y_0$ fixed, the argument of (2) is a nonconstant linear fractional function of $y_1$. Each residue bin therefore has at most $(q-1)/n$ fibers on these remaining flags, up to the single excluded choice. In particular the actual pairings of these sparse integral cycles realize $\gg_U n$ residues, with a unit among them for all sufficiently large $p$.

## Many independent rows

Fix $x_0,y_0$ and take $m$ distinct further $x_i$ in the $c$ color. Use (2) for each $x_i$ against every remaining $y$ in the $d$ color. A nontrivial linear relation of the rows modulo $p$ would make the order-$p$ index of
$$
                  \prod_{i=1}^m
                    \left(\frac{\det(x_i,y)}{\det(x_0,y)}\right)^{b_i}
$$
constant on every $d$-color flag, where $b_i\in\{0,\ldots,p-1\}$ and some $b_i\ne0$. The factors at $y_0$ only change this constant. The displayed rational function is not a $p$th power, as seen at the distinct marked point with that nonzero $b_i$. Each nontrivial order-$p$ character gives a multiplicative sum bounded by $(m+O(1))\sqrt q+O(m+1)$ by the [Weil bound](https://doi.org/10.1073/pnas.34.5.204), uniformly in the exponents. Orthogonality bounds the size of a specified bin by
$$
                         q/p+(m+O(1))\sqrt q+O(m+1).
$$
For all sufficiently large $p$ and $m=\lfloor c_U\sqrt q\rfloor$ with $c_U$ sufficiently small compared to $\delta$, this is less than the $\delta q-1$ available flags. Hence the $m$ rows are independent over $\mathbf F_p$. They have a unit minor of order $m$ over $\mathbf Z/p^b$ and over $O/n$. This proves the asserted rank for the actual complementary tangent. A vanishing of that tangent on the particular original pair would require additional information about those two vectors.
