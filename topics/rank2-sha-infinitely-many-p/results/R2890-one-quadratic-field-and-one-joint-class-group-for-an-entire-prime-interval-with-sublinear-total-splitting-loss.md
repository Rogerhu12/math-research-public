# R2890 — One quadratic field and one joint class group for an entire prime interval with sublinear total splitting loss

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-quadratic-field-and-one-joint-class-group-for-an-entire-prime-interval-with-sublinear-total-splitting-loss.md)。以下保留全部证明正文。

# One quadratic field and one joint class group for an entire prime interval with sublinear total splitting loss

Fix the rank-two non-CM curve $E:y^2=x^3+5x^2-12x$ of R2886. As $Y\to\infty$ there are imaginary quadratic fields $H_Y$ in which **every** prime $q\le Y$, including $2$, is inert, with

$$
              \log|\mathrm{disc}(H_Y)|=o(Y),\qquad
              \log h(H_Y)=o(Y).                                        \tag{1}
$$

For each sufficiently large $Y$ use this **one and the same field** for every study prime in
$$
 {\cal P}_Y=\{p\text{ prime}:Y/2+3\sqrt Y\le p\le Y\}.
$$
At every $p\in{\cal P}_Y$ choose an arbitrary depth $m_p\ge1$, independently and with no upper bound. Put $B_{p,m}$ equal to the rational usual $p^m$-Selmer group strict at $p$. It has type dominating $\mathbf Z/p^m\oplus\Sha(E/\mathbf Q)[p^m]$ as in R2826.

There is a single field $L$ with
$$
 [L:\mathbf Q]=2\prod_{p\in{\cal P}_Y} p^{2m_p}
$$
such that the ordinary class group of $L$ modulo all primes above $q\le Y$ has a quotient of type dominating $\prod_{p\in{\cal P}_Y}K_p$, where $K_p\subset B_{p,m_p}$ and
$$
 [B_{p,m_p}:K_p]\ \mid\ |\mathrm{Cl}(H_Y)[p^{m_p}]|,\qquad
 \sum_{p\in{\cal P}_Y}\log[B_{p,m_p}:K_p]\le\log h(H_Y)=o(Y).       \tag{2}
$$
The error in (2) is uniform in the entire list of depths. In particular all but $o(Y/\log Y)$ study primes in the interval simultaneously give their **entire** $B_{p,m}$ for **all** $m$, with no loss at $2$. At every exceptional $p$ the loss is bounded independently of the depth. Relative to $H_Y$, $L$ is unramified outside the study primes and the fixed bad primes of $E$.

R2886 used Wiles's theorem for one coefficient prime and arbitrarily many distinct odd splitting tests. Here the simultaneous control of the base discriminant, the actual class number, and the total loss over the whole interval comes from character sums and an integral obstruction calculation. The Euler-characteristic marking is still allowed to vary with $p$ and is fixed across its depths.

## Uniform quadratic sign patterns below a subexponential discriminant

We include the counting argument since a bound for a single least nonresidue gives a different sign condition. Fix $0<\epsilon<1$, set $X=\exp(\epsilon Y)$, and let $Q$ be the product of the odd primes through $Y$. For $d\equiv3\bmod8$, $1\le d\le X$, request
$$
             (d,Q)=1,\qquad \left(\frac{-d}{q}\right)=-1
                    \quad(q\mid Q).                                  \tag{3}
$$
On numbers coprime to $Q$ the indicator is the product of $(1-(\frac{-d}{q}))/2$. After multiplication of the count by $2^{\omega(Q)}$, the principal term is
$$
   \frac X8\frac{\varphi(Q)}Q+O(2^{\omega(Q)}).
$$
This follows by Möbius inversion and the fact that all divisors of $Q$ are odd. For a nonempty subset of the primes of $Q$ write $M$ for their product. Its primitive quadratic character already vanishes on nonunits modulo $M$. Expand the remaining coprimality condition over $e\mid Q/M$. Substituting $d=e t$ leaves the primitive character modulo $M$ on an interval in one progression modulo $8$. Removing the progression rescales it by a unit and translates the interval modulo $M$. The length is at most $X/(8e)+1$. The signs and the constant character multiplier have modulus one. There are at most $3^{\omega(Q)}=\exp(o(Y))$ such sums over all $M,e$.

For completeness these sums each have bound $O_\epsilon(X^{1-c_\epsilon})$ for some $c_\epsilon>0$. Use the trivial estimate for length at most $X^{1/2}$. If $M\le X^{1/4}$ the bound by one period is already enough. Otherwise $M$ is squarefree with largest prime factor at most $Y$ and $M\le\exp(2Y)$ for all sufficiently large $Y$ by the prime number theorem. An interval of length at least $X^{1/2}$ has length at least $M^{\epsilon/4}$. The smooth squarefree-modulus estimate of Graham and Ringrose, Theorem 5, gives a bound by a fixed power less than one of the interval length, uniformly in its starting point. Its smoothness condition $P^+(M)\le M^{\xi(\epsilon/4)}$ holds since $M>X^{1/4}$. For lengths exceeding the conductor one may use the same theorem in its unrestricted-length statement or remove full periods, estimating a short remainder trivially. This proves the required bound uniformly in $e,M$.

The total error after expansion is $o(X/\log Y)$. Mertens's product estimate thus gives a positive count. Take $H=\mathbf Q(\sqrt{-d})$. Passing to the squarefree part preserves all the odd symbols in (3), and the negative squarefree part is $5\bmod8$, so $2$ is also inert. Its discriminant has absolute value at most $X$. Choosing, for each $Y$, a field of minimum possible absolute discriminant gives $\log|\mathrm{disc}(H_Y)|/Y\to0$, since the construction works eventually for every fixed $\epsilon>0$. The elementary quadratic class-number bound $h(H)\ll\sqrt{|\mathrm{disc}(H)|}\log(2|\mathrm{disc}(H)|)$ proves the second part of (1). In particular (1) does not require uniformity of a smooth-modulus theorem as its exponent tends to zero.

## The precise cost when the quadratic class number is divisible by the study prime

We prove a version for a general imaginary quadratic $H$, a sufficiently large $p$, and the finite set $S$ consisting of $\infty,p$, the fixed bad primes and all rational primes ramifying in $H$. Suppose all finite members of $S$ are nonsplit. Put $\chi=\chi_H$, $n=p^m$, $R=\mathbf Z/n$, $Z=R(\chi)$ and $Z'=\mu_n\otimes\chi$. Then
$$
 \big|H_c^2(G_{\mathbf Q,S},Z)\big|
       =\big|H^1(G_{\mathbf Q,S},Z')\big|=|\mathrm{Cl}(H)[n]|.         \tag{4}
$$
Poitou–Tate duality gives the first equality. For the second, prime-to-$p$ restriction identifies dual classes with the minus part of $S$-Kummer classes over $H$. Every $S$-valuation is fixed by the involution and the global units have order dividing six. Therefore the minus part of the $S$-units modulo $n$ is zero. The $S$-Kummer sequence identifies the remaining term with the minus part of $\mathrm{Cl}(\mathcal O_{H,S})[n]$. At an inert rational prime its unique prime ideal is principal and at a ramified one its square is principal. Inverting these places preserves the full $p$-primary part of the ideal class group. Complex conjugation acts by inversion on this group. This proves (4).

Take a single primitive $x\in H^1(G_{\mathbf Q,S},T^*\otimes\chi)$ and its origin field $J_b$ as in R2886. Put $L_{p,b}=HJ_b$, so $[L_{p,b}:H]=p^{2b}$. The fields require no ramification at additional testing primes: no such place was inserted in $S$. At each new discriminant prime $v$, $T$ is unramified and $\chi$ ramified. The marking is locally a coboundary since $H^1(\mathbf Q_v,T^*\otimes\chi)=0$, as seen on tame inertia and at every finite level. On inertia over $H$ the linear action is trivial and the coboundary is zero, so the affine field over $H$ is unramified there.

Use the central extension $0\to Z\to M_x\to T_m\to0$ of R2886. For $y\in B_{p,m}$ prescribe its zero local lift at $p$ and the bad primes, including $2$. At each new discriminant prime prescribe its lift by the local section coming from the unique primitive of the marking, as in R2886. Together with a global representative for $y$, these prescriptions define an additive obstruction
$$
             B_{p,m}\longrightarrow H_c^2(G_{\mathbf Q,S},Z).          \tag{5}
$$
Explicitly lift a representing global one-cocycle to a one-cochain with values in $M_x$. Its coboundary is a central two-cocycle. At each finite place subtract a representing prescribed local lift after matching the projection to the chosen representative for $y$ by a local coboundary. The resulting local central one-cochains have coboundary the localization of the global two-cocycle. The global two-cocycle and local one-cochains form a degree-two compactly supported cocycle. Changing representatives changes it by a compactly supported coboundary. At the old strict places the primitive for $y$ is unique, since $H^0(\mathbf Q_v,T_m)=0$ there. At a new discriminant place the specified local section is a homomorphism of modules, so it also carries coboundaries to coboundaries; the local connecting map on $H^0(T_m)$ is zero. These facts remove any dependence on the local projection matching. Archimedean Tate terms are zero. The zero of (5) is exactly the existence of a global lift with these local prescriptions.

Write $K$ for this kernel. By (4), $[B_{p,m}:K]$ divides $|\mathrm{Cl}(H)[n]|$. Take **all** permitted global lifts over $K$. Their images under restriction to $L_{p,b}$ and central projection form a group of actual ordinary class characters. For $b\ge m$ the commutator and unequal-scalar proof of R2886 shows that a lift with zero projected character has $y=0$. Hence its character image maps onto $K$; this argument does not need a chosen additive section of the global lifts. A subquotient of a finite abelian $p$-group has elementary divisors bounded by those of the group (componentwise in decreasing order), so the class group has a quotient of type at least $K$. This proves the one-factor loss in (2).

All primes above the strict old places split. Furthermore let $q$ be *any* good prime outside $S$, inert in $H$, at which $p\nmid\#E(\mathbf F_q)$. The global lifts and $x$ are unramified there and $y$ is locally zero. Subtract a local coboundary lifting a primitive of $y$; the remaining central local cocycle is unramified, since all the coefficients are unramified at $q$. Its class belongs to
$$
      H^1_{\rm nr}(\mathbf Q_q,Z)=Z/(\chi(\mathrm{Fr}_q)-1)Z=0 .
$$
Thus every prime above $q$ splits in the resulting relative class extension. This holds for **all** such $q$ together, without adding them to $S$. In particular its possibly nontrivial singular local cohomology when $q\equiv-1\bmod p$ causes no loss. The absolute coefficients and the global lifts are already unramified.

## Joint field, density and growth

Take $H=H_Y$. Every finite place in the original $S$ is nonsplit. The Hasse bound gives $\#E(\mathbf F_q)\le Y+1+2\sqrt Y<2p$ for all good $q\le Y$ and $p\in{\cal P}_Y$, once $Y$ is sufficiently large. For odd good $q$ this order is even by the fixed rational two-torsion, so it is prime to $p$. The old primes and $p$ are already strict. It follows that all primes through $Y$ split in every constructed class extension.

For distinct $p$ the fields $L_{p,m_p}$ have pairwise coprime degrees over $H$. They are jointly linearly disjoint: the compositum degree is a multiple of each individual degree and at most their product. Its degree must therefore equal that product. In particular $[L:L_{p,m_p}]$ is prime to $p$. Restriction preserves each $p$-primary class character with its full order, by restriction-corestriction, and preserves its splitting and unramifiedness. The groups for distinct $p$ then give the asserted simultaneous class group quotient. The separate prime-power obstructions in (4) have order product dividing $h(H_Y)$, proving (2).

The number of study primes dividing $h(H_Y)$ is at most $\log h(H_Y)/\log(Y/2)=o(Y/\log Y)$. This exceptional set does not depend on any depth. If the usual $p$-primary group has divisible corank $r_p$, the logarithmic size forced in the one joint class group quotient is at least
$$
          \sum_{p\in{\cal P}_Y}(1+r_p)m_p\log p - o(Y).
$$
More precisely one may use the whole $|B_{p,m_p}|$ in place of its indicated lower bound. These estimates control the simultaneous loss in passing to class fields, including at primes dividing the auxiliary quadratic class number. An independent upper bound for the class group quotients of the joint marked field is still needed to deduce finiteness at infinitely many study primes.

- S. W. Graham and C. J. Ringrose, *Lower bounds for least quadratic nonresidues*, Progress in Mathematics 85 (1990), 269–309, Theorem 5. See also T. Cochrane, A. Granville and J. Zheng, [Mixed incomplete character sums of rational functions with smooth moduli, introduction and Theorem 1](https://arxiv.org/abs/2601.10927).
- [R2826, strict usual groups and splitting intervals](../notes/2026-12-13-arbitrary-splitting-intervals-for-the-complete-usual-group-in-a-pure-torsion-field-at-additive-extra-depth.md).
- [R2886, quadratic sign markings and local central corrections](../notes/2026-12-13-a-quadratic-sign-center-for-prescribed-splitting-of-the-entire-usual-group-without-extra-marking-depth.md).
