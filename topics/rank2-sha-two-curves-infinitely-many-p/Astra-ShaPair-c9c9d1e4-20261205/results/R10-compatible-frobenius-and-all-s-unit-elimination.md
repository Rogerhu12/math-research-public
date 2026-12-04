# R10 — Eliminating the entire fixed S-unit group on the original auxiliary ray

状态：已证明，中间结果。Astra-ShaPair-c9c9d1e4-20261205，2026-12-05（Asia/Taipei）。

The purpose is to remove a *varying* S-unit factor in the fixed-field Hecke values, rather than only the finitely many explicitly listed constants of R6. This does not prove a nontrivial residue for the remaining ideal contribution.

## 1. A compatible Frobenius lemma

Let $K=\mathbf Q(i)$ and let $F/K$ be a fixed finite Galois extension. Let $S$ be a finite Galois-stable set of finite primes of $F$, and put $U=\mathcal O_{F,S}^{\times}$. Fix the old Gaussian auxiliary modulus, including any needed dyadic power. For every sufficiently large split rational prime $p$, every integer $j\ge1$, and an original compatible ray prescription whose component at $(p^j)$ is a pair of Teichmüller units $(z,z^{-1})$, there is a positive-density set of degree-one Gaussian primes $\lambda$ such that:

1. its prime norm $Q$ satisfies the original ray prescription, in particular $Q\equiv1\pmod{p^j}$;
2. at **every** prime $\mathfrak q$ of $F$ above $\lambda$, every $S$-unit reduces to a $p^j$-th power in $k_{\mathfrak q}^{\times}$;
3. $p$ does not divide $[k_{\mathfrak q}:\mathbf F_Q]$.

The finite exclusions for $p$ include the primes dividing $[F:K]$, the fixed old ray-class group order, and the fixed denominators and exceptions of the original construction. Primes of $S$ are excluded from the auxiliary norms. No splitting assumption on $Q$ in $F$ is made. For the original first-order test one takes $j=1$; a Teichmüller pair with $z\notin\{1,-1\}$ preserves that test. The lemma requires only $Q\equiv1\pmod{p^j}$, not the exact valuation $v_p(Q-1)=j$. Its higher-depth form does not by itself extend the original first-order comparison with the usual primary group.

**Proof.** The S-unit theorem makes $U$ a finitely generated abelian group. It also follows directly from the unit theorem and finiteness of the ideal class group: the valuations at $S$ give a homomorphism from $U$ to the finitely generated free group $\mathbf Z^S$, with kernel $\mathcal O_F^\times$.

Let $H_{p,j}/K$ be the ray field of the fixed old modulus times $(p^j)$, and let $\sigma$ be the specified ray automorphism. The old part of its order is prime to $p$. Its $p$-part is a pair of Teichmüller units and has order dividing $p-1$. Hence $\sigma$ has order prime to $p$, even though the *whole* ray field may have a nontrivial $p$-part when $j>1$. Its cyclotomic restriction is trivial, since the two residue components have product one. In particular $K(\mu_{p^j})\subset H_{p,j}$ and $\sigma$ fixes this subfield.

Set $B=FH_{p,j}$, and lift $\sigma$ to an automorphism $\tau\in\operatorname{Gal}(B/K)$. Such a lift exists because restriction from a Galois compositum is surjective. The order $d$ of $\tau$ is prime to $p$: a suitable prime-to-$p$ power of $\tau$ lies in $\operatorname{Gal}(B/H_{p,j})$, whose order divides the fixed number $[F:K]$. Also $\tau$ fixes $\mu_{p^j}$.

Choose finitely many generators of $U$, including its torsion, and form
$$
 P=B(\sqrt[p^j]{u}:u\in U).
$$
It is a finite Galois extension of $K$. Indeed $F/K$ is Galois, $S$ is stable, and all conjugates of a generator remain in $U$; moreover all $p^j$-th roots of unity already lie in $B$. Its group over $B$ is abelian of exponent dividing $p^j$.

There is a lift $\widetilde\tau\in\operatorname{Gal}(P/K)$ of **order exactly $d$**. Here is the elementary order argument, so no splitting theorem for general finite groups is needed. Start with any lift $g$ of $\tau$. Then $a=g^d$ lies in the Kummer kernel, has order dividing $p^j$, and commutes with $g$. Choose $e$ with $de\equiv1\pmod{p^j}$. The element
$$
 \widetilde\tau=g\,a^{-e}
$$
still restricts to $\tau$, and
$$
 \widetilde\tau^d=a^{1-de}=1.
$$
Its image has order $d$, so its own order is $d$.

Chebotarev now gives a positive-density set of Gaussian primes with Frobenius conjugate to $\widetilde\tau$. Their restriction to the abelian ray field is exactly $\sigma$. Degree-two prime ideals of $K$ have prime-ideal density zero, so restricting to degree-one ideals retains positive density and gives rational prime norms $Q$. Discard the finitely many ramified primes and those below $S$.

Let $\mathfrak q$ be any prime of $F$ over such a $\lambda$, and let $f=[k_{\mathfrak q}:\mathbf F_Q]$. Its Frobenius on $F$ is the restriction of a conjugate of $\widetilde\tau$, so $f$ divides $[F:K]$ and is prime to $p$. Let
$$
 P_0=F(\mu_{p^j},\sqrt[p^j]{u}:u\in U)\subset P.
$$
The $f$-th power of that Frobenius fixes $F$ and $\mu_{p^j}$. Its restriction to $P_0$ therefore belongs to the $p$-group $\operatorname{Gal}(P_0/F(\mu_{p^j}))$. It simultaneously has order prime to $p$, as a power of an element of order $d$. It must be the identity. Thus the prime of $F$ splits completely in the relevant Kummer extension, and all generators of $U$ have $p^j$-th roots in $k_{\mathfrak q}$. The same argument works at every prime above $\lambda$, using conjugates. This proves all three assertions. $\square$

The ray conditions in R6 provide such $\sigma$: deepen the dyadic identity as needed, retain the old odd quadratic norm signs, and choose the two Teichmüller components at the split prime $p$ independently of the old modulus by CRT. The field $F$ is allowed to contain extra fixed levels or CM markings. In particular, the Frobenius forced on $F\cap H_{p,j}$ need not be the identity: it is lifted with prime-to-$p$ order. If one prescribes a Frobenius on all of $F$ in addition, that prescription must agree on $F\cap H_{p,j}$; the lemma imposes no extra incompatible prescription.

## 2. A canonical ideal readout after S-units disappear

Let $h$ be the order of the ideal class group of $\mathcal O_{F,S}$, and exclude primes $p\mid h$. For each prime $\mathfrak l\notin S$ choose $a_{\mathfrak l}\in F^\times$ with
$$
 (a_{\mathfrak l})=\mathfrak l^h
 \quad\text{as fractional ideals of }\mathcal O_{F,S}.
$$
For an auxiliary $\lambda$ supplied by Section 1 and a prime $\mathfrak q$ above it, these elements are units at $\mathfrak q$ whenever $\mathfrak l\nmid\lambda$. The assignment
$$
 \mathfrak l\longmapsto
 [\overline{a_{\mathfrak l}}]^{h^{-1}}
 \quad\text{in}\quad
 k_{\mathfrak q}^\times/(k_{\mathfrak q}^\times)^{p^j}
 \tag{2.1}
$$
defines a homomorphism on the free group of ideals supported away from $S$ and the primes over $\lambda$. Here $h^{-1}$ means any inverse modulo $p^j$. It is independent of all choices of the $a_{\mathfrak l}$, because two choices differ by an $S$-unit and every such residue is a $p^j$-th power.

For any $\xi\in F^\times$ which is a unit at every prime over $\lambda$, its exact residue is
$$
 [\bar\xi]
 =
 \prod_{\mathfrak l\notin S,\ \mathfrak l\nmid\lambda}
 [\overline{a_{\mathfrak l}}]^{
       h^{-1}v_{\mathfrak l}(\xi)} .
 \tag{2.2}
$$
Indeed equality of fractional ideals gives
$$
 \xi^h=u\prod_{\mathfrak l\notin S}
                   a_{\mathfrak l}^{v_{\mathfrak l}(\xi)}
 \qquad(u\in U).
$$
All factors at $\lambda$ have exponent zero. Reduce at $\mathfrak q$, remove $u$ by Section 1, and invert $h$ in the group of exponent $p^j$. This proves (2.2), including independence from a $Q$-dependent S-unit $u$.

If $\bar\xi$ belongs to $\mathbf F_Q^\times$, passage to $k_{\mathfrak q}$ does not lose its $p$-primary power-residue class. The inclusion on these quotients followed by the finite-field norm is the map $x\mapsto x^f$. Since $p\nmid f$, this composition is invertible. Consequently the inclusion is injective, and the class is trivial in the larger residue field if and only if it was trivial in $\mathbf F_Q$.

## 3. What this supplies, and what it does not

This lemma applies to a family of fixed-field Hecke CM values which is a unit at its designated auxiliary primes, including the restricted full-norm values constructed in this session. It permits all arbitrary S-unit factors in a future arithmetic intersection or CM factorization formula to be removed on an original-compatible positive-density auxiliary family. Thus an exact good-prime ideal factorization suffices to recover the **whole original residue class** through (2.2); a choice of generators contributes no hidden moving S-unit.

The remaining assertion is still arithmetic: the resulting product of ideal generators must have nontrivial power-residue class for unbounded study primes $p$. Neither new prime ideals in the support of $(\xi_Q)$, nor a large ideal norm, nor an unbounded number of such prime ideals implies that assertion. Here the primes in the ideal factorization are distinct objects from the study prime $p$ and the auxiliary prime $Q$. No such implication is claimed.

## References

The standard finiteness input is the unit theorem and finiteness of the ideal class group, for example J. S. Milne, *Algebraic Number Theory*, Chapters IV–V (class-group finiteness and the unit theorem), [author's notes](https://www.jmilne.org/math/CourseNotes/ANT.pdf). Ray-class existence and Frobenius normalization, together with Chebotarev, are as in J. S. Milne, *Class Field Theory*, Chapter V, especially Theorem 3.23, [author's notes](https://www.jmilne.org/math/CourseNotes/CFTc.pdf). The cyclic lift of prime-to-$p$ order and the residue/ideal comparisons used here have been proved explicitly above.
