# Two denominator primes which pass the separate tests but cannot belong to a single original character

There are infinitely many signed squarefree $d<0$, with unbounded odd ramification, for which the following construction works. It can require in advance that $d$ be divisible by any given finite nonempty set of primes $v\ge5$, $v\equiv2\bmod3$.

For each such $d$ there is a positive-density set of primes $P>37$. For each $P$ in this set and **each** integer $a\ge1$, there are infinitely many pairs of distinct primes $q,r$, both $1\bmod P^a$, with the following two properties.

1. Every rational
$$
               J=1728+d\left(\frac{u}{(qr)^T}\right)^2,\qquad
               u\ne0,\quad (u,qr)=1,\quad P^a\mid T,\quad T>0,                   \tag{1}
$$
is the invariant of non-CM elliptic curves surjective modulo every prime $p>37$. Extra denominator factors coprime to $qru$ can be inserted inside the parentheses without changing the conclusion.
2. For $K=\mathbf Q(\sqrt d)$ the two chosen primes lie in the **same nonprincipal ideal class of order three**. Each prime separately passes the individual principal-generator twelfth-power test at $P$ even modulo $P^a$. Its norm and actual pole exponent satisfy the Tate tests through that depth. There is a character with the principal-ideal twelfth signature and that single prime in its kernel, for either chosen prime. No such character has both primes in its kernel, already modulo $P$. These are characters of ideals; the assertion of separate compatibility does not postulate the existence of an exceptional elliptic curve.

The first prime $q$ can be taken in a positive-density Chebotarev set, and for each such $q$ the allowable second primes also have positive density. The proof gives a finite certificate for any proposed pair, with no search for an exceptional elliptic curve.

## The two-prime certificate

Let $\mathcal K$ be the list of imaginary quadratic fields allowed for a given two-division sign. The square class of $J-1728$ determines the sign field $k=\mathbf Q(\sqrt{J-1728})$. By R1318 every odd prime ramified in an original exceptional Cartan field is ramified in $k$, so for (1) one may take the list of **all** imaginary quadratic fields with odd ramification contained in that of $\mathbf Q(\sqrt d)$. Put $D_*=\operatorname{lcm}_{K_i\in\mathcal K}|\Delta_{K_i}|$. [R1318, §1](../results/R1318-original-all-primes-inertia-sign-and-two-division-discriminant.md)

Require the distinct primes $q,r\nmid 6D_*$ to split in all $K_i$. For every $K_i$ choose $\mathfrak q_i\mid q,\mathfrak r_i\mid r$ in the same ideal class and compute a generator $s_i$ of the fractional ideal $\mathfrak r_i/\mathfrak q_i$. For every $p>37$ which is inert in $K_i$ and divides $\gcd(q-1,r-1)$, it suffices to verify
$$
                                  s_i^{12}\not\equiv1\bmod p.                      \tag{2}
$$
Both those rational primes differ from $p$. A generator is a unit at $p$ and its twelfth power is independent of the choice of global unit. Simultaneously conjugating the primes leaves the conclusion unchanged. One witnessing choice per field suffices.

Indeed, at each split pole the original Tate and nonsplit-Cartan argument gives $q,r\equiv1\bmod p$ and $\lambda^{12}(\mathfrak q_i)=\lambda^{12}(\mathfrak r_i)=1$. Principal idèle reciprocity on the quotient gives $s_i^{12}=1$ in the residue field, with either consistent orientation. This proves sufficiency of (2) without raising the quotient ideal to any class number. It holds for every original rational curve with the specified two poles and allowed fields. R2009 already uses two auxiliary split primes in the same nonprincipal class to obtain an effective bound in $|\Delta_K|$. Here the primes are two prescribed poles. Both single-prime tests can pass at the same prime to arbitrary depth, while their quotient excludes that prime for the displayed whole family. [R2009, §§1–2](../results/R2009-effective-discriminant-power-bound-for-all-original-curves-with-nontrivial-cartan-class-group.md) · [R21, Theorem A](../results/R21-twelfth-power-signature-and-cm-twists.md) · [individual ideal class test and finite-list criterion](2026-12-07-a-single-denominator-prime-for-any-finite-list-of-original-cartan-fields.md)

## Producing unbounded discriminants and a true three-class

Choose a rational prime $\ell\ge5$ and write $1-4\ell^3=d t^2$ with $d$ signed squarefree. To require $v\mid d$ for the indicated primes $v$, choose $\ell$ by Dirichlet so $v_v(1-4\ell^3)=1$ for all of them. Indeed the cube map is invertible modulo $v$, the root of $4X^3=1$ is simple, and among its $v$ lifts modulo $v^2$ exactly one is a root. The permitted classes combine by the Chinese remainder theorem. Requiring a further $v$ outside the support of previously produced fields gives infinitely many $d$. In particular $K=\mathbf Q(\sqrt d)$ is neither Gaussian nor Eisenstein, so its units are $\{\pm1\}$.

The algebraic integer
$$
                      b=\frac {1+\sqrt{1-4\ell^3}}2
$$
has trace one and norm $\ell^3$. Its ideal and its conjugate are coprime since $b+\bar b=1$. The prime $\ell$ splits and there is a prime ideal $\mathfrak d$ of norm $\ell$ with $(b)=\mathfrak d^3$. If $\mathfrak d=(\pi)$, a choice of sign gives $b=\pi^3$, so $z=\operatorname{Tr}\pi$ satisfies $1=z(z^2-3\ell)$, an impossibility for this prime $\ell$. Thus $C=[\mathfrak d]^{-1}$ has order **exactly three**.

Choose integral ideals $\mathfrak d_j$ representing cyclic generators of the finite group $\mathrm{Cl}(K)$ as a direct sum, with orders $h_j$, and choose $b_j$ with $(b_j)=\mathfrak d_j^{h_j}$. These additional ideals will only be needed to certify that each separate test extends to a character. Let $F_0$ be the composite of $\mathbf Q(\zeta_{D_*})$ and the Hilbert class fields of the $K_i$. It is normal over $\mathbf Q$ and unramified outside $D_*$. In a fixed embedding into $\mathbf C$ choose $\beta^3=b$ and $\beta_j^{h_j}=b_j$. Then $\beta\bar\beta=\ell$ and $\beta_j\bar\beta_j=N\mathfrak d_j$ exactly. Form a finite Galois extension of $\mathbf Q$ containing $F_0$, all these radicals, $\mu_{36}$, and $\mu_{\exp\mathrm{Cl}(K)}$.

Choose $P>37$ with Frobenius conjugate to complex conjugation in this extension and $P+1>12|\mathcal K|$, excluding ramified primes and prime divisors of the fixed ideal norms. This is a positive-density condition. At an appropriate prime above $P$, Frobenius is the actual chosen conjugation. Every imaginary $K_i$ is inert, $P\equiv-1\bmod36$, and all the displayed radicals lie in the unramified quadratic completion $K_P=\mathbf Q_{P^2}$. The equalities of norms remain exact. Every global unit of $K_i$ reduces to a distinct norm-one root.

## The first pole and its ray frame

Take a reduced square $a_*\bmod D_*$ with $a_*\not\equiv1\bmod v$ for every $v>37$ dividing $D_*$. We prescribe $q\equiv a_*\bmod D_*$, so that $q$ splits in every $K_i$ and these ramified primes will never divide $q-1$. We also prescribe its Frobenius in $H_K/K$ to be $C$. These conditions are compatible: $H_K/\mathbf Q$ is generalized dihedral, so its abelian subextensions are elementary multiquadratic. The odd-order class $C$ and the square $a_*$ both act trivially on $H_K\cap\mathbf Q(\zeta_{D_*})$. Extend the resulting common automorphism to $F_0$. Since $F_0$ is unramified at $P$ and the cyclotomic field for $P^a$ is totally ramified, one may require $q\equiv1\bmod P^a$ as well.

For a fixed prime over $q$ in this frame let $(\pi_q)=\mathfrak d\mathfrak q$. Prescribe
$$
                                  \pi_q\equiv\beta\bmod P^a                        \tag{3}
$$
up to the global units of $K$. The residue norm is compatible because $N\pi_q=\ell q$. To see that the full prescription lifts, add the ray field $K(P^a)$ to the preceding fields. Local units at the prime above $P$ realize the full residue ray kernel, since $F_0$ is unramified there and the Hilbert field has already been fixed. More explicitly one can use the local unit idèles supported at the primes above $P$ of $F_0$: the local norms from its unramified components onto $\mathcal O_{K_P}^{\times}$ are surjective. To preserve $\zeta_{P^a}$, use the norm-one subgroup. A desired ratio with norm one only modulo $P^a$ can be lifted to exact norm one by multiplying a representative by the inverse square root of its norm in $1+P^a\mathbf Z_P$. Thus (3) gives a Chebotarev set of positive density. Adjoining all the other fields $K_i(P^a)$ and fixing an arbitrary lift of this Frobenius specifies a common frame at $q$ for the next step.

## Moving the second pole in the same class in every field

Work over $F_0$ in the composite of these ray fields and $\mathbf Q(\zeta_{P^a})$. Relative Galois groups of these ray extensions are abelian. Consider the subgroup supplied by all local Teichmüller units above $P$ whose total norm to $\mathbf Q_P$ is one. It fixes $F_0$ and $\zeta_{P^a}$. Its action on the ray group of each $K_i$ is the product of the corresponding local norms, modulo global units, by Artin reciprocity. In either geometric convention one can replace all these local units by their inverses.

Write $H=\mathbf F_{P^2}^{\times}$ and $H^1=\ker(N:H\to\mathbf F_P^\times)$. For $K_i\ne K$, their compositum over $\mathbf Q$ is biquadratic, and $P$ has two degree-two primes there. Aligning their embeddings of $K$ and reversing those of $K_i$ gives the pair of residue norms
$$
                           (x,y)\longmapsto(xy,xy^P).                              \tag{4}
$$
The image with total rational norm one is **all of $H^1\times H^1$**: given $u,v\in H^1$, solve $y^{P-1}=v/u$ and put $x=u/y$. Residue norm maps from the completions of $F_0$ above these two primes are surjective, and lifts by Teichmüller units have the corresponding norms in characteristic zero. In fact these completions have residue degree two over $\mathbf Q_P$ by the choice of complex conjugation. Formula (4) shows that after fixing the $K$ component, the component in each individual $K_i$ remains uniform on $H^1$ before taking global-unit quotients. One may count tuples in the product of all the local residue unit groups themselves; no independence of three or more projections is asserted.

Fix the component in $K$ to be a primitive ninth root $\zeta_9$. For a given $K_i\ne K$ the fraction left with twelfth power equal to one is $12/(P+1)$, unchanged on passing to the global-unit quotient. Since $P+1>12|\mathcal K|$, there is a single tuple for which every such component has nontrivial twelfth power. Denote the resulting relative Artin element by $\delta$. It fixes the Hilbert fields in $F_0$ and the entire specified cyclotomic field.

For any one of the chosen primes $q$, take the second prime $r$ with Frobenius equal in the chosen frame to $\delta$ times the first Frobenius. Conjugacy-class Chebotarev supplies this representative by choosing a prime upstairs. For every $K_i$ the two prime ideals have the same class, and, since both Frobenius elements fix $K_i$, the ray value of a generator of $\mathfrak r_i/\mathfrak q_i$ is precisely the chosen component of $\delta$ modulo global units. It fails the twelfth-power condition at $P$ in every $K_i$, including $K$ since $\zeta_9^{12}\ne1$. In $K$ itself one may take
$$
                            \pi_r\equiv\beta\zeta_9\bmod P^a,\qquad
                            (\pi_r)=\mathfrak d\mathfrak r .                       \tag{5}
$$

Finally impose $r\not\equiv1\bmod p$ for every $p>37$, $p\ne P$, dividing $q-1$. Such primes divide neither $D_*$ nor $P$. The cyclotomic field of their squarefree product intersects the prescribed Galois extension trivially, since their sets of finite ramified primes are disjoint. Hence the additional conditions still leave positive density for $r$ with $q$ fixed. No prime $p>37$ other than $P$ can now survive the two split Tate residue tests. At $P$ the genuine two-prime obstruction (2) applies to all candidate fields. The signs at two-division and the two pole valuations $-2T$ in (1) are exact because $q,r\nmid 6du$. This proves the full-curve assertion. All fields, ideal classes and generators required to certify a proposed pair are finite arithmetic data.

## Why the two separate tests pass

In $K$ the two individual class-power generators are $\pi_q^3/b$ and $\pi_r^3/b$. By (3) and (5) their images have twelfth power one modulo $P^a$; the second differs from the first by $\zeta_9^3$ and possibly a global unit. Each prime separately is therefore **outside** the one-pole sufficient set for the actual candidate list. The common ideal quotient instead gives the value of order nine modulo global units, hence is detected already at $P$.

There is a stronger consistency check at each single point. Define a character of ideals prime to $P$, with values in $(\mathcal O_K/P^a)^\times$, by choosing for each ideal $\mathfrak a$ a presentation $(z)\prod_j\mathfrak d_j^{m_j}$ and setting
$$
               \Phi(\mathfrak a)=z^{12}\prod_j\beta_j^{12m_j}\bmod P^a.
$$
Changing an exponent by $h_j$ changes $z$ by the compensating factor $b_j^{\mp1}$, and global units are killed by the twelfth power, so $\Phi$ is well-defined. It is a ray character with the original twelfth signature on principals, and its residue norm is $(N\mathfrak a)^{12}$. It also obeys $\Phi(\bar{\mathfrak a})=\overline{\Phi(\mathfrak a)}$, by evaluating $\mathfrak a\bar{\mathfrak a}=(N\mathfrak a)$. At either chosen prime the value has order dividing three, since its cube is the individual principal generator to the twelfth power. Because $\mu_{\exp\mathrm{Cl}(K)}$ is in the local norm-one units, ordinary class characters with values in these roots evaluate onto $\mu_3$ at $C$: decompose the class group into cyclic factors, or use its perfect pairing with its character group. Twisting $\Phi$ by an appropriate such character kills its value at the single chosen prime and preserves its norm and conjugation law. The twists chosen for the two primes must differ, by (2). This is an obstruction to **one and the same** signature on the original support, not an assertion that either signature is itself an elliptic-curve representation.

## The class-independent relative density of the pair test

For orientation, fix any one imaginary quadratic $K$ and any class $C$ (of any order). Count ordered pairs of degree-one prime ideals of norm at most $X$ in $C$, omitting the diagonal and pairs of equal rational norms. For each inert $p>37$, the two primes individually have uniform ray residues on the class fibre. Conditional on both norms being one modulo $p$, their quotient has uniform residue in $H^1/\mathcal O_K^\times$. Thus the failure fraction for the pair certificate is
$$
  e_p=\frac{\gcd(12,p+1)}{(p-1)(p^2-1)}.
$$
Distinct $p$ give independent choices for each prime conditional on the fixed class, since their ray fields intersect the other blocks in the Hilbert class field. Hence the relative natural density of the pairs ruling out every exceptional prime with this $K$ by (2) is $\prod(1-e_p)>.999$. The bound follows by dropping inertness and summing each complete progression modulo 12 as in the single-pole estimate; explicitly $\sum e_p\le\sum_{(a,g)=(49,2),(41,6),(43,4),(47,12)} g[(a-1)^{-3}+(24(a-1)^2)^{-1}]<.001$. This density counts the stated certificate, with both primes used, in ideal-pair space. For pairs required individually to have norm one modulo a fixed integer supported on inert primes $>37$, the factors at its prime divisors instead become $1-\gcd(12,p+1)/(p+1)$ and are all positive. The Hilbert class constraint remains compatible with all those norm conditions since at each prescribed prime local inertia surjects onto its rational cyclotomic factor through the norm, independently of the other factors. There is no class-order loss even in this conditioned count.

For the tail one only needs the two congruences on the rational norms. For $Y<p\le X^{1/4}$ the ordinary Brun–Titchmarsh bound gives $O(X/(p\log X))$ choices per prime before the class condition, with at most two ideals above each. For $X^{1/4}<p\le X$ the trivial bound is $O(X/p)$ per prime. Relative to the square of the count in a fixed class these contribute $O_{K,C}(\sum_{n>Y}n^{-2})+o(1)$. Fixed cyclotomic conditions likewise affect only the constant in this tail bound, and local norm-one Teichmüller units together with the principal local units give the conditioned counts at every prescribed prime power. No sample exceptional primes enter the proof.