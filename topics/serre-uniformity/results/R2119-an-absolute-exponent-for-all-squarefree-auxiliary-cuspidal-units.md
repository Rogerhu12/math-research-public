# An absolute exponent for all cuspidal units at squarefree auxiliary level

Let $p>37$, let $N$ be squarefree and prime to $p$ with at least two prime factors, and normalize the fibre product
$$
    Y_N=X_{\rm ns}^+(p)\times_{X(1)}X_0(N).
$$
Write $C=\mathbf Q(\zeta_p)^+$ and take a number field $F$ with $F\cap C=\mathbf Q$. In particular this condition holds for the compositum of **all the original projective line fields** at the prime factors of $N$ for an actual exceptional pair, without any image hypothesis at those factors.

**Theorem (proved).** For every $F$-rational modular unit $u$ of $Y_N$, the power $u^{24}$ is an $F$-constant times a product of pullbacks of the one-prime discriminant ratios $u_r$ for $r\mid N$ with integer exponents. The pullbacks use the different possible choices of quotienting out other marked lines first. Suppose $Y_N(F)$ is nonempty. The real-cyclotomic norm pairing of every such $u$ on the common kernel of the pushforwards along both degeneracies at each prime of $N$ has exponent dividing
$$
                          \gcd(24,(p-1)/2).
$$
This holds for the common kernel in the Jacobian, including its components, for global and local evaluations. In particular all $s$-parts for $s\ge5$ vanish there. This concerns evaluation **on the kernel**. It does not imply the same bound on the image of the original point in the quotient by the sum of the old subvarieties.

## 1. Disjointness in the actual application

At $p$ take a good geometric specialization of the original elliptic curve and an $\mathbf F_p$-model. On the simultaneous prime-to-$p$ projective lines inertia acts via automorphisms of the special fibre modulo the common central sign, by good specialization as in [the local degree calculation](R2119-uniform-old-system-loss-for-the-actual-moving-auxiliary-prime.md). The same automorphism acts on all the markings. Unless the invariant is $0$ or $1728$, inertia therefore acts trivially. At $0$ the possible inertia has order dividing three, and a Frobenius lift acts on it by inversion since $p\equiv2\bmod3$ by supersingularity. Thus it dies in any abelian quotient. At $1728$ inertia has order dividing two, but $p\equiv3\bmod4$ by supersingularity so $[C:\mathbf Q]$ is odd. In every case the intersection with $C$ is unramified at $p$ and hence trivial by total ramification.

## 2. The rational exponents

The $p$-cusps have width $p$ and form a single orbit over $F$ by disjointness, as in [the rational-cusp argument](R2119-rational-cuspidal-torsion-on-the-thirteen-new-quotient.md). The cusps of $X_0(N)$ are rational, indexed by a choice of infinity or zero at each $r\mid N$. Their widths are the products of the primes where the cusp is zero. These statements follow by reducing the primitive cusp vector at each prime against the upper triangular subgroup, or from the Tate curve with each marked line either canonical or noncanonical. At each pair of cusps the widths are coprime, so normalization supplies one cusp, with the indicated residue field of the $p$-cusp. Thus the divisor of $u$ is given by an integral vector on the auxiliary cusps with sum zero.

For $d\mid N$ put $\Delta_d(\tau)=\Delta(d\tau)$. On $X_0(N)$ the orders of this weight-twelve form at the cusps form the tensor vector
$$
            v(d)=\bigotimes_{r\mid N}
                     \begin{cases}(1,r)&r\nmid d,\\(r,1)&r\mid d.\end{cases}
$$
Indeed $\Delta_1$ has orders given by the widths. Replacing $d$ by $rd$ for $r\nmid d$ multiplies the orders by $r$ at the canonical $r$-line and by $1/r$ at the other cusp, by the Tate isogeny formulas. This also follows by taking the source differential on the Tate quotient by the $d$-subgroup, where the parameter order at the cusp is multiplied by $d$ on its canonical factors and divided by the noncanonical factors. Only ratios of the forms will be used.

All $v(d)$ have the same positive coordinate sum and form a basis over $\mathbf Q$, by the nonzero determinants $1-r^2$. For the ratios the divisors pull back with the further common multiplier $p$. Thus there are rational numbers $a_d$ with $\sum_{d\mid N}a_d=0$ such that for any common positive denominator $K$,
$$
                   u^K=\mathrm{const}\ \prod_{d\mid N}\Delta_d^{K a_d}
                                                                    \tag{1}
$$
by equality of divisors. Indeed the product is invariant of weight zero since each $\Delta_d$ is modular on $\Gamma_0(N)$ with trivial character. The curve is geometrically connected by the independent special linear reductions at the primes and transitivity on the auxiliary lines.

## 3. Removing all the denominators except 24

Use the expansion at the standard infinity cusp upstairs. After dividing $u$ by its leading scalar and power of $q$, (1) identifies its unit series with
$$
          B(q)=\prod_{d\mid N}\prod_{k\ge1}(1-q^{dk})^{24a_d}
                         \in 1+q\mathbf Q[[q]] .                    \tag{2}
$$
This follows from uniqueness of the $K$-th root with constant one, even if the local parameter involves fractional powers of $q$.

The coefficients of $B$ have bounded denominators. Indeed multiply the normalized modular function (dividing by the scalar only) by a sufficiently high power of $\Delta$ to obtain a cusp form on the congruence subgroup. At infinity this has rational coefficients in the fractional-power parameter by (2). Apply the classical bounded denominators property of congruence forms, then remove the power of $\Delta$ using its integral inverse Laurent expansion. For the property see the introduction of F. Calegari, V. Dimitrov and Y. Tang, [*The unbounded denominators conjecture*](https://arxiv.org/abs/2109.09040) (2021 preprint). Only the elementary congruence direction is used here. Explicitly, for a cusp form on $\Gamma(L)$ with $L=pN$, substituting $L\tau$ gives a form on $\Gamma_1(L^2)$ by conjugation. This latter cusp space has a basis of translates $f(d\tau)$ of normalized newforms with algebraic integer coefficients by classical newform theory. Solving in finitely many independent Fourier rows puts the coefficients of the linear combination in a single number field with a common denominator, which proves the property for the rational expansion.

In fact $B$ is integral. If the minimum valuation of its coefficients at any prime were negative, that minimum would be attained by bounded denominators. After rescaling by its inverse valuation the series would be integral and nonzero modulo the prime, and so would its $K$-th power since the reduced power series ring is a domain. This would force negative minimum valuation for $B^K$, impossible by (2) since all $24Ka_d$ are integers.

Induct on the positive divisors $d$ of $N$ in increasing order. After removing the factors for smaller divisors, already with integral exponents, the coefficient of $q^d$ is $-24a_d$. This proves $24a_d\in\mathbf Z$ for every $d$. Raising the resulting identity for $u^{24}$ to the power $K$ proves it up to a constant by (1), and this constant is in $F$ by rationality.

## 4. Evaluation through one marked line

The weight-zero product with integer exponents $24a_d$ is a product of ratios $\Delta_{rd}/\Delta_d$ with $rd\mid N$ and $r$ prime, by telescoping along chains of divisors from one. Up to rational constants these are the pullbacks of $u_r$ after quotienting out the lines at primes of $d$ and forgetting the other lines outside $r$. In particular each factors through at least one degeneracy deleting another prime.

Every supporting cusp has residue field containing $FC$, so Weil reciprocity gives the norm character on degree-zero divisor classes, as in [the original norm construction](R2119-a-growing-cuspidal-norm-character-on-an-original-small-line-divisor.md). For a pulled-back unit evaluation is evaluation on the pushed-forward divisor. Thus the character of $u^{24}$ vanishes on the stated kernel. The norm quotient is killed by $[C:\mathbf Q]$ globally and locally, proving the asserted bound. For the original projective compositum the marked point supplies the assumed rational point of $Y_N$.
