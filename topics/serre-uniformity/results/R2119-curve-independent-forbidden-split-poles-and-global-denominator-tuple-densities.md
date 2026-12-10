# Curve-independent forbidden split poles and the density of simultaneous denominator primes at every exceptional level

**Proved.** Let $p>37$, let $F=\mathbf Q(\zeta_p)^+$, and put $B=\mathbf Q(\zeta_p)$, $n=(p-1)/2$. The following sets of rational primes depend only on $p$.

* There is an effective positive-density Chebotarev set of primes $q=1\bmod p$ none of which can be a pole of the rational $j$-invariant of **any** original nonsplit-normalizer level $p$.
* There are also two effective positive-density sets of such primes from which one cannot take a prime from each to divide the same original denominator. For the absolute-unit equations used here every member of either set is individually admitted by some abstract global label vector. This last assertion concerns the equations, not existence of any curve.
* More generally there is an effective finite Galois test for ordered $s$-tuples of split-cyclotomic primes. Write $L$ for the number of usable target characters and $d$ for the sum of the dimensions of their source spaces specified below. Independently chosen primes, conditioned on $q_i=1\bmod p$, pass this tuple test with relative density at most
$$
        \min\{1,\ p^d(np^{-L})^s\}.
        \tag{1}
$$
Every collection of such prime divisors of the same original denominator must pass. Unconditionally $L\ge (\log24)p/(4\log p)-O(1)$ and $d\le L+\log_p h^-(B)$. For every sufficiently large $p$, taking $s=O(\log p)$ makes (1) at most $p^{-L}$. If $p\nmid h(F)$, one can take $L=\lfloor (p-3)/4\rfloor$ minus the single endpoint when it occurs and $d=L$; already at $s=2$ the bound is $n^2p^{-L}$.

There is no assumption about the rotation field, full-image equality inside the normalizer, the type of the coefficient prime, the class group of the original torsion field, any pole orders beyond the genuine Tate criterion, or any other factors of the denominator. The Chebotarev densities refer to infinite sets prescribed by finite Galois conditions. They do not refer to the finite pole set of a fixed rational number.

## 1. Absolute values and the exact cusp equation

Use the [uniform absolute-unit character result](R2119-uniform-absolute-unit-characters-without-vandiver-and-the-limit-of-unramified-orientation-probes.md) and the [original full-moduli absolute descent](R2119-all-class-number-four-cartan-quotient-fields-are-excluded-by-global-cyclotomic-units.md). Choose any positive $m\ge2$ primitive modulo $p$. Let $\mathcal J$ consist of the positive even integers $k<(p-1)/2$, omitting $k=(p-3)/2$ when it is even. For $j$ even write
$$
 V_j=F(\{p\},p)_{\omega^{-j}},\qquad
 U_j=\sum_{b=1}^n b^j [\eta_b],\qquad
 \eta_b=(1-\zeta_p^b)(1-\zeta_p^{-b}).
$$
These are the usual $S$-unit/ideal Kummer classes with valuations in $p\mathbf Z$ away from the unique prime over $p$, with additive notation modulo $p$-th powers. The actual absolute value $w_k=[W_{m,k}(E)]$ belongs to $V_k$ for all $k\in\mathcal J$, including when $V_k$ has dimension greater than one. The function multiplies $\psi_m(v)$ over all nonzero $v\in E[p]$, with integer weight on the norm shell $[Q(v)]\in\mathbf F_p^\times/\{\pm1\}$ lifting $Q(v)^k$ and having zero shell sum. It is given by the same fixed identification of the marked Cartan for every $k$.

For a prime $q=1\bmod p$ choose a primitive root of unity $z\in\mu_p(\mathbf F_q)$, and write $\lambda_q(x)=\log_z(\bar x^{(q-1)/p})$ for local units. It extends to the Kummer classes considered here by taking a unit part when the valuation is divisible by $p$. At every true pole there is a single $c\in\mathbf F_p^\times/\{\pm1\}$ such that
$$
           \lambda_q(w_k)=c^k u_k\lambda_q(U_{2k}),
       \qquad u_k=m^{-2k}-m^2\ne0\bmod p
       \quad(k\in\mathcal J).
       \tag{2}
$$
This is the cusp leading-coefficient calculation underlying [H. Zheng, *Rational points on $X_{\rm ns}^+(41)$ and global Kummer localization on $X_{\rm ns}^+(43)$* (2026 preprint), equations (2)–(5)](https://hexagonmath.org/pdf/2612.00570v1), there applied to specific levels. Here is the calculation for every $p$, allowing even $m$ and arbitrary transported norm form.

The curve at the pole is up to a quadratic twist a Tate curve with parameter $T$. Because $\mu_p\subset\mathbf Q_q$, its mod-$p$ Tate representation has image in the unipotent group; intersecting with the prime-to-$p$ normalizer makes this image trivial. More explicitly the original quadratic twist only multiplies matrices by a central sign, so the representation of the Tate curve is also normalizer-valued. Consequently $T=t^p$ for some $t\in\mathbf Q_q$. The reduction of Frobenius on the original marked representation is scalar, so $q$ splits in its rotation field. Use $v=(a,b)$ with multiplicative parameter $z^b t^a,\ 0\le a<p$, lifting $z$ to the local $p$-th root of unity. In these coordinates the transported norm $Q(a,b)$ is an anisotropic binary quadratic form, with $Q(0,b)=c b^2$ for a nonzero $c$. A common change of Weierstrass coordinates or of the Tate normalization cancels in every zero-weight product.

For $ma=ph+s$, $0\le s<p$, the theta expression for $\psi_m$ gives $t$-valuation $a m(m-1)/2-p h(h-1)/2-hs$, independent of $b$. Its total weighted sum over all labels is divisible by $p$, since $\sum_{b\in\mathbf F_p}Q(a,b)^k=0\bmod p$ by $2k<p-1$. Thus the whole power of $t$ is a $p$-th power over $\mathbf Q_q$. All higher terms are principal units there, hence $p$-th powers. For $a>0$, $s>0$, the leading unit is a sign times $z^{b(m(m-1)/2-mh)}$. For each $a$ these phases cancel modulo $p$-th powers because $\sum_b bQ(a,b)^k=0\bmod p$, by $2k+1<p-1$. Signs, including those from even $m$, are $p$-th powers since $p$ is odd. For $a=0$, the pair $\pm b$ contributes $\eta_{mb}/\eta_b^{m^2}$ with weight $c^kb^{2k}$ modulo $p$. Reindex $b$ modulo signs in the numerator. This gives (2) and is independent of the lift of $c$ since $k$ is even. The condition $u_k\ne0$ follows from the choice of primitive $m$ and the omission of the one possible endpoint.

## 2. Independent relations for each possible label

Take
$$
   \mathcal T=\{k\in\mathcal J:\ U_{2k}\ne0\},\qquad L=|\mathcal T|,
   \qquad d=\sum_{k\in\mathcal T}\dim_{\mathbf F_p}V_k .
$$
Any certified subset of $\mathcal T$ may be used instead, changing $L,d$ accordingly. By the local circular-unit calculation in the uniform absolute-unit result, $p\nmid B_{p-1-2k}$ suffices for $U_{2k}\ne0$. The indices $p-1-2k$, although restricted to one residue class modulo four, are all distinct. The bound $p^{i(p)}\mid h^-(B)\le 2p(p/24)^{(p-1)/4}$ for the total number $i(p)$ of irregular indices therefore shows
$$
       L\ge |\mathcal J|-i(p)
       \ge { (p-1)\log24\over4\log p}-O(1).
$$
Moreover for **every** $p>37$, take $k_*=2\lfloor(p-1)/4\rfloor-2$. This is an allowed positive even $k$; $p-1-2k_*$ equals $4$ or $6$, and $B_4=-1/30,\ B_6=1/42$ are $p$-units. Thus $U_{2k_*}\ne0$, and $2k_*>\max\mathcal J$. If $p\nmid h(F)$, the regular representation basis of real circular $S$-units gives all the $U_{2k}\ne0$ and all $\dim V_k=1$, by the real circular-unit index theorem (L. C. Washington, *Introduction to Cyclotomic Fields*, 2nd edition, 1997, Theorem 8.2). Indeed the ratios $\eta_b/\eta_1$ are squares of the real circular units up to sign. They generate the ordinary unit space modulo $p$-th powers when $p\nmid h(F)$, and $\eta_1$ has valuation one at the unique prime above $p$. Thus the $n$ conjugates of $\eta_1$ form a basis modulo powers of the $S$-unit space, proving the assertion on each target.

The exact ideal/units sequence and Dirichlet's theorem give $\dim V_k\le1+\operatorname{rank}_p \mathrm{Cl}(F)_{\omega^{-k}}$ in each nontrivial even weight. Leopoldt's reflection inequality bounds the extra rank by the rank in the odd mirror $\omega^{1+k}$ for the full cyclotomic field. These odd components are distinct over the selected indices, so their total rank is at most $\log_p h^-(B)$, proving the stated bound on $d$.

Embed the Kummer spaces into $B^\times/B^{\times p}$; restriction is injective by norm since $[B:F]=2$. Let $A$ be the sum of the spaces $V_k$ for $k\in\mathcal T$ and the lines $\mathbf F_p U_{2k}$ for those $k$. This space depends only on $p$, is stable under $\operatorname{Gal}(B/\mathbf Q)$, and is effectively obtainable by ideal class and $S$-unit computations in $F$. Set $L_p=B(A^{1/p})$. Kummer theory identifies $\operatorname{Gal}(L_p/B)$ with all linear functionals on $A$ valued in $\mu_p$. The extension is Galois over $\mathbf Q$ and unramified at split-cyclotomic primes, since all the classes have valuations divisible by $p$ away from $p$.

Fix an arbitrary selection $w_k\in V_k$, whether or not it comes from a curve, and a cusp parameter $c$. The $L$ class relations $w_k-c^k u_kU_{2k}$ are independent. In a nonzero relation take the largest index $k$ with nonzero coefficient: its target weight $-2k$ occurs at no other target, nor at a source of index at most $k$. All these indices are strictly between 0 and $p-1$, so there is no wraparound of characters. The target is nonzero with nonzero coefficient, which is impossible. Thus the Frobenius functionals satisfying (2) for this $c$ have relative proportion $p^{-L}$. Taking the union over $n$ possible $c$'s gives proportion at most $np^{-L}$. The union is conjugation-stable: changing the prime over $q$ by $\sigma_a$ rescales evaluation on weight $-j$ by a common factor times $a^j$, absorbed by changing $c$ across all rows. Chebotarev gives the claimed relative rational-prime density, uniformly for every fixed choice of labels. In particular this density is $\ll p^{O(1)}24^{-p/4}$ as $p$ grows. As a bound on $s$ independent primes use the Cartesian product density, then sum over the $p^d$ possible global labels; this gives (1). Since $d\le L+(p-1)/4+O(1)$, choosing $s\ge(d+L)/(L-\log_p n)$ for sufficiently large $p$ proves the stated $O(\log p)$ bound.

## 3. Individual forbidden primes and a pair of individually permitted sets

In $L_p/B$ require the Frobenius functional to be zero on the entire $V_{k_*}$ but nonzero on $U_{2k_*}$. Its existence follows because these have different character weights, and zero versus nonzero is stable under conjugation. In fact the relative proportion is exactly
$$
                  p^{-\dim V_{k_*}}(1-1/p)>0.
$$
Equation (2) fails for every possible original label at this one index. This prime set is independent of the curve and $K$; a curve whose denominator has such a factor is excluded at $p$. It works also if all other poles are inert, nonexistent, or of arbitrary size and depth.

For the paired assertion, enlarge $A$ to include all $V_k,\ k\in\mathcal J$, and all their target lines, including zeros. On the direct sum of the source spaces choose a functional $\ell$ with nonzero restriction to *every* $V_k$, possible since each contains the one-dimensional ordinary unit weight by Dirichlet's theorem. Since $2k_*>\max\mathcal J$ and $U_{2k_*}\ne0$, extend $\ell$ in two ways with respective values zero and nonzero on $U_{2k_*}$. Choose arbitrary values on the other complement directions. Take the two positive-density rational prime sets corresponding to their conjugacy classes over the identity of $B/\mathbf Q$. For either functional alone and any fixed $c$, every equation (2) is solvable by some $w_k\in V_k$, because each source restriction is surjective and the $w_k$'s can be chosen independently in this abstract test. But if an original curve has a prime from the first set as a pole, its $w_{k_*}$ belongs to $\ker(\ell|_{V_{k_*}})$. This kernel is fixed under all conjugations since $V_{k_*}$ is isotypic. A pole in the second set requires its evaluation to be nonzero on that same source, a contradiction, regardless of the two choices of cusp parameter. This proves the assertions about genuine denominator divisibility.

## Scope relative to the earlier splitting conditions

[The full cyclotomic-unit splitting theorem](R2119-the-full-cyclotomic-unit-splitting-condition-at-the-original-cartan-depth.md) and [the vanishing of interior moments](R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles.md) concern a full residual normalizer, a specified nonquadratic own-prime type and absence of a $p$-class in the full original division field. They make a larger collection of moments vanish, also at higher precision; the exact geometric valuation formulas there have no class-number assumption. The present obstruction uses the global **absolute** curve values in the separate field $F$, keeps their possibly nonzero eigenvectors in (2), and requires none of those original hypotheses. It concerns split poles only; it supplies no contradiction for every rational invariant or every possible denominator.
