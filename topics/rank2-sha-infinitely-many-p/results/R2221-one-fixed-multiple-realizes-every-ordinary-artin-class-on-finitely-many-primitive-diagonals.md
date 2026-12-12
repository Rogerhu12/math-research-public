# R2221 — One fixed multiple realizes every ordinary Artin class on finitely many primitive diagonals

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-multiple-realizes-every-ordinary-artin-class-on-finitely-many-primitive-diagonals.md)。以下保留全部证明正文。

# One fixed multiple realizes every ordinary Artin class on finitely many primitive diagonals

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $P\in E(\mathbf Q)$ be a fixed nontorsion point. Use the sufficiently large good split primes and the ordinary tame $\omega$-class group $A_m=e_\omega\mathrm{Cl}(K(E[\pi^m]))_p$ of [R2155](../notes/2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md). Omit the finite set where $P$ is $p$-divisible in the rational rank-two lattice modulo torsion. Fix any finite list of study pairs $(p,m)$, including repeated $p$ with distinct $m\ge1$. At each pair fix the marker $Q_m\in E[\pi^m]$ and take $cQ_m$ in the opposite slot for the same complex conjugation $c$. The fully marked diagonal ideal $J_{m,m}$ and its norm $I_{m,m}$ are those of [R2218](../notes/2026-12-12-primitive-mixed-denominator-ideals-and-the-exact-loss-on-return-to-one-division-slot.md).

**Theorem.** A **single positive integer $n$** can be chosen, $n\equiv1\bmod p^m$ for every study pair, with the following properties at all pairs. For every specified element $a\in A_m$ there is a good rational inert $q$, different for every choice and outside any prescribed finite exclusions, with these properties:

* The **entire** reduction of $nP$ has order $p^m$. It equals $Q_m+cQ_m$ at the uniquely determined completely marked prime. The first marked prime $\mathfrak L$ in $F_m=K(E[\pi^m])$ is a factor of $I_{m,m}(nP)$, with $e_\omega[\mathfrak L]_p=a$ exactly.
* Its intersection multiplicity can be prescribed modulo any given positive integer, independently at all the selected primes. In particular it may be $1$ modulo the exponent of the class group, and odd. Thus each selected prime's actual weighted contribution is the desired class. Each element may be requested any fixed finite number of times.
* If $\exp A_m=p^e$, taking $e=0$ for a trivial group, the witness can be chosen with $m\le v_p(q+1)\le m+e$. This freedom in depth allows even a class whose image in the common unramified Kummer quotient is zero.

In particular we can request **the entire finite group** at every pair before fixing $n$. The one point $nP$ then has a specified ordinary ideal in each single field whose marked *individual inert factors* realize every ordinary Artin value in the relevant tame slot. This addresses the possible cancellation of individual Artin values inside the fixed point-line identity of R2218 on any preassigned finite window.

There is also a version with two fixed multiples. After the preceding choice one more positive integer $n'$ can be chosen with the same congruences. On the intersection of the old marked supports with the new supports, the increase of multiplicity can be prescribed separately and nonnegatively at every selected factor; the increase at all other old factors is zero. The marked primes of the old support themselves do not change. In particular dividing the two ideals and keeping just the primes already in the first ideal gives exactly the selected factors with the prescribed increments. In the single slot the $e_\omega$-class of the remaining new support is the negative of the selected increase. This equality uses ordinary ideal classes and actual point denominators.

## The common cyclic quotient

Fix one pair $(p,m)$ during prime selection. Set $B=m+e$ and $D=2m+e+1$. Choose a generator $Q_B$ of $E[\pi^B]$ with $p^{B-m}Q_B=Q_m$. On the full division kernel of level $p^D$ consider two genuine homomorphisms: the Artin action in $A_m$ and the $e_\pi$-slot of the $p^B$-Kummer cocycle of $P$. Here the Hilbert class field used over $F_m$ is the quotient with Galois group $A_m$, and the reflected counterpart over the opposite division field is included. The fields are Galois as a compositum over $\mathbf Q$, by the natural even action on the ideal-class group and the conjugation interchange of the two slots.

Both homomorphisms remain surjective jointly onto their respective projections on this kernel. In the Hilbert case its intersection over $F_m$ with the full division field is abelian over $K$ since the latter is abelian over $K$. The quotient of $A_m$ giving that intersection must have trivial Cartan action. A tame scalar $-1$ acts on $A_m$ by minus one, so the quotient is trivial. In the Kummer case the restriction on the nonzero old residual Kummer class in the first slot is injective by the central scalar and inflation-restriction. The slot is nonzero: restriction to $K$ on the rational point is injective at odd $p$ modulo the Kummer lattice, and its two components are conjugate. If the rational point became divisible by $p$ over $K$, its division would descend by quadratic transfer modulo $p$. Surjectivity at level $p^B$ now follows from reduction and Nakayama for the one cyclic coefficient. The same claims hold with the fixed cyclotomic congruences at the other study primes.

Thus the joint image is a subgroup
$$
                 \mathcal H\ \subseteq\ A_m\oplus\langle Q_B\rangle
$$
surjective on both factors. The elementary subgroup theorem for a subdirect product of abelian groups gives a cyclic quotient of order $p^d$, $0\le d\le e$, with
$$
       \mathcal H=\{(a,yQ_B):\lambda(a)=y\bmod p^d\}                \tag{1}
$$
for a surjection $\lambda:A_m\to\mathbf Z/p^d$, including the zero map to the trivial group. Indeed project the elements $(0,yQ_B)$ to the second factor: their image is $p^d\langle Q_B\rangle$. The second coordinate modulo this image is well-defined by the first and is surjective. No linear disjointness between this unramified class field and the division-of-$P$ extension is assumed.

The joint image with the reflected pair of homomorphisms is the direct product of $\mathcal H$ and its reflection. Over $K$ the tame split Cartan acts: the first pair lies in the first tame character, and the reflected pair in the other, distinct tame character. Their primary groups split under these prime-to-$p$ idempotents. This assertion needs just the separate simultaneous variation of the two coordinates of (1) and the independent reflected pair; it makes no assertion that the two coordinates of (1) are independent.

## A rational Frobenius for an arbitrary specified class

Use the finite composite of the two Hilbert quotients, the full division field of level $p^D$, and the field of the $p^B$-divisions of the rational point $P$. In the base may also include the cyclotomic fields of the other distinct study primes to impose $q\equiv1$ modulo their desired powers. They are disjoint over $\mathbf Q$ from the preceding composite: every other study prime is good and distinct from $p$, the division fields are unramified there, the Hilbert quotients are unramified over their division fields, and the old point Kummer cocycle is unramified at those good places. Every nontrivial subextension of the product cyclotomic field is ramified at some prime of its specified conductor. Thus one can require $r\nmid q+1$ for each other study prime $r$.

The kernel $\mathcal T$ over the full division and other-cyclotomic base embeds in the abelian product of the four translation coordinates, so is an abelian $p$-group. The base scalar $\iota=-1$ in both CM slots, trivial on the other cyclotomic fields, acts by minus one on every coordinate. It is central in the rational division base group. Choose an order-two lift $\hat\iota$; for example a lift has square fixed by $\iota$ in $\mathcal T$, hence square one. Its centralizer maps isomorphically onto the whole base group. To see surjectivity, an arbitrary lift of a base element conjugates $\hat\iota$ to some $t\hat\iota$; multiplication of the lift by a suitable kernel element removes $t$ since multiplication by two is invertible. The kernel of this centralizer is zero by the same inversion. Choose the unique $p^B$-division of $P$ fixed by $\hat\iota$ in the affine fiber: starting at any division, this just amounts to translating it by half the translation of $\hat\iota$. The centralizer then fixes that division. A centralizer lift of any base element acting trivially on $F_m$ acts trivially on the Hilbert quotient over $F_m$, since its action there belongs to $A_m$ and centralizes inversion. This deals with offsets even when the prescribed squared Frobenius is nontrivial on $E[p^B]$.

For the desired $a\in A_m$, if $\lambda(a)\ne0$ put $t=v_p(\lambda(a))$ in $\mathbf Z/p^d$. Choose a unit $u$ with $p^t u=\lambda(a)\bmod p^d$. If $\lambda(a)=0$ put $t=d$ and take any unit $u$. Thus $0\le t\le e$. Put $h=m+t\le B$. Choose the scalar $s=1\bmod p^h$ in the full split Cartan with
$$
                             s^2=1+p^h u\bmod p^{h+m}.
$$
An odd-prime square root gives it and $D>h+m$. Let $\gamma_0$ be the centralizer lift of $sc$ in the full rational division base and of the identity on the other cyclotomic fields. Its square is trivial on the Hilbert quotient and fixes the chosen division of $P$. In $\mathcal T$ choose $g$ with first pair $(a,p^t uQ_B)$ by (1) and with reflected pair zero. For $\gamma=g\gamma_0$,
$$
                     \gamma^2=g(\gamma_0 g\gamma_0^{-1})\gamma_0^2 .
$$
The middle factor contributes zero in the *first* translation slots, since $\gamma_0$ interchanges the pairs. In particular at $\gamma^2$ the first Hilbert action is exactly $a$ and the first Kummer value at the chosen $p^B$-division is $p^t uQ_B$. The scalar in the reflecting action introduces no contribution from a zero reflected coordinate.

Chebotarev applied to $\gamma$ gives an inert rational prime $q$ with a compatible marking above it, outside all earlier primes. Its determinant on the full division field is $-s^2$, so
$$
        v_p(q+1)=h,\qquad (-q-1)/p^h=u\bmod p^m.                   \tag{2}
$$
Over $K_{(q)}$ the old good CM Frobenius is the scalar $-q$. Its residue primary in the first slot is $\langle Q_h\rangle$, $Q_h=p^{B-h}Q_B$. For a residue $bQ_h$ its finite $p^B$-Kummer coordinate at squared Frobenius, modulo the possible coboundaries, is
$$
                       ((-q-1)/p^h)bQ_B \bmod p^h\langle Q_B\rangle .
$$
This follows by dividing the residue once by $p^B$ in the angular-free elliptic Tate module. Reduction on the formal subgroup is uniquely $p^B$-divisible here. The calculated Kummer value $p^t uQ_B$ and (2) imply $b=p^t\bmod p^h$, since $h-t=m$. Thus the actual primary reduction of $P$ in this slot is **the fixed marker $Q_m$**. Rational Frobenius is $c$ on $E[p^m]$ and fixes $\bar P$, so its opposite component is $cQ_m$. The full primary component is $Q_m+cQ_m$. As $q$ splits over $K$ in $F_m$, squared rational Frobenius is the Frobenius over its selected prime in $F_m$. Its Hilbert action is the required $a$ with the arithmetic Artin convention. Reversing this convention merely requests $-a$ in the construction.

## Fixing all the multipliers and controlling the actual exponents

First select the finitely many distinct witnesses $q$ for all requests by the preceding argument. Let $d_q$ be the order of the prime-to-$p$ component of $\bar P\in E(\mathbf F_q)$ for the study prime attached to $q$. It divides $q+1$; by construction it is coprime to **all** study primes. An integer $n$ divisible by every $d_q$ and congruent to $1$ at the prescribed study powers therefore suppresses every unwanted component without changing any marker.

One can also control all intersection multiplicities simultaneously. At $q$ let $b_q$ be the positive formal valuation of $[p^m d_q]P$, which is nontorsion and reduces to the identity. Since $d_q\mid q+1$ it is a $q$-adic unit. On the unramified rational formal group at this odd $q>3$, multiplication by any integer $v$ on a nonzero formal point increases its parameter valuation by exactly $v_q(v)$, by the integral formal logarithm (or its convergent isometry on $q\mathbf Z_q$). Consequently the intersection multiplicity at the selected marked prime for $nP$ is
$$
                                 b_q+v_q(n).                        \tag{3}
$$
Here the marking field splits over $K$ at this prime, so its local valuation is the same. For each $q$, require $v_q(n)$ to be a sufficiently large nonnegative integer in the desired congruence class. The lower bound may include the $q$-part of any other $d_{q'}$. These exact valuations, divisibility by the parts of all $d_{q'}$ away from the selected primes, and the study congruences are compatible by elementary Chinese remaindering. This gives one $n$ for the whole list, and proves the assertions about the complete ordinary class spectrum and the actual weighted contributions. In particular no prior exclusion of primes at which $P$ has an unusually deep formal intersection was made.

For the two-multiple assertion put $n'=nC$. Choose $C\equiv1$ at every study power. Give it the desired valuation at every chosen $q$ and valuation zero at every other rational prime in the old diagonal supports of $nP$ for the finite window, outside the omitted set at the respective study prime. If an old support contains another study prime, require valuation zero there as already imposed. These prescriptions are compatible: the supports outside the selected primes are finite, and a selected $q$ cannot be on a diagonal at a different study prime or different depth for $nP$, by its exact rational reduction order. At a split rational prime, if both conjugate primes occur they are treated together; the selected primes themselves are all inert. The changed points still reduce to exactly the old torsion markers at every old place. Formula (3) for the increase applies at each such place, now to $C$ acting on $[p^m]nP$. Hence restricting the divisor quotient to the old support has exactly the asserted factors and exponents. The remaining new-support quotient is an effective ideal. By (1) of R2218 the old and new full ideals in the single-slot field have the same projected class, since $C\equiv1\bmod p^m$ and $p^m z_m(P)=0$. This proves the compensation assertion.

The fixed $n$ is chosen after the finite list of study pairs. At each such pair the total diagonal class still equals $\varphi(p^m)z_m(P)$, despite the presence of the full ordinary Artin spectrum among its individually marked inert factors. R2215 gives a genuinely horizontal supply of primitive inert supports for preassigned rational multiples on a positive-density set of study primes. The present construction gives full Artin control and controlled multiplicities on a preassigned finite set of study pairs. No bounded single multiplier giving that full control over infinitely many study primes, or upper bound on the original usual primary corank, follows here.
