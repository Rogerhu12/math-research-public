# Two ramified primes exclude every large coefficient prime for density one of the imaginary quadratic fields

Status: **Proved**.

For a rational prime $q\equiv1\bmod4$ write $q=a_q^2+b_q^2$ and put $c(q)=|a_qb_q|$. The representation is unique up to signs and interchange by unique factorization in $\mathbf Z[i]$, so $c(q)>0$ is well defined. Let $K$ range over imaginary quadratic fields ordered by absolute fundamental discriminant. For a set of such fields, density means its proportion among all these fields with $|D_K|\le X$ as $X$ tends to infinity.

For every prescribed finite set of rational primes $S$, a density-one set of $K$ has **two distinct ramified primes** $q_0,q_1\notin S$ with

$$
      q_0\equiv q_1\equiv5\bmod8,\qquad
      \gcd\big(c(q_0),c(q_1)\big)=2.                       \tag{1}

$$
For each $K$ with this certificate, no non-CM $E/\mathbf Q$ with any rational invariant can have $K$ as its actual nonsplit-Cartan rotation field at **any** exceptional prime $p>37$. In particular the set of $K$ occurring for at least one such $E$ and at least one such $p$ has density zero. Both primes in the certificate can be required to exceed any fixed threshold by including the smaller primes in $S$.

Indeed [R119, the Gaussian Frobenius at a ramified prime](R119-ramified-prime-gaussian-frobenius-square-bound.md) implies that at a ramified $q\equiv1\bmod4$ of an actual $K$, one Gaussian coordinate of $q$ is divisible by $p$. The actual coefficient prime is unramified in $K$. Hence $p\mid c(q)$ for every such $q$. Once (1) holds, the two observed primes on this one field exclude every $p>37$ simultaneously.

For comparison, for a fixed $p>37$ the rational points on $X_{\rm ns}^{+}(p)$ already give only finitely many actual rotation fields. The curve has genus at least two, and rational quadratic twists of a fixed non-CM invariant preserve the projective representation. Together with R119, this finiteness and a first ramified prime in a fixed finite window also imply density zero after the window grows. The argument below gives a pair of explicit prime witnesses on each certified field, using no determination of modular-curve points.

## Primes compatible with a first witness

Fix any $q_0\equiv5\bmod8$ outside $S$. A sum of two squares equal to $5\bmod8$ has one odd coordinate and an even coordinate of exact 2-adic valuation one. Thus $v_2(c(q_0))=1$. For every odd prime $\ell\mid c(q_0)$ select a nonzero quadratic nonresidue $u_\ell\bmod\ell$. The Chinese remainder theorem gives one coprime progression

$$
      q\equiv5\bmod8,\qquad q\equiv u_\ell\bmod\ell
          \quad\text{for every odd }\ell\mid c(q_0).

$$
For every prime $q_1$ in this progression, no such $\ell$ divides either coordinate of $q_1=a_{q_1}^2+b_{q_1}^2$. Otherwise $q_1\bmod\ell$ would be a square. Both coordinate products have 2-adic valuation one, so their gcd is exactly two. Delete $S\cup\{q_0\}$ from the progression. The reciprocals of the remaining primes still have divergent sum. We use the reciprocal form of Dirichlet's theorem, given by character orthogonality and $L(1,\chi)\ne0$ for nonprincipal Dirichlet characters, which give $\sum_{q\equiv a\bmod M}q^{-s}=\varphi(M)^{-1}\log(1/(s-1))+O_M(1)$ as $s\downarrow1$ for $(a,M)=1$. See [Dirichlet, 1837, English translation, §§6 and 10, equation (15)](https://arxiv.org/pdf/0808.1408).

## Counting fundamental discriminants

For any disjoint finite sets $U,V$ of odd primes, the proportion of imaginary quadratic fields ramified at every $q\in U$ and unramified at every $q\in V$ tends to

$$
              \prod_{q\in U}\frac1{q+1}\prod_{q\in V}\frac{q}{q+1}. \tag{2}

$$
To verify this in the stated ordering write $K=\mathbf Q(\sqrt{-d})$ with $d>0$ squarefree. The absolute discriminant is $d$ for $d\equiv3\bmod4$, and $4d$ otherwise. Split into the three possibilities $d\equiv1,2,3\bmod4$. At an odd $q$, ramification means $q\mid d$. Of the $q^2-1$ allowed residues modulo $q^2$ for squarefreeness, exactly $q-1$ have valuation one. The Chinese remainder theorem gives independent local counts at any finite list of odd primes and at 2. Passing from exclusion of finitely many square divisors to squarefreeness at all primes changes the count up to $Y$ by at most $Y\sum_{n>T}n^{-2}$ if squares of all primes up to $T$ have been excluded. The limiting density of squarefree integers in each indicated class modulo four is positive since the product of $1-r^{-2}$ over odd primes converges to a positive value. This proves the same ratios in each class, and their sum with the three appropriate discriminant cutoffs proves (2).

For the fixed $q_0$, take larger and larger finite subsets $V$ of its second-witness progression. Formula (2) gives the upper density for fields ramified at $q_0$ but at none of the candidate second primes at most

$$
                   \frac1{q_0+1}\prod_{q\in V}\left(1-\frac1{q+1}\right).

$$
The divergence just proved makes this bound tend to zero. Now take a finite set $U_0$ of possible first primes $q_0\equiv5\bmod8$ outside $S$. Fields with no certificate either avoid ramification at every member of $U_0$, or are in one of the finitely many zero-density exceptional sets for a first prime in $U_0$. Their upper density is at most $\prod_{q\in U_0}(1-1/(q+1))$ by (2). The reciprocal sum for $5\bmod8$ also diverges, so this last product tends to zero. This establishes (1) with both existential witnesses, before any coefficient prime is chosen.

A positive proportion of all $K$ have the two-prime certificate even though no one of their ramified Gaussian primes suffices by the divisibility $p\mid c(q)$ alone. Let $\mathcal B$ consist of the primes $q\equiv1\bmod4$ for which $c(q)$ has no prime factor exceeding 37. Both positive coordinates of such a $q\le X$ are products of primes at most 37. Counting the possible exponents in the coordinates gives $\#\{q\in\mathcal B:q\le X\}\ll (1+\log X)^{2\pi(37)}$, so $\sum_{\mathcal B}1/q$ converges by partial summation. The fields ramified at no member of $\mathcal B$ have density $\prod_{q\in\mathcal B}q/(q+1)>0$. Indeed (2) treats a finite initial set, and the number of fields of discriminant size at most $X$ with a remaining ramified $q>Y$ in $\mathcal B$ is at most $X\sum_{q\in\mathcal B,\,q>Y}1/q$, by counting squarefree radicands divisible by $q$. Intersecting with the density-one set in (1) preserves this positive density. The comparison here concerns only the individual coordinate divisibilities; further arithmetic tests can still rule out a candidate.

## A certificate in the original numerator

Let $J=A/D$ be rational in lowest terms with $D>0$ and $J\ne0,1728$. Suppose two primes $q_0,q_1$ as in (1) have positive odd valuations in $A-1728D$. Then no non-CM elliptic curve of invariant $J$ has any exceptional $p>37$ with $p\equiv1\bmod4$. Indeed [R1927, (1) and §5](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) identifies the rotation field for every such actual $p$ with $\mathbf Q(\sqrt{-d})$, where $d$ is the squarefree part of $|A-1728D|$. The indicated $q_i$ ramify in that very field. The individual coordinate condition in this application was already known; (1) supplies the simultaneous witness.

For integers $J$, the set with this two-prime certificate has density one when ordered by $|J|$. For a fixed odd $q$, the density of $v_q(J-1728)$ odd is $(1-q^{-1})\sum_{j\ge0}q^{-(2j+1)}=1/(q+1)$. These events are independent for every finite set of $q$: truncate the valuations at a fixed height, use the Chinese remainder theorem, and bound the omitted tails by the sum of the resulting prime-power reciprocal densities. The two finite-window arguments above now apply unchanged.

On a density-one set of integer $J$, any exceptional prime $p>37$ must in fact satisfy $p\equiv11\bmod12$. To see the remaining congruence, a density-one set has at least two distinct primes $r\ge5$ with $v_r(J)=1$. The local densities $(r-1)/r^2$ are independent for finite sets by the Chinese remainder theorem and their sum diverges. For instance, split the primes at least 5 into the two classes $1,3\bmod4$ and find at least one prime in each class, using finite products. Given $p$, take one of the two distinct $r$ unequal to $p$. For a minimal model at $r$, the identity $J=c_4^3/\Delta$ gives $3\nmid v_r(\Delta)$, and $E$ has potentially good reduction since $v_r(J)>0$. Over a finite extension of its maximal unramified local field giving good reduction, the ramification degree $e$ satisfies $12\mid e\,v_r(\Delta)$ by the discriminant change of variables. Hence $3\mid e$ even for the minimal good-reduction extension. By the good-reduction criterion the inertia image on $T_p E$ has order divisible by three. Its element of order three survives on $E[p]$ since the reduction kernel is pro-$p$; it survives projectivization since inertia at $r\ne p$ has determinant one and its scalar subgroup has order at most two. The projective nonsplit normalizer has order $2(p+1)$. Thus $p\equiv2\bmod3$, and the numerator certificate supplies $p\equiv3\bmod4$.


The density assertion for $J$ also follows from a stronger earlier specialization theorem. [Zywina, Theorem 1.15 and Example 1.18](https://arxiv.org/pdf/1011.6465) shows that, except for $O_\epsilon(B^{1/2+\epsilon})$ integers $|J|\le B$, the universal $j$-line model specialized at $J$ has adelic image of index two. An exceptional nonsplit-normalizer image at $p>37$ would already have index greater than two modulo $p$, and quadratic twists preserve the projective image. The argument here specifies primes witnessing the congruence exclusions for each $J$ satisfying the certificate.

The argument does not exclude every field. It supplies no certificate of the stated kind for fields ramified only at 2 and primes $3\bmod4$, for example. A sequence of exceptional primes over such remaining fields would still be compatible with the density statement. The absolute exceptional-prime problem remains open.
