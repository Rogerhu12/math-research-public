# Archimedean elimination with many cubic frequencies and the integral discriminant product

**Theorem (proved).** Retain the [small-inertia cubic data](R66-cubic-conductor-nonvanishing-and-tate-primes.md), with $D=|\operatorname{disc}K|$ and $M=Df^2$. For $M<p$, every original rational $J=j(E)$ satisfies
$$
              \log^+|J|\ll p^{3/2}\sqrt M\log p .                  \tag{1}
$$
Every **integral** $J$, with no upper restriction on $M$, consequently satisfies
$$
           MD\log^4(2D)\gg p/\log^2 p,\qquad
                    M\gg \sqrt p/\log^3 p .                        \tag{2}
$$
In particular the integral case allows the actual Artin conductor to vary with the prime in the exclusion $M\le p^{1/2-\epsilon}$.

## 1. Retaining many independent coefficients

Let $R=\lfloor\sqrt{(p-1)/M}\rfloor$. Write $s=\dim S_2(\Gamma_0(p))=O(p)$ and choose all normalized eigenforms, counting every embedding. Call a system good if on its simple quotient $A_g$ the entire rationalized Mordell–Weil group over the actual cubic splitting field $L$ comes from $K$. This is a union of rational packets. If its cardinality is $t$, the matrix of the first $R$ coefficients restricted to the good systems has rank $R$ by [integral cubic interpolation](R2119-unimodular-initial-fourier-coefficients-for-the-actual-small-inertia-cubic-period.md). In particular $t\ge R$.

We give a dimension refinement of the pigeonhole argument of [R1947 §3](R1947-short-integral-hecke-operators-and-near-linear-original-height.md). Choose $s$ independent Hecke operators $T_{n_i}$ with $n_i\le(p+1)/6$ by Sturm and the eigenform coefficient matrix. They act on $J_0(p)$ integrally, and their eigenvalues have absolute value at most $p^C$ for absolute $C$. Let $\log H=C_1(p/R)\log p$ with $H$ rounded up and $C_1$ sufficiently large. The integer combinations with coefficients from $0$ through $H$ give at most
$$
                     (C_2 s p^C H)^{s-t}
$$
distinct restrictions to the bad coordinates. Indeed distinct restrictions have sup distance at least one by the algebraic integer norm on a nonzero coordinate and stability of the bad set under conjugation. The coordinates are real. Hence some fibre has strictly more than $(H+1)^{t-R/2}$ elements. A subset of this box in an affine subspace of dimension $u$ has at most $(H+1)^u$ elements by projection onto suitable $u$ coordinates.

Take all differences in that fibre. These integral operators kill the bad systems and together are nonzero on a union $\mathcal G$ of more than $t-R/2$ good systems, by the dimension just proved and independence of the $T_{n_i}$. The union is Galois-stable. On $\mathcal G$ the first $R$ coefficient rows have rank at least $R/2$, since deleting a column lowers rank by at most one. Each difference has operator norm at most $\exp(C_3(p/R)\log p)$ in the Petersson norm and its dual by simultaneous orthogonal diagonalization.

## 2. Actual logarithms and integral periods

Use the orbit $O$ containing the distinguished line at the archimedean Tate cusp, and the divisor $D_O$ of the [finite-place proof](R2119-a-polynomial-denominator-bound-from-all-cubic-cusp-coefficients-at-once.md). Subtract for each line its limiting cusp, forming a degree-zero divisor $Z$ defined over $L$, since both cusps on $X_0(p)$ are rational. That proof shows that each difference operator $V$ of §1 sends $Z$ to a torsion class. To kill torsion uniformly use the product for $\ell=5,7$ of
$$
        Q_\ell(T_\ell),\qquad
                Q_\ell(U)=\prod_{\zeta^6=1}(U-\zeta-\ell/\zeta).
$$
This polynomial has integer coefficients. The Jacobian has good reduction at these primes. The prime-to-$\ell$ torsion injects into reduction, where the residue degree divides six and Frobenius satisfies the Eichler–Shimura relation $T_\ell=F+\ell F^{-1}$ on prime-to-$\ell$ torsion. The polynomial vanishes there by the Laurent polynomial identity modulo $F^6-1$. The product thus kills all torsion over $L$. It is invertible on the complex eigenlines by reality and the bound $|a_\ell|\le2\sqrt\ell$ (the only real candidate roots are $\pm(1+\ell)$). It changes the norm bounds by only an absolute factor. Write $V'$ for the resulting operators.

We record a period estimate in the metric dual to the holomorphic Petersson norm. Every nonzero integral period of $J_0(p)$ has norm $\gg1/p$. Indeed take its integral Poincaré dual on the compact curve, with real harmonic representative $\alpha$. The dual norm on holomorphic differentials of the period is comparable by an absolute factor with the $L^2$ norm of $\alpha$: pair against $\alpha$ and its Hodge star in the holomorphic combination and use Cauchy–Schwarz. Pull back to the cover from $\Gamma_0(p)\cap\Gamma(3)$, of bounded degree over $X_0(p)$. The class remains nonzero by transfer and its norm changes by a bounded factor. Away from the cusps this surface covers the fixed torsion-free surface of $\Gamma(3)$ with degree $O(p)$. Choose fixed piecewise smooth loops based at one point generating the fundamental group of the latter. The graph of their lifts is connected, and a spanning tree gives generators of the covering fundamental group of length $O(p)$ in the lifted compact region by Schreier's construction. They still generate after filling the cusps. On this region the pointwise norm of a harmonic one-form is $O(\|\alpha\|_2)$ by the disc mean-value estimate, since the injectivity radius on the fixed compact region is bounded below and does not decrease in a cover. Some generator has nonzero integral period of the pulled-back form. This proves the estimate.

Take the usual representative in the modular fundamental domain and put $x=\exp(2\pi i z/p)$ at the Tate cusp. We may assume $|x|<1/4$, since otherwise (1) already follows from the ordinary $j$ expansion. The simultaneous paths to the $p$-isogeny points are in the two cusp parameters $\zeta_p^b x$ and $x^p$ as in the finite-place proof. The resulting logarithm $z_O$ of $Z$ has norm $O(p|x|)$. In fact each standard cusp disc in its normalized parameter contains a fixed disc of radius $1/2$ for large $p$, by the usual horoball criterion at infinity and Fricke at zero. The $L^2$ norm of the differential on that disc bounds its coefficients on the half-radius disc by the mean-value inequality. Sum the integrals on the radial paths.

All $V'z_O$ are integral periods. Thus if
$$
                       -\log |x|>C_4(p/R)\log p                   \tag{3}
$$
with a sufficiently large absolute constant, they are all zero by §1 and the lower period bound. In particular the primitive at $Z$ vanishes for every $g\in\mathcal G$ and also for $g|W_p$, since Fricke acts by a sign on each of these eigenforms.

## 3. Several small conjugates at the same physical cusp

For each $n$ write $v_n=(a_n(g))_{g\in\mathcal G}$. Keep the indices $n_j\le R$ where the span of the consecutive rows increases, in increasing order. Their number $k$ is at least $R/2$. At each $n_j$ form the Gram matrix on the first $j$ retained vectors with ordinary real dot product. Its entries are rational algebraic integers by Galois stability, hence integers. Its positive determinant is at least one, and all its entries are $p^{O(1)}$ by the coefficient bound. The last row of the adjugate gives a linear combination $w_j$ of these vectors perpendicular to every earlier row and satisfying
$$
               w_j\cdot v_{n_j}\ge1,\qquad
                      \|w_j\|\le\exp(C_5 R\log p).
$$
In the vanishing primitive for the combination of $g|W_p$ with coefficients $w_j(g)$, the first possible term is
$$
          \frac{w_j\cdot v_{n_j}}{n_j}
              \zeta_p^{b_0 n_j}\sigma_{d_0 n_j}(U)x^{n_j}.
$$
Here $U,b_0,d_0$ are exactly the real cyclotomic sum and the affine parameters of the finite-place calculation, now at the fixed complex cusp. The distinguished line starts at index $p>R$. Deligne's bound $|a_n(g)|\le\tau(n)\sqrt n$ and the explicit two cusp series bound the entire later tail by $\exp(C_6R\log p)|x|^{n_j+1}$, including the distinguished line. Thus
$$
                  |\sigma_{d_0n_j}(U)|\le \exp(C_7 R\log p)|x|
                   \qquad(1\le j\le k).
$$
These are distinct embeddings since the indices are distinct modulo $p$. Every other conjugate has absolute value at most $p$, and $U$ is a nonzero algebraic integer. The product formula gives
$$
                  -\log|x|\ll (R+p/k)\log p\ll (p/R)\log p ,
$$
since $R^2\le p$. The same bound holds if (3) fails. As $\log^+|J|\ll1-p\log|x|$ this proves (1), using $R\gg\sqrt{p/M}$.

For integral $J$ use [R2065 (2)](R2065-periods-for-varying-original-cartan-fields-and-two-division-sign-exclusions.md) to compare $p^2/(\sqrt D\log^2(2D))$ with (1). This proves the first bound in (2) when $M<p$, and the second follows from $D\le M$. When $M\ge p$ both inequalities hold directly. Neither the period argument nor the norm step moved the original complex point to a different marking.
