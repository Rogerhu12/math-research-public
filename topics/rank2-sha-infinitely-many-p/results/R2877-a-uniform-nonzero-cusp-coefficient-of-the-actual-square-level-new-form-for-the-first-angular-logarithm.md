# R2877 — A uniform nonzero cusp coefficient of the actual square-level new form for the first angular logarithm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-uniform-nonzero-cusp-coefficient-of-the-actual-square-level-new-form-for-the-first-angular-logarithm.md)。以下保留全部证明正文。

# A uniform nonzero cusp coefficient of the actual square-level new form for the first angular logarithm

Use [the complete first-angle fiber](../notes/2026-12-13-the-complete-first-angle-fiber-has-a-weight-two-realization-entirely-new-at-the-square-of-that-conductor.md) with $\alpha=1$. Fix the original old Artin and Eisenstein tests once and for all. Let $q$ be good split with the full one-prime Artin list not identically zero in characteristic zero. This holds, in particular, for every [retained short conductor](../notes/2026-12-13-the-exact-tame-slopes-of-the-single-old-artin-cm-label-after-one-sided-gaussian-transfer-and-a-pole-at-only-one-conductor-place.md). Take any sufficiently large $p\mid q-1$, either splitting type, and any order-$p$ index $\ell:\mathbf F_q^\times\to\mathbf F_p$. For a log modulo $p^a\mid q-1$ one can use its reduction. Use an odd centered integral lift $w$ of the logarithm on $D_q$.

The weight-two form giving the **whole** identity-slope fiber is nonzero modulo $p$ on the component of the marked old source. It is the reduction of an integral-at-$p$ form new at $q^2$. At some cusp its first nonzero term has positive exponent at most a fixed constant in the full-level cusp parameter of width $Nq$, for a fixed old $N$. Its translates under the local $\mathrm{SL}_2(\mathbf F_q)$ on full level span at least $(q-1)/2$ dimensions over the algebraic residue field. Neither assertion requires the old first angular coefficient to be nonzero. The constants and exclusions are independent of $q$.

## Combining the old sections before reduction

Pull all the old maps to a common old full level $N$, enlarging it by fixed factors as necessary. Write $G$ for the sum of the old Artin sections on that source with their fixed coefficients and differential normalizations. Write $E$ for the sum of the Eisenstein sections, including the three maps given by the real CM identification and $u\in\mu_6/\{\pm1\}$. In the latter sum the differential constants are the ones comparing to the original marked differential on the second base. Both sections are fixed and $G$ is cuspidal. This combines the summands of the previous calculation: the first side is independent of the choice of $u$ and the second side merely relabels the $q$ lines by the fixed unit ratios at the CM point. On the variable source each map is the old degeneracy map with the corresponding fixed kernel and level marking. The $q$ quotients commute with all of them. Thus, suppressing a common fixed clearing, the form on the full $q$ marking is
$$
               F=\frac1q\sum_{x,y\in\mathbf F_q^\times}
                               w([y/x])\, G_x E_y ,                       \tag{1}
$$
where the subscripts mean the quotient lines with old level transported and differential pulling back to the source one. In these coordinates the two deleted axes are $0,\infty$. Its evaluation is $3W$ and evaluation after $T_r-h_r$ is the complete identity fiber in (2) there. The two traces vanish integrally as proved there.

On the old component reached by these $q$ quotients the two sections are linearly independent in characteristic zero. Indeed the sum over descending lines at the marked point for $G$ is zero, whereas for $E$ it is three times the nonzero old Eisenstein sum with the common $q$ normalization removed. This uses [the deletion calculation](../notes/2026-12-13-one-integral-additive-trace-of-a-single-old-cm-artin-value-detects-the-entire-usual-primary-at-arbitrary-angular-depth.md) and $2-a_q(C)/q\ne0$. The $G$ section itself cannot vanish identically there by the hypothesis on the Artin list. These statements apply to every possible target component that occurs under the hypothesis.

At a cusp of the latter component denote the Fourier coefficients in width $N$ by $(g_n,e_n)$, with $g_0=0$. Among the strictly positive indices there are two independent coefficient pairs. Otherwise some nonzero combination would have constant Fourier series. A constant holomorphic function on the upper half-plane cannot transform with weight one under a principal congruence group unless zero, and the analytic identity theorem would contradict independence. Let $a$ be the first nonzero pair and $b>a$ the first pair independent of that pair. We will use a fixed cusp for each old possibility. There are only finitely many old component and marking choices, so $a,b$ are bounded independently of $q$ and all these nonzero determinants survive away from finitely many study places. Similarly the first positive nonzero $g_n$ survives. All Fourier coefficients are integral away from fixed primes by the old integral models. Take $q$ larger than all the required index sums.

## The leading coefficient at two sorts of cusps

Use a full-level cusp above an old cusp on the source. Write $U$ for its parameter of width $Nq$. In Tate coordinates the canonical line is infinity and the other lines are indexed by $x\in\mathbf F_q$. For finite $x$ the two expansions are
$$
                   \sum_{n\ge0} g_n \zeta^{nx} U^n,\qquad
                   \sum_{n\ge0} e_n \zeta^{nx} U^n                         \tag{2}
$$
for a primitive $q$-th root $\zeta$, allowing a common choice of phase in the old coefficients. Indeed the finite Tate kernels are generated by a $q$-th root of the Tate parameter times a $q$-th root of unity. The quotient changes that parameter to the indicated root and pulls back the multiplicative differential identically. In the lattice formula choose the translation in $(\tau+j)/q$ with $j\equiv0\bmod N$ and the desired residue modulo $q$. This makes the transported old marking constant for all these lines, depending only on the old data and $q\bmod N$. For the canonical quotient the parameter changes by the $q$-th power and the differential normalization is a power of $q$, invertible at $p$. Its positive exponents are multiples of $q^2$ in $U$. We use only its possible constant term. Changing the ordered axes is allowed by $\mathrm{SL}_2(\mathbf F_q)$ at fixed old level: one may scale the vector representatives to obtain the required determinant. Equivalently vary the cusp above the same old cusp.

For a chosen ordered pair of axes let $A$ denote the list which is one off the two axes and zero on them. Let $B$ be the index of the ratio coordinate away from them, extended by zero on the two axes. Modulo $p$, $qF$ is the determinant
$$
             \Big(\sum A_xG_x\Big)\Big(\sum B_yE_y\Big)
              -\Big(\sum B_xG_x\Big)\Big(\sum A_yE_y\Big).                 \tag{3}
$$
A common rescaling of the ratio coordinate adds a multiple of $A$ to $B$, so has no effect. All computations below take place in the algebraic residue field. Put
$$
                        L=\sum_{x\ne0}\ell(x)\zeta^x .
$$
With axes $0,\infty$ the Fourier multipliers of $A,B$ on a positive index $n<q$ are $-1,L+\ell(n)$ respectively, by substitution. Both constant multipliers vanish since $p\mid q-1$ and $\sum\ell=0$. In the coefficient at $a+b$ all earlier pairs of vectors give zero determinants. Apart from a common sign the result is
$$
                    (g_a e_b-g_b e_a)\big(\ell(a)-\ell(b)\big).            \tag{4}
$$
This suffices unless $\ell(a)=\ell(b)$.

Now put the two axes at $0,d$ with $d\in\mathbf F_q^\times$ and take the coordinate $x/(x-d)$. The canonical line is included with $B_\infty=0$. At indices $0<n<q$ the multipliers become, with $z=\zeta^d$,
$$
                    A_n'=-(1+z^n),\qquad
                    B_n'=(1-z^n)(L+\ell(n)+\ell(d)).                     \tag{5}
$$
To verify the second formula first transform $\ell(x)-\ell(x-d)$ extending $\ell(0)$ by zero. One must then erase the values at $0,d$, adding $(1-z^n)\ell(d)$ since $\ell(-1)=0$. The $B$ sum of the constant Eisenstein terms is zero by the same calculation at frequency zero, or by bijection of the ratio coordinates. The $A$ sum of those terms is independent of $d$.

If the latter sum is nonzero, let $c$ be the first positive index with $g_c\ne0$. The coefficient at $c$ in (3) is minus that constant times $g_c B_c'$. It is nonzero for all $d$ except possibly one index class, since $z^c\ne1$ and $\ell$ is onto. If the constant is zero, use $a+b$ again. Under the outstanding equality $\ell(a)=\ell(b)$, the determinant of the two multiplier columns in (5) is, up to sign,
$$
                         2(z^a-z^b)(L+\ell(a)+\ell(d)).
$$
Again at most one index class must be avoided. This proves the uniform bound without a hypothesis on the power residue of any fixed rational number. It also proves primitivity at $p$ for the same form when the log is lifted from any higher odd $p$-power order.

Finally, translation by $N$ at this cusp generates the order-$q$ unipotent on the full $q$ marking and acts on $U$ by a primitive $q$-th root. The nonzero coefficient of positive index below $q$ yields a nontrivial character in the span of the translates, by the idempotent for this cyclic group of order prime to $p$. Diagonal determinant-one elements carry that character through an orbit of size $(q-1)/2$. The corresponding nonzero eigenspaces are independent. This proves the dimension assertion.

The argument concerns the actual sum of the fixed old sections before evaluation, including the Eisenstein constant term. The remaining evaluation at the specific CM source can annihilate a nonzero form modulo $p$. Primitivity at a cusp alone supplies no implication that $W$ is a unit.
