# R3197 — Simultaneous differential independence of all Cartier iterates at all split primes, before and after either Euler deletion

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-simultaneous-differential-independence-of-all-cartier-iterates-at-all-split-primes-before-and-after-either-euler-deletion.md)。以下保留全部证明正文。

# Simultaneous differential independence of all Cartier iterates at all split primes, before and after either Euler deletion

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $G(z)=\sum_{m>0}a_m z^m$ the same marked primitive elliptic function, and for each $h\ge1$ put
$$
 Y_h(z)=\sum_{m>0}\frac{a_m}{(2^m-1)^h}z^m .
$$
Use all sufficiently large rational split primes $p$ and $e=p-1$. For $\lambda=0,\pi,\bar\pi$, where the last two are the original CM generators at the two marks above $p$, put
$$
 B_{p,h,\lambda}(X)=
  \sum_{n\ge1} p^{n-1}\frac{a_{en}}{(2^{en}-1)^h}
                            (1-\lambda^{en+1}/p)X^n,\qquad
 \mathcal C_p\sum b_n X^n=\sum b_{pn}X^n .
$$
Then the whole family
$$
       \left\{\mathcal C_p^r B_{p,h,\lambda}:
                    p,\ r\ge0,\ h\ge1,\ \lambda=0,\pi,\bar\pi\right\}       \tag{1}
$$
is differentially algebraically independent over $\mathbf C(X)$ in any complex embedding. The assertion also holds formally over $\mathbf C_l(X)$ at any fixed prime $l$ and under any fixed embedding of $K$ there. Thus even the deletion error which is exponentially small in $p^r$ in the [local expansion](../notes/2026-12-13-exact-cartier-expansion-of-the-genuine-fourth-inverse-and-the-common-degree-p-residual-field-of-all-its-possible-leading-terms.md) supplies a new independent function at every step. We prove the simultaneous assertion, allowing in particular coincidences of $(p-1)p^r$ between different study primes.

## Polynomial arguments of the elliptic functions

Use a new variable $x$ and put $\delta=x\,d/dx$, $\sigma x=2x$. Let $L$ be generated over $\mathbf C(x)$ by rational functions of the points
$$
                    P(c,D)=\exp_A(c x^D),\qquad c\in\mathbf C,\quad
                              D\in\mathbf Z_{>0}.
$$
We work in complex Laurent series at zero. Both $\sigma$ and $\sigma^{-1}$ preserve $L$ and so does $\delta$ by invariant differentiation. If for each $D$ we take a finite list of $K$-linearly independent $c$, the resulting points on the product of copies of $A$ are generic over $\mathbf C(x)$.

Here is a proof. On the complex torus with lattice $\Omega\mathcal O_K$ each character is given by the exponential of $2\pi i$ times a real linear form $\operatorname{Re}(b z/\Omega)$ with $b$ in the trace-dual lattice up to a factor two, hence in $K$. For a nontrivial character of the product, at the largest active degree $D$ the complex coefficient $\sum b_i c_i$ is nonzero. Choose one ray $x=t\exp(i\theta)$, $t>0$, avoiding the countably many angles making the leading real coefficient zero for some character. Along it every such character has average tending to zero on $[0,T]$ as $T\to\infty$, by integration by parts past the real critical points of a nonconstant polynomial phase. Trigonometric polynomial approximation on the torus gives equidistribution. A putative relation over $\mathbf C(x)$, after clearing denominators, is a polynomial in $x$ with rational functions of the product as coefficients. Approach a point away from poles and the zero set of its nonzero leading coefficient along a sequence with $t\to\infty$ and divide by the leading power of $x$. This is impossible.

Consequently every finite expression in $L$ can be calculated on a finite product of independent elliptic factors and an independent $x$. Choose a $K$-basis in each degree and divide it by a common nonzero integer to clear the denominators of all arguments there. On that product $\sigma$ is simultaneous multiplication by $2^D$ on factors of degree $D$, together with $x\mapsto2x$.

## An obstruction on one line of arguments

Take a finite list of pairs $(D,b)$, $b\ne0$. Within each degree suppose that whenever $b'/b\in K^\times$ for two distinct entries, this quotient is a unit at the inert prime $(2)$ and does not belong to $\mu_6$. Then the functions
$$
                     \delta^j Y_h(bx^D),\qquad j\ge0,\quad h\ge1,          \tag{2}
$$
for the entire list are algebraically independent over $L$.

First consider $h=1$. The translation terms $\sigma y-y$ for these variables are
$$
                    \sum_{i=0}^{D-1}\delta^j G(2^i b x^D).               \tag{3}
$$
Suppose a nonzero constant linear combination of (3) equals $(\sigma-1)V$ for $V\in L$. Fix an active degree $D$ and one active line $K b_0$ there. Choose the first basis argument in that degree to be $u=b_0/N$ for a suitable positive integer $N$, and clear all other denominators as above. Write $P=P(u,D)$, and write $b=\beta u$ on this line, so $\beta\in\mathcal O_K\setminus\{0\}$. All active $\beta$ on this line have the same valuation at two and distinct ideals.

Choose $j$ largest among active derivatives on this line. Expand in the independent $x$ at zero over the rational function field of the product and take the coefficient of $x^{Dj}$. Next record the order $j+1$ principal coefficients in the $P$ coordinate at constant torsion points, using the invariant additive uniformizer. Keep the other coordinates generic. All arguments outside the line are nonconstant maps in the other factors on each such divisor, so contribute no pole there. Smaller derivatives on the line cannot contribute. The selected part is precisely the principal vector from
$$
        \sum_b c_b D^j b^j \sum_{i=0}^{D-1}
            2^{ij}\rho_{2^i\beta}\partial^j G,\qquad c_b\in\mathbf C,     \tag{4}
$$
where $\partial=d/dz$ and $\rho_\alpha$ denotes pullback by $[\alpha]$. At least one $c_b$ is nonzero. The right side comes from $((2^{Dj}\rho_{2^D})\sigma_{\rm rest}-1)V_{Dj}$, where $\sigma_{\rm rest}$ multiplies the other factors by their respective powers of two. Taking the constant Laurent coefficient at zero in each of the other coordinates in a fixed iterated order commutes with their diagonal scalings, by using additive parameters. These coefficient operations are applied to the finite vector after taking principal coefficients in $P$. A vertical pole pulls back to vertical poles under the finite surjections on the other factors, and the generic regular terms stay regular. Consequently the right side yields a vector in the image of $2^{Dj}\rho_{2^D}-1$ on finite principal vectors with constant coefficients.

Use the [principal coefficient projection](../notes/2026-12-13-differential-independence-of-all-mixed-prime-inverses-and-the-precise-local-pole-filtration-of-the-original-source.md) of order $j+1$. To recall the argument, averaging under the profinite CM units against the old primitive character leaves one vector dimension per exact annihilator divisible by $(90)$ and zero otherwise. The pullbacks of the vector of $\partial^jG$ by one generator for each integral ideal form a basis by their nonzero distinct top annihilators, with other terms at proper divisors. Pullback by a unit multiplies by its $-j$th power. Thus the projected space identifies with the polynomial module in the prime pullbacks, with $X_2$ corresponding to multiplication by two. The vector from the right side is divisible by $2^{Dj}X_2^D-1$. In (4) specialize $X_2=2^{-j}$. The geometric sum becomes $D$, all surviving monomials in the remaining primes are distinct, and at least one coefficient is nonzero. This contradiction proves the additive obstruction.

For clarity, $\sigma$ on $\mathbf C((x))$ has only constant invariants, and no nonzero constant is a difference, by Laurent coefficients. For variables $y$ with $\sigma y=y+g$ and $g$ over a stable field containing $\mathbf C$, algebraic dependence forces a nontrivial constant linear combination of the $g$ to be a difference there. Indeed normalize a polynomial relation of least leading monomial in graded lexicographic order. Transform the coefficients by $\sigma$ and substitute the translations. Minimality gives equality of the polynomials. The top homogeneous part is constant in its coefficients, and comparing the next degree gives the assertion from a nonzero partial derivative of the top part. This proves independence at $h=1$.

At depth $h>1$ the translation of $\delta^jY_h(bx^D)$ is $D$ times the depth $h-1$ variable with the same indices plus terms of lower depth over $L$. This follows by expanding $(1+(\rho_2-1))^D$ on the uncomposed germ and using $(\rho_2-1)Y_h=Y_{h-1}$, $Y_0=G$. Terms past depth zero are in $L$ after composition. On the rational field of the earlier independent variables, partial differentiation in any depth $h-1$ variable commutes with $\sigma$ by triangularity. A difference equal to a nonzero constant combination of the new translations would give a difference equal to a nonzero constant by one such differentiation. The additive assertion proves (2) inductively.

## All the sections at once

For any finite sublist of (1) set $M=(p-1)p^r$ for each pair and take a common multiple $J$ of all these $M$. Substitute $X=x^J$. The uncorrected section becomes
$$
              \frac1{pM}\sum_{\epsilon\in\mu_M}
                     Y_h(\epsilon p^{1/(p-1)} x^{J/M}).
$$
For a corrected section subtract $\lambda/p$ times the same expression with each argument additionally multiplied by $\lambda$. These identities follow coefficient by coefficient by averaging. Collapse the six equal germs per $\mu_6$-orbit using the symmetry of $G$. At a fixed $p,r$ the three sets of arguments, with extra factors $1,\pi,\bar\pi$, are disjoint modulo $\mu_6$. Within them any ratio lying in $K$ is a unit at two, and ratio in $\mu_6$ occurs only for the identified terms. Indeed a root of unity in $K$ is in $\mu_6$ and the extra factors have distinct ideals.

For equal degrees $J/M$ from different $p,q$ the ratio of any two scalars cannot belong to $K^\times$. Its squared absolute value is a rational multiple of $p^{2/(p-1)}q^{-2/(q-1)}$ or its reciprocal, irrational by unique factorization after clearing exponents. Thus the hypotheses for (2) hold. The three section sums per $p,r,h$ are independent linear forms because the two nontrivial Euler corrections have separate supports. Euler derivatives in $X$ become $J^{-1}\delta$ and the same independence holds at every derivative order. This proves (1).

Lastly a formal dependence with polynomial coefficients of bounded degree and bounded monomial support is a finite-column linear dependence of coefficient sequences over $K$ after clearing denominators. Full rank is witnessed by a finite minor and persists under every embedding and scalar extension. This proves the local assertion. The independence rules out differential polynomial recurrences among the sections but supplies no horizontal bound on the first Cartier exponent.
