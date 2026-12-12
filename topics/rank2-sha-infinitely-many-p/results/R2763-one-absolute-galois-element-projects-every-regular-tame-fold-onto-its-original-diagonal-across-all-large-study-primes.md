# R2763 — One absolute Galois element projects every regular tame fold onto its original diagonal across all large study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-absolute-galois-element-projects-every-regular-tame-fold-onto-its-original-diagonal-across-all-large-study-primes.md)。以下保留全部证明正文。

# One absolute Galois element projects every regular tame fold onto its original diagonal across all large study primes

Let $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$ and $B=E_{2025}$. Fix $\zeta\in\mu_3(K)$ of order three and the old level $N$ of [the integral old projection](../notes/2026-12-12-the-original-coefficient-in-an-integrally-split-old-summand-avoiding-level-raising-for-every-old-eigenform.md). A pair of distinct primes $(q,t)$ with $qt$ prime to $N$ is regular here if $q\equiv1\bmod N$ and, at every coefficient place over $t$ of every old weight-two cuspidal eigenform $f$ of level dividing $N$,
$$
                      a_q(f)\not\equiv\pm(q+1).
$$
Old nebentypus characters of conductor dividing $N$ are allowed. Write $S(q)=S_2(\Gamma_1(N)\cap\Gamma_0(q))$ and use its full characteristic-zero $q$-new part.

There is a single $\gamma\in G_{\mathbf Q}$, generating a pro-$3$ closed subgroup, with the following properties. It fixes the full cyclotomic extension and any one prescribed finite Galois old field $F$. For all sufficiently large primes $t$, its action on $T_tB$ over $K$ is the actual CM automorphism $[\zeta]$. For **every** regular $(q,t)$ with $t$ in this range, its action on every $t$-adic eigensystem of the $q$-new part of $S(q)$ is the identity matrix. The exception set for $t$ depends only on $F,N,B$.

In particular, choose any finite list of strong regular pairs $(q_i,t_i)$, with arbitrary depths $m_i=t_i^{h_i}\mid q_i-1$. At a common positive-density set of strong good primes $s$, the following identities hold simultaneously as congruences of entire weight-two forms:
$$
 \boxed{\quad (T_s-2)F_{q_i}=-3F_{q_i}^{\rm old}\pmod {m_i}.\quad}       \tag{1}
$$
Here $F_q$ is the actual singly depleted angular form. With $D_q=(q+1)^2-a_q(B)^2$, $d_q=\ell_q(Q_q)$ and $f^*=\sum_{n\equiv1\bmod720}a_n(B)x^n$, its full old component is
$$
             F_q^{\rm old}=\frac{d_q}{D_q}
                \big((q+1)qV_q f^*-a_q(B) f^*\big).                    \tag{2}
$$
The levels $q_i$ may be selected independently in advance. On these same primes $s$ one may require that $m_i\mid s-1$, that any fixed finite list in $K^\times$ have zero angular logarithm at $s$ modulo every $m_i$, and that the original tester diagonals $\ell_s(Q_s)$ vanish modulo every $m_i$. No exact upper bound on $v_{t_i}(s-1)$ is asserted.

## The new representations

For a $q$-new eigenform the local representation at $q$ is an unramified twist of Steinberg. Its nebentypus at $q$ is unramified and has value one on $q$, by the fine congruence. The Steinberg parameter $b$ has $b^2=1$. On arithmetic Frobenius lifts the two diagonal characters in a local triangularization have values $b,qb$, and inertia is unipotent. See [Carayol, local compatibility](https://doi.org/10.24033/asens.1512).

Take a stable lattice at a place above $t>5$. If its residual representation is absolutely irreducible and unramified at $q$, its prime-to-$t$ Serre conductor divides $N$. At an old prime $v\ne t$ the finite wild image is a $v$-group, so higher ramification invariants commute with reduction. The dimension of full inertia invariants can only increase. Thus reduction cannot increase the local conductor. At $t$ the weight-two representation comes from a modular Jacobian with good reduction, so its residual system is finite flat and has Serre weight two for $t>2$. The optimal level and weight in [Serre's modularity theorem](https://www.math.ucla.edu/~shekhar/papers/results.pdf) yield an old weight-two eigenform with this residual system; see also [Dieulefait and Pacetti](https://link.springer.com/article/10.1007/s13398-023-01478-8). Its trace at $q$ would be $b(q+1)$, contrary to regularity. Hence inertia at $q$ has a nonidentity unipotent on every absolutely irreducible residual new representation. Its projective order is $t$.

By Dickson's classification the projective image is then $\operatorname{PSL}_2(k)$ or $\operatorname{PGL}_2(k)$ for a finite field $k$ of characteristic $t$. The reducible, prime-to-$t$ dihedral and exceptional alternatives are excluded. After conjugation the linear group lies in scalar multiples of $\operatorname{GL}_2(k)$. Its commutator is contained in $\operatorname{SL}_2(k)$ and surjects projectively onto $\operatorname{PSL}_2(k)$. A subgroup of $\operatorname{SL}_2(k)$ with that projective image has index at most two and therefore equals $\operatorname{SL}_2(k)$, by perfectness. For a residual representation reducible over the algebraic closure keep just its two semisimple characters. Passing to those characters loses a $t$-group at the residual level. Passing from an arbitrary finite congruence level to the residual level likewise loses a $t$-group, even when the coefficient field is ramified.

## A uniform restriction on solvable quotients

Let $M_0$ be the compositum of $\mathbf Q^{\rm cyc}$ and the full $t$-adic representation fields of all these new systems, for all regular $(q,t)$ with $t>5$ of good reduction for $B$. Every finite solvable quotient of $\operatorname{Gal}(M_0/\mathbf Q)$ whose order has no prime factors outside $\{2,3\}$ has commutator of exponent dividing two.

Indeed this quotient factors through a finite compositum of finite congruence and cyclotomic levels. Its kernel towards the compositum of residual semisimple and cyclotomic representations is a subgroup of a product of groups of $t$-power order with $t>5$, hence has order prime to six and dies in the quotient. In the resulting subdirect product $G$ take $D$ to be the intersection of the inverse images of the special linear groups in the large factors and of the identities in the abelian factors. Then $G/D$ is abelian. Since $[G,G]\subset D$ and the projections of $[G,G]$ contain the individual special linear groups, $D$ projects onto each of these groups. Modulo its intersection $Z$ with the product of their centers, $D$ is a subdirect product of the nonabelian simple groups $\operatorname{PSL}_2(k)$. Such a subdirect product is a product of simple groups, allowing diagonal identifications: induct on the factors, using that a common simple quotient of the preceding direct product must come from one factor. In particular $D/Z$ is perfect. The stable derived group $D^{(\infty)}$ surjects onto $D/Z$, so $D=D^{(\infty)}Z$. The first factor dies in a solvable quotient and the second has exponent at most two. This proves the assertion without an independence assumption on the newforms or the different study characteristics.

## Simultaneous cubic CM action

For $t>5$ of good reduction, denote the CM residue character of $B$ over $K$ by $\alpha_t$ and put
$$
  C_t=(\mathcal O_K/t)^\times,\qquad
  T_t=\{a\in C_t:a\bar a=1\},\qquad
  r_t=\operatorname{pr}_3(\alpha_t/\bar\alpha_t)\in T_{t,3}.
$$
Here $T_{t,3}$ is the full $3$-Sylow subgroup of the cyclic $T_t$ and $\operatorname{pr}_3$ is the primary projection. The order of $T_t$ is $t-(\frac{-3}{t})$, always divisible by three. Over $K$ the image of all $r_t$ together is $\prod_t T_{t,3}$ after discarding the fixed bad primes. Indeed at $t$ CM local reciprocity on units gives the full residue Cartan, using both primes above $t$ in the split case. The maps $a\mapsto a/\bar a$ are onto by cyclicity or the split formula. At every other good study prime the torsion representation is unramified at the places above $t$. Thus inertia over $t$ supplies the full individual factor of the displayed product, and compactness gives the full product.

The field $L$ cut out over $K$ by these characters is Galois over $\mathbf Q$, with complex conjugation acting by inversion. Consequently $L\cap M_0=K$. Both fields contain $K$. In any finite Galois common subfield containing $K$ the relative group over $K$ is abelian of $3$-power order and equals the full commutator of the group over $\mathbf Q$, since inversion gives all squares. The preceding restriction on quotients kills this group. Taking finite Galois subfields gives the equality for the infinite fields.

It follows that the image of $G_{M_0F}$ in $\prod_t T_{t,3}$ is open: before imposing $F$ it is the whole product and the extra index is finite. An open subgroup contains the full product off a finite set, with the identity on that set. Choose $\gamma'\in G_{M_0F}$ with $r_t(\gamma')=\zeta^2$ at every remaining $t$, in the natural identification of the cubic subgroup by reduction. In the procyclic closure of $\gamma'$ take its pro-$3$ component $\gamma$, by raising it to the exponent in $\widehat{\mathbf Z}$ that equals $1$ at $3$ and $0$ at all other primes. On $T_tB$ the true CM scalar of $\gamma$ is a $3$-power torsion unit because the reduction kernel is pro-$t$. Its norm is one since its cyclotomic determinant is one. Its square therefore reduces to $r_t(\gamma')=\zeta^2$. Squaring is invertible in the $3$-primary subgroup and reduction is injective there. The scalar itself is $[\zeta]$ in the original CM marking, at every retained $t$. All new representations are already fixed by $\gamma'$ and by its closed procyclic subgroup.

## The same strong testers and their own diagonals

Include the original fine ray, the old cubic and marked-point fields and the finite twist characters of the progression projector in $F$. The coefficients of $f^*$ on indices prime to $720$ are obtained by the Dirichlet character projector onto $1\bmod720$, with its imprimitive characters extended by zero away from units. Thus every good Hecke eigensystem in its span is an old degeneracy of a twist of $B$. The trace of $\gamma$ is $\zeta+\bar\zeta=-1$ on each such constituent. On the whole characteristic-zero $q_i$-new space its trace on each constituent is $2$.

By the integral old splitting the actual $F_{q_i}$ modulo $m_i$ has old part (2), and its complement comes from the characteristic-zero new lattice. For any finite list choose sufficiently deep finite quotients of the constituent representations. Then matching traces imply $T_s=-1$ modulo $m_i$ on the integral lattice in the indicated old twist span, and $T_s=2$ modulo $m_i$ on the new lattice. Indeed a fixed change of bases to the eigenpackets and their old degeneracies loses only a fixed number of digits at each of the finitely many levels; away from $Nq_i$ the Hecke operators act as scalars on those degeneracy spaces. Chebotarev on the finite composite supplies a positive-density set of common good primes matching $\gamma$, also splitting in $F$ and in the required cyclotomic fields. Subtracting $2F_{q_i}$ proves (1).

For each fixed $x\in K^\times$ and $m=t^h$ at one of these study primes, $\gamma$ fixes every $m$th root of $x$. Its pro-$3$ closed subgroup fixes $x$ and $\mu_m$, so the quotient of a chosen radical by its conjugate gives a continuous homomorphism from this subgroup into $\mu_m$, necessarily trivial. The corresponding finite radical fields therefore impose the asserted zero logarithms on the very same primes. For the compact Poincaré pairing include the genuine marked $m$-division field of [the directed norm-one product](../notes/2026-12-11-the-directed-norm-one-product-and-independence-from-any-fixed-list-of-algebraic-units.md). On the pro-$3$ subgroup any Kummer cocycle with values in the finite semiabelian $m$-torsion is a coboundary, by averaging. Its value in the coinvariants is zero. On the fine ray the cubic twists agree, and $[\zeta]-1$ is invertible on $A[m]$, so the compact pairing $H_{{\rm int},s}$ vanishes in the torus coordinate. The genuine diagonal formula
$$
       \ell_s(Q_s)=(12d_0/k)(a_s(B)-2)c(t)H_{{\rm int},s}\pmod m
$$
then gives zero. At the same time, (1) retains $d_{q_i}$ with unit multiplier in (2), and the integral old projection allows $d_{q_i}=c(t_i)$ at separately chosen rows. Neither a rational prime $s$ working at infinitely many prescribed precisions nor a nonzero value of $c(t)$ is claimed.
