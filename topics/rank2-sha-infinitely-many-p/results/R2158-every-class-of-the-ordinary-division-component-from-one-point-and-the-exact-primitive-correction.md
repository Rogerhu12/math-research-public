# R2158 — Every class of the ordinary division component from one point and the exact primitive correction

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-every-class-of-the-ordinary-division-component-from-one-point-and-the-exact-primitive-correction.md)。以下保留全部证明正文。

# Every class of the ordinary division component from one point and the exact primitive correction

Use [the primitive denominator ideals](R2155-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md) of $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$. Fix an ordinary $p>37$, generator $\pi$ of a prime over $p$, and $m\ge1$. Write $F_m=K(E[\pi^m])$, $Q_m$ for a generator of that line, $A_m=e_\omega\operatorname{Cl}(F_m)_p$ for the entire tame component, $Z=\gamma-(1+p)$ as in R2152. We now fix **just one** nontorsion rational point $P$, for instance $(-6,3)$. Use the Kummer calculation below for sufficiently large $p$ depending on $P$. The primitive divisor identity itself holds for every split $p>37$.

For an integral ideal $\mathfrak n$ prime to $\pi$ (the other prime above $p$ is allowed), put
$$
 D_m(\mathfrak n)=\prod_{\mathfrak L}\mathfrak L^{b_{\mathfrak l}(P,\mathfrak n)},\qquad
 d_m(\mathfrak n)=e_\omega[D_m(\mathfrak n)]_p.
$$
The primes are away from $2,3,5,p$. Their defining condition is that the reduction of $P$ at $\mathfrak l$ below $\mathfrak L$ has CM annihilator exactly $(\pi^m)\mathfrak n$ and its $\pi$-primary part at $\mathfrak L$ equals $Q_m$. There is just one such $\mathfrak L$ for each such $\mathfrak l$, since the $\pi$-primary part generates the line and the prime splits completely over $K$. The exponent is the positive parameter valuation of $[\pi^m \nu]P$ at $\mathfrak l$, for a generator $\nu$ of $\mathfrak n$. Equivalently it is minus half the valuation of the $x$-coordinate. Thus $d_m(1)=z_m(P)$.

We prove that these products run through **every** element of $A_m$, including the classes outside $A_m[Z]$. More precisely, for each $v\in A_m$ there are infinitely many degree-one prime ideals $\mathfrak l$ of $K$, each with an ideal $\mathfrak d$ prime to $\pi\mathfrak l$, such that
$$
 N\mathfrak l\equiv1\pmod{p^m},\qquad
      d_m(\mathfrak d\mathfrak l^j)=v\qquad (j=1,2,\ldots).           \tag{1}
$$
The factor $\mathfrak d$ is determined by the order of the reduction of that same $P$ at $\mathfrak l$. The products in (1) have pairwise disjoint prime support as $j$ varies.

## The correction at imprimitive primes

Write $\varphi_K(\mathfrak n)=|(\mathcal O_K/\mathfrak n)^\times|$, with value one at the unit ideal. Then
$$
 d_m(\mathfrak n)=\varphi_K(\mathfrak n)z_m(P)
   -\sum_{\substack{\mathfrak n=\mathfrak d\mathfrak l^j,\ j\ge1\\
                   \mathfrak L\mid D_m(\mathfrak d),\ \mathfrak L\mid\mathfrak l}}
                       e_\omega[\mathfrak L]_p.                    \tag{2}
$$
The sum contains **at most one** prime. Here $\mathfrak l$ denotes a prime ideal of $K$, not an arbitrary divisor.

For the proof first note that the residue characteristic of a prime in $D_m(\mathfrak d)$ cannot divide $N\mathfrak d$. Indeed at a split rational prime $q$ the group over $\mathbf F_q$ has order prime to $q$. In the range where its order is a multiple of $p^m$ the Hasse bound gives $q> 5$, and divisibility by $q$ would require trace one (for $q=7$ the range is empty). But $q\equiv1\bmod3$ and $(0,15)$ has order three, giving trace two modulo three. At an inert rational prime the group over $\mathbf F_{q^2}$ has order $(q+1)^2$ by the CM trace formula. This proves the claim.

Take an ideal $\mathfrak a=(\alpha)$ prime to $\pi$. Form the full intersection ideal of $[\alpha]P$ with $[\alpha]Q_m$ away from the omitted places. Its projected class is
$$
                               N\mathfrak a\ z_m(P).
$$
Indeed the calculation by the normalized Weil function in R2155 applies to $K$-points as well, since the denominator divisor of the point comes from $K$ and disappears on projection. Contraction with $[\alpha]Q_m$ and multiplication of the other Kummer input by $[\alpha]$ multiply the pairing by $\alpha\bar\alpha$, using the Rosati involution. This is valid even when $\bar\pi$ divides $\alpha$.

An intersection occurs precisely when the $\pi$-primary part is $Q_m$ and the order ideal of the remaining part divides $\mathfrak a$. At a prime of $D_m(\mathfrak d)$ with $\mathfrak d\mid\mathfrak a$, its valuation is
$$
                    b_{\mathfrak l}(P,\mathfrak d)+v_{\mathfrak l}(\mathfrak a).
$$
In fact multiplying $P-Q_m$ by a generator of $\mathfrak d$ puts it in the formal group. Further multiplication by $\pi^m$ is a parameter isometry. On the formal group the remaining factor of $\alpha$ adds its valuation, by the formal logarithm over the unramified local field of residue characteristic greater than five. We used $\mathfrak l\nmid\mathfrak d$. Choose the CM identification by its action on the invariant differential. Möbius inversion on ideals now gives (2), since the divisor convolution inverse of the constant one applied to $v_{\mathfrak l}$ is the indicator of the positive powers of $\mathfrak l$.

For a correction prime we have
$$
 p^m N\mathfrak d\le\#E(k_{\mathfrak l})
                  \le(\sqrt{N\mathfrak l}+1)^2<4N\mathfrak l .
$$
Hence $N\mathfrak l>N\mathfrak d$. If there were two different correction primes, each $\mathfrak d$ would contain the other prime as a factor, giving contradictory strict inequalities. This proves the asserted uniqueness.

## Prescribing the correction, even with a common unramified subextension

Let $H_m/F_m$ be the quotient of the Hilbert class field with Galois group $A_m$, using arithmetic Frobenius for the class of a prime. This is Galois over $K$. Let $M/K$ contain the full $p$-power torsion and the $\pi$ components of the compatible $p$-division torsors of $P$, and take exactly the field defined by these data. With bases and a choice of division points its Galois image is
$$
          \mathbf Z_p\rtimes(\mathbf Z_p^\times\times\mathbf Z_p^\times),
             \qquad (u,u')\cdot a=ua.                             \tag{3}
$$
Indeed the two inertia groups at $p$ separately fill the two scalar factors. Over the full torsion field the translation image is closed and surjects modulo $p$: otherwise the residual projected Kummer class would inflate from the abelian torsion group, whose first cohomology on this line vanishes by the central scalar argument. That class is nonzero for all sufficiently large $p$ by the Mordell–Weil theorem and the nontorsion of $P$: the free CM lattice over $K$ has a nonzero coordinate of $P$ divisible by only finitely many primes. This proves (3).

The common quotient $\operatorname{Gal}((M\cap H_m)/F_m)$ of the two groups over $F_m$ is a quotient of the **translation coordinate modulo $p^m$**. To see this, in (3) the subgroup over $F_m$ has $u\equiv1\bmod p^m$ and arbitrary $u'$. The commutators kill $p^m\mathbf Z_p$ in any abelian quotient. The scalar subgroup with translation zero is fixed by the tame first factor acting by conjugation, whereas that factor acts on $A_m$ through the nontrivial $\omega$. Thus the scalar subgroup maps to zero. This explains why one cannot simply prescribe the translation and the ideal class independently.

Prescribe $-v\in A_m$, and choose $a\in\mathbf Z_p$ inducing its image in the common quotient, with $r=v_p(a)\le m$. This is possible even for the zero residue by taking $a=p^m$ in that case. In (3) choose
$$
                       (a,u,u')=(a,1+p^m a,1),\qquad s=m+r.
$$
The compatibility just proved yields a simultaneous Galois element restricting to this element and to $-v$ on $H_m/F_m$. Apply Chebotarev over $K$ to its image at finite precision, retaining $H_m$, the scalar coordinates through $p^{s+m}$ and the translation through $p^s$. There are infinitely many degree-one prime ideals of $K$ with this conjugacy class since higher residue degrees contribute density zero. Choose a prime above each to realize the actual representative. It gives $\mathfrak L$ over $\mathfrak l$, with $\mathfrak l$ split completely in $F_m/K$, $e_\omega[\mathfrak L]_p=-v$ and $N\mathfrak l\equiv1\bmod p^m$ by the determinant.

We check the exact order requirement. Write $u_0$ for the actual Frobenius on the marked Tate line. Then $v_p(u_0-1)=s$. Identify the geometric $\pi$-primary torsion with $\mathbf Q_p/\mathbf Z_p$ so that $Q_i$ corresponds to $1/p^i$. The $\pi$-primary part of the reduction of $P$ has the form $b/p^s$. Its level-$s$ Kummer translation is
$$
                           (u_0-1)b/p^s\bmod p^s.
$$
Indeed divide the point by $p^s$ over the residue field closure and subtract that division point from its Frobenius translate. The prime-to-$\pi$ part can be divided inside the other primary components, and the choice of division point does not affect the marked result as $u_0\equiv1\bmod p^s$. Good reduction identifies this with the translation of the global division points. The translation is $a\bmod p^s$. Our precision on $u$ gives $a\equiv(u_0-1)/p^m\bmod p^s$. Cancelling the unit $(u_0-1)/p^s$ gives $b\equiv p^{s-m}\bmod p^s$. Thus the marked part is exactly $Q_m$.

Let $\mathfrak d$ be the order ideal of the remainder of that reduction. It is prime to $\pi\mathfrak l$ by the first part. In (2) with $\mathfrak n=\mathfrak d\mathfrak l^j$, the Euler term vanishes because $N\mathfrak l-1$ is a multiple of $p^m$ and $p^m z_m(P)=0$. The unique correction contributes $v$, proving (1).

## Repeated prime factors of a prescribed class order

In particular any $v$ of order $p^a>1$ forces, for **each** $j\ge1$, a new prime factor of $D_m(\mathfrak d\mathfrak l^j)$ whose projected ideal class has order at least $p^a$. This holds even after the exponent in that product is applied. In fact the orders of the summands of a sum in a finite abelian $p$-group cannot all be smaller than that of the sum. One can require the underlying primes of $K$ to have degree one in this consequence. For the new primes an inert rational characteristic would make the annihilator of the rational point invariant under conjugation. The unbounded power $\mathfrak l^j$ with $\mathfrak l$ split and neither prime above its characteristic dividing $\mathfrak d$ makes that impossible. Thus the new primes are split and have norms at least $\frac14 p^m N\mathfrak d\,(N\mathfrak l)^j$.

The primitive products giving any one value in (1) can therefore be placed outside any fixed finite list of prime factors. The result includes the two-class index problem of R2155 as follows. On restricting (1) to $v\in A_m[Z]$, all classes one must generate with the two original ideals recur among the primitive products of the single point. The needed horizontal upper bound on their index has not been proved here.
