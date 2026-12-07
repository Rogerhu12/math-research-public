# Split poles for the two class-number-one quotients and a quantitative square-$c_4$ family

Let $I=\mathbf Q(i)$, $M=\mathbf Q(\sqrt{-3})$, $F=IM=\mathbf Q(\zeta_{12})$. Let $q\equiv1\bmod12$ be prime. In each $K=I,M$ let $\pi_{q,K}$ generate either prime above $q$. For $p>37$ inert in $K$ put $g_p=(12,p+1)$. Consider the finite test
$$
 \pi_{q,K}^{\,g_p}\ne1\bmod p\mathcal O_K
 \quad\text{for every such }K,p\text{ with }p\mid q-1.                 \tag{1}
$$
Let $\mathcal G$ denote the set passing this test. Let $\mathcal G_+$ be the larger set obtained by omitting tests with $p\equiv1\bmod3$ and testing the Eisenstein generator against $\mu_6$ for $p\equiv11\bmod12$. Changing the generator or conjugating it preserves each test. For a prime inert in $I$ or $M$, $g_p$ is a multiple of the order of the respective unit group. Norms can be used for integer computation because $p$ is inert.

If $q\in\mathcal G$ divides the reduced denominator of $j(E)$ for a non-CM $E/\mathbf Q$, then no $p>37$ with actual Cartan quotient $I$ or $M$ can be exceptional. If $c_4(E)$ is a rational square, one pole $q\in\mathcal G_+$ implies surjectivity for every $p>37$. This applies to arbitrary rational denominators and does not require a quadratic twist with coprime short coefficients.

## The original Frobenius

At a pole the curve is potentially multiplicative and the residual prime $p$ differs from $q$ by R15. At the place $\mathfrak q$ of $K$ over $q$, the image on $E[p]$ lies in the nonsplit Cartan. On a lift of arithmetic Frobenius the two Tate eigenvalues are $s$ and $sq$ for one sign $s$, allowing a ramified quadratic twisting character. Both eigenvalues lie in $\mathbf F_p$, so the Cartan element is scalar and $q\equiv1\bmod p$. Its image under the true Cartan character $\lambda$ is $s$. Apply [R21, Theorem B](../results/R21-twelfth-power-signature-and-cm-twists.md) to the Gaussian or Eisenstein CM curve with good reduction outside $2,3$. It gives $\lambda=\psi\nu$, $\nu^{g_p}=1$, after making the CM choice of embedding. At this split good prime the CM Frobenius is an integral generator of one of the primes of norm $q$. Thus $\pi_{q,K}\bmod p$ is in $\mu_{g_p}$. This proof uses the comparison on $E[p]$.

For completeness, the restriction to $I,M$ for a square $c_4$ can be checked on the original invariant. Write $J=1728/(1-t^2)$, $t=(a-b)/(a+b)$ for coprime nonzero signed integers $a,b$. Then $J=432(a+b)^2/(ab)$ and $[J-1728]=[3ab]$. An odd prime other than three ramified in $K$ must ramify in this sign by R1318, while every such prime of $ab$ is a genuine pole and cannot ramify in $K$ by R2. Also $p$ does not ramify in $K$. The imaginary candidates have classes $-1,-2,-3,-6$. At $2$ a field defined by a square class of odd $2$-adic valuation would have to come from a ramified row of [R2102, complete table](../results/R2102-the-complete-dyadic-table-and-simultaneous-fourth-power-depths.md). For quaternion inertia put $s=\sqrt[3]{J}$ in $\mathbf Q_2$. The three rows $v_2(J)=3,6,9$ have respectively $v_2(s)=1,2,3$, and $v_2(s^2+12s+144)=2,4,4$. The local field class $[-3(s^2+12s+144)]$ is therefore a unit class. In the ramified cyclic order-four row $v_2(J)=6$, $v_2(J-1728)=7$. That would make $v_2(J(J-1728))$ odd, contrary to $[J(J-1728)]=[c_4]$. This leaves $I,M$. In addition R15 gives a signed cube numerator for an exceptional $p\equiv1\bmod3$, and R2101 excludes that possibility for a square $c_4$. It remains to justify the smaller Eisenstein test.

Suppose the actual field is $M$. Use the CM reference $E_1:y^2=x^3+1$ in R21, and retain its chosen embedding in the comparison $\nu=\lambda/\psi$. At a place away from $p$ its inertia over $M$ acts through $\mu_6$: this is the finite unit part of its CM character. For a potentially good prime $q\ge5$ the minimal discriminant valuation $v_q\Delta=3v_qc_4-v_qJ$ is even. Indeed $v_qc_4$ is even, and in $J=432(a+b)^2/(ab)$ a nonpole has even valuation at these primes. The inertia order $12/(12,v_q\Delta)$ therefore divides six. At a pole residual inertia acts by a sign, since its potential unipotent part cannot belong to a nonsplit Cartan. At two the field $M$ is inert; the table just used leaves inertia order $1,2,3$ or $6$, since an order-four row has $v_2(J(J-1728))=13$. At three the image of $I_{M_3}$ is the Cartan kernel of index two in the image of $I_{\mathbf Q_3}$, since $M_3/\mathbf Q_3$ ramifies. The latter has order dividing $12$ by potential good reduction and the geometric automorphism group in characteristic three. Hence $\nu^6$ is unramified at all finite primes away from $p$.

At $p$ the same parity of the minimal discriminant gives even $\delta=v_p\Delta$, since $p$ is a nonpole. The actual residual inertia in [R294, Theorem 294.1](../results/R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) is obtained by changing the exponent $1$ of the good reference to $1-\delta(p^2-1)/12$, up to the same Frobenius conjugation. These conjugations agree with the R21 choice because their twelfth powers on inertia would otherwise differ by the order-$(p+1)$ rotation raised to the twelfth power, which is nontrivial for $p>37$. The sixth power of the difference is trivial since $\delta$ is even. Therefore $\nu^6$ is everywhere unramified over $M$ and $h_M=1$ gives $\nu^6=1$. This proves the square-$c_4$ test as stated.

The primitive-short-equation criterion uses an actual comparison with one rational CM curve and can test the smaller group $\mathcal O_K^\times$ at $p\equiv11\bmod12$. The residual Gaussian argument here allows all of $\mu_{12}$, while the square-$c_4$ Eisenstein argument permits its reduction to $\mu_6$. In particular [R1332](../results/R1332-original-Gaussian-cubic-difference-removal-and-variable-sign-witness.md) removes the residual Gaussian cubic discrepancy under an additional positive-valuation support condition. The single-pole test above makes no such assumption.

## Natural density and the joint norm at eleven modulo twelve

The relative natural density of $\mathcal G$ among primes $1\bmod12$ is $\prod_{p>37}(1-d_p)$, where
$$
 d_p=\begin{cases}
 0, &p\equiv1\bmod12,\\
 6/(p^2-1), &p\equiv5\bmod12,\\
 4/(p^2-1), &p\equiv7\bmod12,\\
 24/(p^2-1)-144/((p^2-1)(p+1)), &p\equiv11\bmod12.
 \end{cases}                                                        \tag{2}
$$
For $\mathcal G_+$ the $7\bmod12$ entry becomes zero and the $11\bmod12$ entry becomes $18/(p^2-1)-72/((p^2-1)(p+1))$. Both densities exceed $0.94$.

In fact for a fixed integer $m$ supported on primes greater than 37, the density conditional on $q\equiv1\bmod12m$ is
$$
 \prod_{p\mid m}(1-(p-1)d_p)\prod_{p\nmid m,\ p>37}(1-d_p)>0.        \tag{3}
$$
Use the appropriate table for each test. This permits prescribed Tate scalar congruences even before the two fields are tested.

To verify the joint factor, a class-number-one field $K$ has ray group $(\mathcal O_K/p)^\times/\mathcal O_K^\times$. Its ray extension is totally ramified at $p$ and has trivial intersection over $K$ with $F$. Conditional on splitting in $F$, the density for one bad test is $g_p/(p^2-1)$. At $p\equiv11\bmod12$, take the two components of $F$ at $p$ and identify their common residue field by keeping $I$ fixed between the two embeddings. On residue units the two norms are
$$
  (x,y)\longmapsto(xy,xy^p).
$$
The image consists of all pairs of equal norm to $\mathbf F_p^\times$, of order $(p^2-1)(p+1)$. This follows because $y^{p-1}$ runs through precisely the norm-one group. Each $\mu_{12}$ is in that group for $p\equiv11\bmod12$. Thus exactly $144$ pairs have both components in $\mu_{12}$, or $72$ pairs when the Eisenstein component is required to lie in $\mu_6$. Quotienting by $\mu_4\times\mu_6$ divides the good and total counts by the same number. More explicitly, the finite ray exact sequence for $F$ surjects from the two residue groups because $h_F=1$; the Minkowski bound is $(4/\pi)^2(4!/4^4)\sqrt{144}<2$. The global units of $F$ map into the respective global unit groups via the two norms. Artin reciprocity for the norm maps therefore gives exactly the image just counted, modulo $\mu_4\times\mu_6$. Inclusion-exclusion yields (2).

For distinct $p$, the ray blocks over $F$ are abelian and unramified away from their own $p$. Intersecting one with the composite of finitely many other blocks gives an everywhere unramified abelian extension of $F$, which is trivial. Chebotarev gives the finite products. Passing from primes of $F$ to split rational primes preserves the proportions: the conditions are invariant under conjugation and prime ideals of degree greater than one have density zero. In a nonempty block the residue norm gives the full $\mathbf F_p^\times$ quotient corresponding to $F(\zeta_p)$. Every excluded residue has norm one, whence its probability conditional on $q\equiv1\bmod p$ is multiplied by $p-1$. These blocks have degree prime to $p$. A further condition modulo $p^a$ has the same proportion. Adding these finitely many cyclotomic conditions does not affect the unramified-intersection argument, giving (3) after passage to the limit. All individual factors are positive since $(p-1)d_p\le24/(p+1)<1$.

## The unconditional uniform tail

If a residue falls in the reductions of the global units, some generator $\pi$ satisfies $\pi=1\bmod p$. Its norm distance gives $p^2\le N(\pi-1)\le(\sqrt q+1)^2$. In the Gaussian field any remaining residue can be taken, after multiplying by a global unit, to be a nontrivial cube root of unity. Then $p$ divides the nonzero integer $\operatorname{Tr}(\pi)+1$: the trace of a Gaussian integer is even. In the Eisenstein field any remaining residue can be taken to have order four. Then $p\mid\operatorname{Tr}(\pi)$, and this trace is nonzero since a purely imaginary Eisenstein integer has norm $3b^2$, which cannot equal $q\equiv1\bmod12$. It follows in all cases that
$$
                             p\le 2\sqrt q+1.                           \tag{4}
$$

Let $q\le X$. For $Y<p\le X^{1/4}$ there are $O_K(X/(p^2\log X))$ bad $q$ per field and prime. Indeed at most 12 ray classes are needed, the norm of the modulus is $p^2\le X^{1/2}$, the ray class number is $(p^2-1)/w_K$, and the fixed-field ray Brun–Titchmarsh inequality applies with denominator $\log(X/(u(K)p^2))\gg\log X$. [Deshouillers–Gun–Ramaré–Sivaraman, Theorem 3, p. 2](https://arxiv.org/pdf/2210.11051#page=2). For $X^{1/4}<p\le2\sqrt X+1$, the possible $\pi$ lie in at most 12 translates of $p\mathcal O_K$. The count in the disk is $O_K(X/p^2+\sqrt X/p+1)$ uniformly in the translate, by bounding the two coordinates in an integral basis. Summation over all integers in this range gives $O_K(X^{3/4}+\sqrt X\log X)$. This proves that the relative upper density of the omitted tail tends to zero as $Y\to\infty$, also inside each fixed progression in (3). This argument allows residue classes that have no global unit lift.

Here is a rational certificate for the stated lower bound, which uses no exceptional-curve enumeration. Put $w(1)=0,w(5)=6,w(7)=4,w(11)=24$ on reduced classes modulo 12, and take $w=0$ on the other classes. The finite arithmetic sum
$$
 \sum_{\substack{38\le n\le336\\(n,35)=1}}
  \left\lceil\frac{10^8 w(n\bmod12)}{n^2-1}\right\rceil=5\,005\,730 .
$$
This identity can be reproduced by looping over the indicated integers and taking the integer quotient of $10^8 w+n^2-2$ by $n^2-1$. For any fixed class the tail of $\sum 1/(n^2-1)$ past $336$ is at most $1/(336^2-1)+1/(12(336-1))$ by integral comparison. Consequently $\sum_{p>37}d_p<0.059$ even in the larger table of bad primes. Since $\prod(1-d_p)\ge1-\sum d_p$, both claimed densities exceed $0.94$.

## A quantitative certificate on rational parameters

Write $t=r/s$ with $\gcd(r,s)=1$, $s>0$. For every $q\in\mathcal G_+$ dividing $r-s$ or $r+s$, one has $q\nmid s$ and $q$ is a genuine pole of $J=1728s^2/(s^2-r^2)$. Thus, apart from the cusps and CM parameters, all curves with such a parameter have surjective image at every $p>37$. For every $\eta>0$ the number of pairs $|r|,s\le X$ with $s>0$ and with no such certificate satisfies
$$
                    \ll_\eta\frac{X^2}{(\log(2X))^{0.47-\eta}}.       \tag{5}
$$
The same bound, with a constant depending on the progression, holds in every fixed admissible congruence class.

Here are the details of the upper sieve. For an upper bound, fix $s\le X$ and omit $q\mid s$, so the two forbidden residues for $r$ are distinct. For a squarefree product $d$ of the remaining primes, the count in $[-X,X]$ is $(2\lfloor X\rfloor+1)2^{\omega(d)}/d+O(2^{\omega(d)})$. The elementary Selberg upper bound with $z=X^{1/10}$ gives $O(X/G(z)+z^4)$: the squared sieve weights have absolute value at most one, at most $3^{\omega(d)}$ ordered pairs have least common multiple $d$, and $\sum_{d\le z^2}6^{\omega(d)}\ll z^4$. Its denominator is
$$
     G(z)=\sum_{d\le z}\mu^2(d)\prod_{q\mid d}\frac2{q-2}
$$
on this prime support. To lower-bound it, put $y=z^{1/\log\log z}$ for large $z$. In the full product over $q\le y$ the mean of $\log d$ under the product weights is $\sum 2\log q/q=O(\log y)$, by the ordinary Chebyshev bound. Markov's inequality leaves at least half of the product weight on $d\le z$. The absolute prime density $\delta$ of $\mathcal G_+$ exceeds $0.94/4$. Partial summation gives $\sum_{q\le y,\,q\in\mathcal G_+}1/q=(\delta+o(1))\log\log y$. The primes dividing $s$ cost $O(\log\log\log(3X)+1)$ in this sum uniformly, by splitting at $\log(3X)$ and using $s\le X$. Thus $G(z)\ge(\log X)^{2\delta-o(1)}$ uniformly in $s$. Summing over $s$ yields (5). For a fixed progression omit its finitely many prime factors and apply the same count in a translated interval of the underlying progression variable. The exponent in (5) concerns failure of the **single-pole certificate**, a condition that is directly testable on the original denominator.
