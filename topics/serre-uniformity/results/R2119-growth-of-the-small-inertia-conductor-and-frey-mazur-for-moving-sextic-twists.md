# Growth of the small-inertia conductor and Frey–Mazur for moving sextic twists

**Theorem 1 (proved).** For every actual small-inertia pair as in [R66](R66-cubic-conductor-nonvanishing-and-tate-primes.md) one has
$$
             M\ \ge\ (1/4-o(1))\frac{\log p}{\log\log p}.           \tag{1}
$$
Under comparison over $K$ with the $p$-torsion of an elliptic curve over $\mathbf Q$ with CM by $K$ and order maximal at $p$, the constant $1/4$ can be replaced by $1$.

**Theorem 2 (proved).** Fix $0<\delta<1$. Take primes $p$ and $n\in\mathbf Q^\times$ satisfying
$$
 \begin{array}{c|cc}
 p\bmod 9 &2&5\\ \hline
 v_p(n)\bmod 3&2&1 .
 \end{array}
$$
Set
$$
 B=\prod_{\substack{q\ge5,\ q\ne p\\3\nmid v_q(n)}}q,\qquad
                   A_n:\ y^2=x^3+n .
$$
For all sufficiently large $p$ depending only on $\delta$, if
$$
                   972B^2\le (1-\delta)\frac{\log p}{\log\log p},   \tag{2}
$$
then **every** elliptic curve $F/\mathbf Q$ with $F[p]\simeq A_n[p]$ as Galois modules admits an isogeny from $A_n$ over $\mathbf Q$ of degree prime to $p$. In particular this holds for the two families $n=p^2$ and $n=p$ respectively, and every quadratic twist of either, without any exception for primes dividing the cubic Fourier ideal. The families and the question for the integral case are discussed in [Studnia, Theorem E and Question 3 on pp. 5–6](https://arxiv.org/pdf/2507.20801#page=5). No assertion of that preprint is used in the proof.

## 1. Uniformity in the actual Cartan field

Write $D=|\operatorname{disc}K|$. If $h_K>1$, [R63 (63.6)](R63-all-prime-classes-and-quotient-discriminant-growth.md) gives $M\ge D>\exp((\log\log p)^2/64)$, eventually larger than every fixed power of $\log p$. For integral $j(F)$ the [archimedean estimate (2)](R2119-archimedean-elimination-with-many-cubic-frequencies-and-the-integral-discriminant-product.md) gives $M\gg\sqrt p/\log^3p$. For nonintegral $j(F)$ and $h_K=1$ use the [denominator estimate (2)](R2119-a-polynomial-denominator-bound-from-all-cubic-cusp-coefficients-at-once.md) if $M<p$. Its degree is at most four, and one may use degree one in the indicated CM comparison. For $M\ge p$ the conclusion is immediate. This proves Theorem 1 with uniform errors.

## 2. Actual inertia of the reference curve

Put $K_0=\mathbf Q(\sqrt{-3})$. The action of $\mathcal O_{K_0}$ identifies $A_n[p]$ with a line over $\mathbf F_{p^2}$ since $p$ is inert. Galois acts through its nonsplit Cartan normalizer, with quotient field $K_0$, by its action on the automorphisms of $A_n$. We verify the inertia needed here explicitly.

The curve $A_1$ has good supersingular reduction at $p$. Indeed $x\mapsto x^3$ permutes the residue field, giving trace zero. With local parameter $t=-x/y$, the reduction of $t(P)/\pi$ for $\pi=p^{1/(p^2-1)}$ identifies its $p$-torsion additively with a scalar multiple of $\mathbf F_{p^2}$ in the residue field. To see this, the height-two multiplication series has linear term $pT$, intervening coefficients through degree $p^2-1$ divisible by $p$, and unit coefficient at $p^2$. All the torsion is formal, the nonzero parameters have valuation $1/(p^2-1)$ by the Newton polygon, and reduction after division gives the nonzero roots of $1+uX^{p^2-1}$ for a residue unit $u$. Additivity and injectivity follow from the linear part of the formal group law and the valuation of every nonzero parameter. In these coordinates inertia acts by the fundamental character $\omega_2(g)=\overline{g\pi/\pi}$ of order $p^2-1$.

Choose $\alpha^6=n$ and identify $A_n$ with $A_1$ by dividing the two coordinates by $\alpha^2,\alpha^3$. Transported inertia acts by the ordinary action on $A_1$ followed by scaling the coordinates by $(\alpha/g\alpha)^2,(\alpha/g\alpha)^3$. The latter multiplies $t$ by $g\alpha/\alpha$. A sixth root of a local unit is unramified here. The resulting inertia character therefore has exponent
$$
                    b=1+v_p(n)(p^2-1)/6
$$
relative to $\omega_2$. For the two columns of the table $(p^2-1)/6$ is respectively $1,2$ modulo three. Hence $3\mid b$. Also $b$ is odd, $v_3(p^2-1)=1$, and every prime divisor of $p^2-1$ exceeding three is prime to $b$. Thus the inertia image is exactly $C^3$ in the Cartan $C$.

## 3. Excluding a non-CM partner

Suppose $F$ has no CM. By the full-image reduction of R1 used in R66 its image is the full nonsplit normalizer, so its image equals the indicated normalizer for $A_n$ after the given identification. This identifies the actual quadratic quotient with $K_0$ and the actual inertia with $C^3$. We can use the strengthened form of (1).

For $q\ge5$ different from $p$ with $3\mid v_q(n)$, a quadratic twist and a rational change of scale locally make $n$ a unit. The resulting equation has good reduction, and the quadratic twist changes the representation by scalars only. The cubic character is unramified at every such $q$ since rational scalars are cubes in $C$. The conductor computation [R66 Theorem A](R66-cubic-conductor-nonvanishing-and-tate-primes.md) now gives
$$
             M=3 f^2,\qquad f\mid 2\cdot 3^2 B,\qquad M\le972B^2.
$$
This contradicts (2) for sufficiently large $p$. This step permits arbitrary sets of true poles for $F$.

## 4. The CM partner and degree of the isogeny

This part works even if the image for $A_n$ is a proper subgroup of the normalizer. If $F$ has CM by a field $K_1$, its image on restriction to $G_{K_1}$ is abelian, by the centralizer of the CM action on the rational Tate module. If $K_1\ne K_0$, this abelian group would contain both a semilinear element outside $C$ and a subgroup of $C^3$ of index at most two, by §2. The latter has order greater than $p-1$ for $p>37$, whereas the former centralizes only the rational scalars in $C$. Thus $K_1=K_0$.

The space $\operatorname{Hom}^0_{\overline{\mathbf Q}}(A_n,F)$ has dimension one over $K_0$ by complex uniformization. The action of $G_{K_0}$ on it is through a finite character $\chi$ into $\mu_6$, since the geometric morphisms are defined over a finite extension and $A_n$ has the full CM order. Choose an isogeny $\phi$ outside $p\operatorname{Hom}(A_n,F)$. It is nonzero on $A_n[p]$ by the quotient property of $[p]$. Since $g\phi=\phi\circ[\chi(g)]$, the **image** $\phi(A_n[p])$ is stable since $[\chi(g)]$ permutes $A_n[p]$. The target $F[p]$ is irreducible over $\mathbf F_p$ on this subgroup by its congruence and the nonscalar Cartan inertia. Hence this image is all of $F[p]$.

Let $i$ be the given congruence from $A_n[p]$ to $F[p]$ and put $T=i^{-1}\phi|_{A_n[p]}$. For $g\in G_{K_0}$ one has $T^{-1}\rho(g)T=\chi(g)\rho(g)$ with $\rho$ the representation on $A_n[p]$. Since the image contains $C^3$, it generates the full quadratic algebra, so $T$ normalizes that algebra. The nontrivial automorphism would give $\chi(g)=\rho(g)^{p-1}$ with at least $(p+1)/3>6$ values. Thus $T$ centralizes it, and $\chi$ is trivial since $\mu_6$ injects modulo $p$. Complex conjugation now acts semilinearly as an involution on the one-dimensional $K_0$-space. It fixes a nonzero rational line, for example by taking the sum with its conjugate, after multiplying by $\sqrt{-3}$ if necessary. Take a primitive integral morphism in that line. It is defined over $\mathbf Q$ and is nonzero on $p$-torsion by primitivity, hence an isomorphism there by the same irreducibility. Its degree is prime to $p$. This proves Theorem 2.
