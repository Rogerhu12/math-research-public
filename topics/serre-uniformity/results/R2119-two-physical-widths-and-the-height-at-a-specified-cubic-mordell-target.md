# The two physical widths and the height at a specified cubic Mordell target

**Status.** Proved for the specified original rank-zero targets; the unconditional-on-rank subcase and its older coverage are distinguished in §4. These bounds do not complete absolute uniformity.

Suppose $E/\mathbf Q$ is non-CM, $J=j(E)$ and $p>37$, $p\equiv2\bmod3$, is an actual nonsplit-normalizer prime. Use the two true width entries and their four rational Mordell targets in [the four-target theorem](R2119-four-rational-mordell-targets-from-the-two-characters-of-the-original-cartan.md), equation (1). The parity index $i=0$ denotes the original Cartan-invariant target, and $i=1$ denotes its determinant-character target. Choose $h=1$ or $2$ distinct widths at which the targets of the **same** index $i$ have rational rank zero. Two distinct widths exist precisely in the $p\equiv2,5\bmod9$ rows, when they are $3p$ and $6p$. The two entries of equal width in the $p\equiv8\bmod9$ table cannot be counted twice in this statement.

Put $n=(p-1)/2$, $k=(p+1)/6$, $D_J=\operatorname{den}(J)$ and $Y=D_J^{1/p}$. The original Tate condition at every pole proves that $Y$ is an integer. In the notation of the [fixed Pries–Ulmer coordinates](../notes/2026-12-09-exact-pries-ulmer-coordinates-for-the-two-fixed-cartan-rows.md), write $G=E_1-E_2$, $W_0(a)=|G(a)|$ and $W_1(a)=|B(a)|$ at complex embeddings. The two absolute squares are precisely $T_0(a)=3W_0(a)^2$, $T_1(a)=W_1(a)^2$. Define
$$
 \lambda_0=k/2,\quad\lambda_1=k,\qquad
 M_i=p^{-\lambda_i}\prod_{a\in\mathbf F_p^\times/\{\pm1\}}W_i(a).
 \tag{1}
$$
These are the positive rational integers prime to $p$ denoted $M_G,M_B$ respectively in [the two-row product bound](R2119-an-external-prime-product-bound-for-the-two-fixed-cubic-cartan-rows.md). The normalization is valid also for odd $k$: $G/(\xi-\xi^{-1})^{k\bmod2}$ is a real cyclotomic integer, and the product of the removed absolute values is $\sqrt p$ if $k$ is odd.

For each chosen index and its $h$ rank-zero widths, one has
$$
 \boxed{Y^h\mid M_i,\qquad
 h(J)\le
 \begin{cases}
 \dfrac{p^2\log p}{6h}+O(p^2), & i=0,\\[3pt]
 \dfrac{p^2\log p}{12h}+O(p^2), & i=1 .
 \end{cases}}                                                   \tag{2}
$$
The constants are effective and absolute. Both finite and infinite parts use the original $J$, including integral $J$. If both parities have rank zero at each of the same $h$ distinct widths, then $Y^h$ divides the **same-place** external ideal norm $J_{\rm rows}$ from the two-row product bound, a divisor of $\gcd(M_0,M_1)$.

For a nonintegral $J$, let $N$ be any product of actually attained normalizer prime powers that includes the prime $p$ (and may include a higher attained power of $p$). Then
$$
 {N\over p}<
 \begin{cases}
 (p-1)/(6h),&i=0,\\
 (p-1)/(12h),&i=1 .
 \end{cases}                                                     \tag{3}
$$
If every pole order is divisible by $bN$, where $b$ is a fixed positive integer, divide both right sides by $b$.

## 1. The two index-one frequencies on a common Tate marking

Fix one place of an original pole. Work on a common full $6p$ marking and forget the level two marking for the width-$3p$ entry. Choose compatible primitive roots and Tate parameters, so that the parameter of width $3p$ is the square of that of width $6p$. These choices are also possible at the same complex cusp. The same $p$-torsion basis, upper unipotent $U_p$, physical Cartan $C$, and primitive $\xi=\zeta_p$ are used for both widths.

For $d=3,6$, the lift of $u(1)\in U_p$ acting trivially on the small marking is translation by $d t$ with $dt\equiv1\bmod p$. It acts on the first term of width $dp$ by $\zeta_{dp}^{dt}=\xi^{d^{-1}}$. Thus the original Chinese-remainder frequency is $a_d=d^{-1}\bmod p$ in this frame, up to simultaneously reversing the action convention. In particular
$$
                             a_3=2a_6\pmod p .                  \tag{4}
$$
Equivalently, on the common width-$6p$ parameter the two leading exponents are respectively $2$ and $1$. The initial split differential at each width has its own first coefficient normalized to one, as in the rational Mordell target proof. The two assertions concern its $p$ frequency and do not change the chosen small-place projector.

The unmoved Cartan might differ from a standard explicit torus. The factorization $\mathrm{PGL}_2(\mathbf F_p)=\mathcal B C_{\rm std}$ for the cusp Borel $\mathcal B$ lets one affine coordinate change conjugate this **one** Cartan to $C_{\rm std}$ while normalizing its upper unipotent. It scales both frequencies by the same nonzero scalar. The two widths have the same finite character at $p$: there is only one cuspidal isomorphism class for the reciprocal primitive cubic character pair, and the determinant twist at index $1$ is the same at both widths. Therefore $p(p+1)\operatorname{tr}(e_{a_d}e_{C,i})$ at the two widths consists of the same cyclotomic trace function at $a,2a$. This uses its character formula and is independent of choices of intertwiners between the two modular realizations. Since $p>3$, these are distinct frequencies modulo sign. No relationship between the rational ranks at the two widths is presumed.

## 2. Divisibility at the true poles

At a true pole $q$ put $u=-v_q(J)/p$. The [squared-divisibility theorem](R2119-squared-divisibility-of-the-common-mordell-trace-norm-at-every-original-pole.md), §1, and its application to the determinant twist in the four-target theorem give
$$
                          v_q(T_i(a_d))\ge 2u
$$
in the actual Tate coefficient embedding, for each of the specified rank-zero targets. These are the conclusions of the original local integral estimates including all marking translates. In both widths the embedding is the one chosen on the common marking; restricting it to either quotient gives the indicated Tate evaluation. Since $q\nmid 3p$, these inequalities say $v_q(B(a_d))\ge u$ for $i=1$, or $v_q(G(a_d))\ge u$ for $i=0$. In the latter case dividing by $\xi-\xi^{-1}$ when necessary costs no $q$-adic unit. The denominator in (1) involves only $p$.

All original pole primes split completely in $F=\mathbf Q(\xi)^+$ since $q\equiv\pm1\bmod p$. For each fixed $q$ the $h$ distinct sign-paired frequencies in §1 therefore visit $h$ distinct primes of $F$ for one fixed algebraic integer in (1). Indeed the decomposition group in $F$ is trivial. Changing the common affine frame permutes these primes together. Each supplies a valuation at least $u$. Summing them and then multiplying over the distinct rational poles gives $Y^h\mid M_i$. When both parities have rank zero at each of these widths, both inequalities hold at each of the same $h$ primes. Taking the minimum of the two valuations prime by prime gives $Y^h\mid J_{\rm rows}$.

The size bounds from Parseval give $M_1<\sqrt{\mathrm e}\,p^{(p-5)/12}<p^{(p-1)/12}$ and $M_0<\sqrt{\mathrm e}\,3^{-(p-1)/4}p^{(p-2)/6}<p^{(p-1)/6}$ for $p>37$. At any chosen pole, $q\ge2p-1>p$ and the simultaneously attained $N$ divides the pole order. Hence $M_i\ge q^{hN/p}>p^{hN/p}$. With $bN$ in place of $N$ if applicable, this proves (3).

## 3. Removing the actual complex conjugates from the same norm

At the common complex cusp the [quarter-leading full-height theorem](R2119-the-quarter-leading-height-bound-for-a-specified-rank-zero-mordell-target.md), §3, and its determinant-character extension give the following alternative. If at least one selected width-$dp$ parameter $X_d$ satisfies $|X_d|\ge\exp(-C p)$, then $\log^+|J|=O(p^2)$. Otherwise for each of the $h$ selected widths the individual torsion integrals vanish in the deep cusp and
$$
 \log^+|J|\le-\tfrac p2\log T_i(a_d)+O(p\log p)
            =-p\log W_i(a_d)+O(p\log p).
 \tag{5}
$$
The constants are uniform since $d\le6$. The parameters may be chosen compatibly at this single cusp, with $X_3=X_6^2$. Formula (4) once again supplies $h$ distinct sign-paired conjugates in the deep alternative.

Write $S_0=p(p+1)/6$, $S_1=p(p+1)/2$. Parseval gives $\sum_{a/\pm}W_i(a)^2=S_i$. The shallow alternative follows from the finite divisibility and the Parseval bound for $M_i$. In the deep alternative, average (5) over the $h$ widths and add $\log D_J\le(p/h)\log M_i$. Use (1) and AM–GM on precisely the $n-h$ other conjugates. This gives
$$
 h(J)\le {p\over h}
 \left({n-h\over2}\log{S_i\over n-h}-\lambda_i\log p\right)
    +O(p\log p).                                                 \tag{6}
$$
For the shallow alternative use $n$ in place of $n-h$ inside the parentheses and add $O(p^2)$. Since $n/2-\lambda_1=(p-5)/12$ and $n/2-\lambda_0=(p-2)/6$, both alternatives give exactly (2).

## 4. An application with no rational-rank hypothesis to check

Use the original class in the four-target theorem (3): $p\equiv5\bmod12$, $p\equiv2$ or $5\bmod9$, and $[J]_3=[2p^j]_3$ with $j=2$ or $1$ respectively. Its width-$3p$ determinant-character target is $A_1^{(p)}$ and was proved to have rational rank zero by two-isogeny descent. Thus (2) applies with $i=1,h=1$ for every actual input in this class, with arbitrary rotation and two-division fields. At a nonintegral $J$ all pole orders are multiples of $3N$, giving $N<p(p-1)/36$. The former corresponding result was $N<p(p-1)/12$.

For nonintegral $J$, the former product bound already implied $r<(p-1)/12$ for any second prime. The new product bound now gives $r<(p-1)/36$. The additional interval excluded by this comparison is $[(p-1)/36,(p-1)/12)$.

For integral $J$ the denominator gives no such restriction. Put $v=v_pJ$; the actual coefficient-prime theorem gives $v\ge4$ and $v\equiv j\bmod3$. At the first attained layer its exact contact is
$$
             \varepsilon_p=(v-3)/3+p/(p^2-1).
$$
For any second attained prime $r$, use just this one contact on the full original graph of level $pr$. The [sharp coefficient-prime contact theorem](R2119-sharp-coefficient-prime-contacts-at-every-original-cartan-depth.md), (1), (3), gives $G=pr/(4\sqrt2)+O(1)$ and
$$
 h(J)\ge \frac{v-3}{2\sqrt2}\,pr\log p\,(1+O((pr)^{-1}))
                           -O(\log(pr+h(J)+20)).
$$
Its coarse bound (4), together with (2), first gives $r=O(p)$; the constants here are absolute and do not require $v$ to be fixed. Consequently the old quarter-leading bound and the new bound (2) give, respectively,
$$
 \frac rp\le
 \frac{1+O(1/\log p)}{\sqrt2(v-3)}
 \quad\hbox{and}\quad
 \frac rp\le
 \frac{1+O(1/\log p)}{3\sqrt2(v-3)}.                         \tag{7}
$$
Using only $v-3\ge j$ yields the less precise constants $1/(j\sqrt2)$ and $1/(3j\sqrt2)$. In particular $j=2$ already had the old constant $1/(2\sqrt2)$; its new constant is $1/(6\sqrt2)$. Larger actual $v$ had correspondingly smaller old windows and must not be counted anew.

There is a stronger old baseline when $K_r=K_p$. At one place above $p$ choose the two order-three Cartan roots used by the actual contact. Every Galois conjugate in the two original Cartans either fixes both roots or inverts both, because the two quotient characters are equal. Thus this one fixed inverse pair covers every place above this rational $p$. The fixed-minor proof in §7 of the sharp contact theorem can use just its one determinant for this single contact, rather than sum over both possible inverse pairs. This removes the factor two on the right of its (3), without claiming that contacts at other rational primes use this pair. It doubles the displayed lower height bound. Accordingly in this case (7) improves, on both sides of the comparison, to
$$
 \frac rp\le
 \frac{1+O(1/\log p)}{2\sqrt2(v-3)}
 \quad\hbox{and}\quad
 \frac rp\le
 \frac{1+O(1/\log p)}{6\sqrt2(v-3)}.                         \tag{8}
$$
By [R1927, (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md), equality of the two fields is automatic if $r\equiv1\bmod4$; the original cubic contact already forces $r\equiv2\bmod3$. In particular the $r\equiv5\bmod12$ subcase uses (8). This is a comparison of inequalities on the same inputs, not a claim that actual exceptional curves occur in any of the intervening intervals.

The unrefined contact inequality (4) at the product $N$ of all actually attained large-prime powers also gives
$$
        \frac{N}{2^{\omega(N)-1}}\le
                         (1/(6\sqrt2)+o(1))p^2 .
$$
If the original $K_p=\mathbf Q(\sqrt{-3})$, [R2040](R2040-effective-cubic-support-bounds-for-every-original-eisenstein-quotient.md) already makes this entire specified cube-class subcase effectively absolutely bounded: its cubic support is $A=p$ and its estimate gives $p^2\ll p\log^5(3p)$. That old exclusion is not new coverage of the present height improvement.

These statements apply to the specified original targets and do not assume that ranks vanish at both widths unless the two-width conclusion is used. The example in this section uses only one width. The changing quadratic fields with an unbounded isolated first-layer prime remain outside this exclusion.
