# R2630 — Quadratic and cubic study-prime shifts vanish together for the rank-two Fermat curve of parameter sixty-five

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-quadratic-and-cubic-study-prime-shifts-vanish-together-for-the-rank-two-fermat-curve-of-parameter-sixty-five.md)。以下保留全部证明正文。

# Quadratic and cubic study-prime shifts vanish together for the rank-two Fermat curve of parameter sixty-five

Let $E:x^3+y^3=65$, $K=\mathbf Q(\omega)$ with $\omega^2+\omega+1=0$, and $E^{(d)}$ denote the quadratic twist by $d$. In the notation of [R2626](R2626-eight-ninths-of-growing-cubic-radical-packets-vanish-at-the-actual-study-prime-of-a-fixed-rank-two-fermat-curve.md), there is a subset of natural density $1/10368$ in the rational primes, on a full-relative-density subset of which the following simultaneous assertion holds. There are $t=t(p)\to\infty$ old primes $q_i$ with $Q=\prod_i q_i=p^{o(1)}$ such that
$$
 \operatorname{Sel}_{p^\infty}\left(E^{(p\prod_i q_i^{e_i})}/K\right)=0
                      \qquad(e_i\in\{0,1\}),                                     \tag{1}
$$
and (1) of R2626 holds for these very same primes. For $d=\prod q_i^{e_i}$ the rational full $2$-Selmer group of $E^{(d)}$ has dimension two, with its two classes identified in $H^1(\mathbf Q,E[2])$ with the original point classes. Inserting $p$ into $d$ makes that full $2$-Selmer group zero.

In particular the native quadratic and both native cubic translates of the original weight-one slot have zero one-sided ray and unramified $p$-class group at *every* wild level, for the same fixed rank-two curve and the same positive-density set of primes. Inside $K(\sqrt[6]p)$ its usual $p^\infty$-Selmer group is supported on the trivial character and the two primitive characters of order six. The pure quadratic and cubic parts vanish on the full elliptic Selmer group. Equation (1) also implies
$$
 \operatorname{Sel}_{p^\infty}(E/K(\sqrt{q_1},\ldots,\sqrt{q_t}))
 \simeq
 \operatorname{Sel}_{p^\infty}(E/K(\sqrt{q_1},\ldots,\sqrt{q_t},\sqrt p)),       \tag{2}
$$
and the same for $\Sha[p^\infty]$, over both $K$ and $\mathbf Q$ as ground field. The additional quadratic characters in (1) vanish as full integral one-sided ray components after adjoining the old quadratic radicals to every original wild division level.

## The fixed cubic field has odd class number

The rational $3$-isogenous model $E':y^2=x^3+16\cdot65^2$ has two-division polynomial $x^3+260^2$. A root generates $F=\mathbf Q(t)$, $t^3=260$, since it is $-t^2$. We show $\operatorname{Cl}(F)/2=0$ by ideal relations.

The index of $\mathbf Z[t]$ in the full ring of integers is divisible by both $2$ and $3$. Indeed $t^2/2$ is integral (its cube is $8450$); also $(t^2-t+1)/3$ is integral, with polynomial $x^3-x^2+87x-2523$. Thus $|\operatorname{disc} F|\le 27\cdot260^2/36=50700$. Minkowski's bound for signature $(1,1)$ is $(4/\pi)(6/27)\sqrt{50700}<64$. At each of $2,5,13$ the valuation of $260$ is prime to three, so there is one totally ramified prime, whose class is zero modulo two. At $3$, $260\equiv-1\bmod9$ is a cube in $\mathbf Q_3$ and
$$
              3\mathcal O_F=\mathfrak a\mathfrak b^2,
 \qquad F_{\mathfrak a}=\mathbf Q_3,\quad F_{\mathfrak b}=\mathbf Q_3(\omega).
$$
Consequently $[\mathfrak a]=0$ modulo two. In the second factor $t=\omega^j u$ with $j=1$ or $2$ and $u\in\mathbf Z_3^\times$, $u^3=260$, $u\equiv2\bmod3$. It follows from $v_{\mathfrak b}(\omega^j-1)=1$ and $v_{\mathfrak b}(u-2)\ge2$ that $v_{\mathfrak b}(t-2)=1$.

For a prime $l\nmid2\cdot3\cdot5\cdot13$ of residue degree one we specify the prime ideal by the root $r=t\bmod l$. If $l\equiv2\bmod3$, there is a single such root. If $l\equiv1\bmod3$, the polynomial either splits or is irreducible. Among $l<64$ of the latter congruence class, other than $13$, the split primes are $7,37,43$; $19,31,61$ have no residue-degree-one factor, by the cube criterion $260^{(l-1)/3}\ne1\bmod l$. A degree-two ideal over an unramified $l$ with $l^2<64$ cannot add to the list, since the only possibilities are the listed ramified primes or the split prime $7$. Higher residue degrees also add nothing new.

The following table records actual absolute norms $|260-a^3|$. An entry $(l,r)$ for a split $l$ indicates the ideal where $t\equiv r\bmod l$. Every step uses only ideals killed on earlier rows and the primes above $2,5,13$ or $\mathfrak a$. The first-power occurrence of a new rational prime in the norm determines its residue-degree-one ideal uniquely for that row.

| $a$ in $t-a$ | absolute norm | class killed modulo two |
|---:|---|---|
| $6$ | $2^2\cdot11$ | $11$ |
| $-5$ | $5\cdot7\cdot11$ | $(7,2)$ |
| $2$ | $2^2\cdot3^2\cdot7$ | $\mathfrak b$, using $v_{\mathfrak b}(t-2)=1$ |
| $8$ | $2^2\cdot3^2\cdot7$ | $(7,1)$, then $(7,4)$ using $(7)$ |
| $1$ | $7\cdot37$ | $(37,1)$ |
| $10$ | $2^2\cdot5\cdot37$ | $(37,10)$, then the third prime over $37$ |
| $-6$ | $2^2\cdot7\cdot17$ | $17$ |
| $14$ | $2^2\cdot3^3\cdot23$ | $23$ |
| $-1$ | $3^2\cdot29$ | $29$ |
| $-3$ | $7\cdot41$ | $41$ |
| $-11$ | $37\cdot43$ | $(43,-11)$ |
| $-9$ | $23\cdot43$ | $(43,-9)$, then the third prime over $43$ |
| $17$ | $3^2\cdot11\cdot47$ | $47$ |
| $22$ | $2^2\cdot7^2\cdot53$ | $53$ |
| $-20$ | $2^2\cdot5\cdot7\cdot59$ | $59$ |

This exhausts the generators supplied by Minkowski and proves the claim without a class-number database.

## The full $2$-Selmer group and its two simultaneous local readings

The cubic-algebra description of a full $2$-descent embeds $\operatorname{Sel}_2(E'/\mathbf Q)$ in $F^\times/F^{\times2}$ with square norm; the descent function is $x+t^2$. At all good primes away from $2,3,5,13$ its valuations are even, either by unramifiedness or by the distinct roots of the separable defining polynomial locally. At $2,5,13$ the single prime has residue degree one, so square norm forces even valuation. At $3$ the parities at $\mathfrak a$ and $\mathfrak b$ agree. The kernel of this one possible parity coordinate has even valuations everywhere. Since $\operatorname{Cl}(F)[2]=0$, it consists of unit squareclasses. A unit of square norm has positive sign under the unique real embedding; the positive units modulo squares have dimension one by Dirichlet. Thus
$$
 \dim_{\mathbf F_2}\operatorname{Sel}_2(E/\mathbf Q)
   =\dim_{\mathbf F_2}\operatorname{Sel}_2(E'/\mathbf Q)\le2.
$$
The known two independent generators give equality, and $\Sha(E/\mathbf Q)[2^\infty]=0$. On $y^2=x^3-432\cdot65^2$ use the published basis $P=(129,567),\,T=(156,1404)$. The isogeny used here has odd degree. [Everest–Ingram–Stevens, Table 2](https://doi.org/10.1112/S1461157000000024)

Put $V=E[2]$, $J=K(\sqrt[3]{260})=\mathbf Q(V)$, with $\operatorname{Gal}(J/\mathbf Q)=S_3=\operatorname{GL}(V)$, and let $L$ be the simultaneous halving field of $P,T$ over $J$. Then
$$
                  \operatorname{Gal}(L/J)=V\oplus V.                             \tag{3}
$$
Indeed $H^1(S_3,V)=0$ by the normal subgroup of order three having zero invariants. The point classes remain linearly independent on $G_J$. Their joint homomorphism has $S_3$-stable image in $V\oplus V$. A proper image would be annihilated by some nonzero equivariant homomorphism to $V$, since the direct sum is semisimple; $\operatorname{End}_{S_3}(V)=\mathbf F_2$ and this would give a linear dependence. This proves (3).

Let $A_2=\mathbf Q(i,\sqrt2,\sqrt5,\sqrt{13})$. Splitting here ensures a positive study prime is a square in $\mathbf Q_2,\mathbf Q_5,\mathbf Q_{13}$, and we shall impose $p\equiv1\bmod9$ as well. The order of $\operatorname{Gal}(A_2/\mathbf Q)$ is $16$, and $A_2$ is disjoint from $J$ because its quadratics do not include $K$, the only quadratic field in $J$. Also $L\cap A_2J=J$. Indeed the $S_3$ action on the quadratic-radical group over $J$ is trivial, whereas $V\oplus V$ has no nonzero trivial quotient. Let $U/K$ be any elementary abelian cubic Kummer field containing $J$. Then $U/J$ has odd degree, and $L\cap A_2U=J$: any elementary $2$-subextension of $A_2U/J$ lies in $A_2J$. Consequently one may prescribe the cubic residue coordinates at $p$ subject only to splitting in $J$, independently of splitting in $A_2$ and the order-two halving reading in (3). Among the $16$ ordered pairs in (3), exactly $6$ are ordered bases of $V$. For such Frobenius, localization of $\operatorname{Sel}_2(E/\mathbf Q)$ at $p$ is the entire two-dimensional unramified plane, and its strict kernel at $p$ is zero.

## Simultaneous choice and the quadratic transversality

Take all the cubic conditions (3)–(4) of R2626. At $p$ add $[2]_p=-1$ in the additive cubic residue notation. This gives
$$
                  [260]_p=2[2]_p+[5]_p+[13]_p=0 ,
$$
so $p$ splits in $J$. The $2$-coordinate is independent of the previous cubic coordinates by its new support. Impose splitting at $p$ in $A_2$ and ordered-basis Frobenius in (3). The absolute rational density before specifying the old-prime symbols is therefore
$$
             \frac1{81}\cdot\frac13\cdot\frac1{16}\cdot\frac6{16}
                         =\frac1{10368}.                                         \tag{4}
$$
Here $[5]_p=1$ singles out one of the two prime ideals above a rational prime in $K$, as in R2626. The basis property is invariant under conjugation of the residue data.

Select the sequence of old primes by (3) of R2626, with the additional requirements $[2]_{q_i}=0$ and splitting in $A_2$. These restrictions are compatible by the same independence of Kummer coordinates and the disjointness of the cubic fields over $K$ from $A_2K$. At each such prime $[260]_{q_i}=1$, so Frobenius on $V$ is a $3$-cycle and $V^{G_{\mathbf Q_{q_i}}}=0$. The two directed incidence conditions linking each $q_i$ to $p$ have conditional probability $1/9$ independently after the fixed requirements (4). This follows from the individual Kummer coordinates of the two prime factors of $q_i$ in $K$ and (3). The finite-list diagonal argument in R2626 now provides $t\to\infty$ and $Q=p^{o(1)}$ on a full-relative-density set in (4). A fixed list of $t$ markers instead has density $1/(10368\cdot9^t)$.

Quadratic twisting leaves $V$ canonically unchanged. At $2,3,5,13$ the product $d=p^b\prod q_i^{e_i}$ is a local square, and it is positive at the real place. At active $q_i$ the local cohomology $H^1(\mathbf Q_{q_i},V)$ is zero by the Euler characteristic and self-duality. Away from these primes and $p$ the finite conditions are the same by good reduction and unramified twisting. If $b=0$ the condition at $p$ is unramified as well. Thus in this case the entire $2$-Selmer subspace is the original plane in $H^1(\mathbf Q,V)$. If $b=1$ the new condition at $p$ is transverse to the old unramified plane, by the ramified quadratic twist lemma at an odd prime of good reduction. For completeness, any global class satisfying the new conditions pairs locally to zero with the two original global point classes outside $p$, since the common finite conditions are self-orthogonal. Global reciprocity therefore places its $p$-localization in the orthogonal complement of their full unramified plane, namely the same plane. Transversality forces localization zero, so it belongs to the old strict group, which is zero by (3). This proves the claimed zero $2$-Selmer group. [Mazur–Rubin, Lemmas 2.10–2.11](https://doi.org/10.1007/s00222-010-0252-0)

## Moving from the auxiliary prime $2$ to the full study-primary group

The CM rank-zero converse at $2$ now gives $L(E^{(d)}/\mathbf Q,1)\ne0$ for every $d=p\prod q_i^{e_i}$. The conductor is $O(d^2)$; the complex period over $K$ is bounded below by a fixed positive multiple of $d^{-1}$, since the rational differential scales by $d^{-1/2}$ and the model discriminant has valuation six at each new prime. Torsion over $K$ has a uniform bound by reduction at fixed good primes, for example $7,11$. As in (7) of R2626, the CM rank-zero BSD formula and convexity for the rational $L$-function give the uniform bound
$$
                  |\Sha(E^{(d)}/K)|\ll_\epsilon d^{2+\epsilon}
                                        =p^{2+o(1)+\epsilon}.
$$
The $-3$ self-twist up to rational $3$-isogeny persists under every quadratic twist. A nontrivial $p$-primary part over $K$ would then have order at least $p^4$ by the rational alternating pairing and the two quadratic components. This proves (1), including vanishing over $\mathbf Q$. With the rank zero it gives vanishing at every precision, also for the mod-$p$ isogeny conditions used below, since large $p$ do not divide the bounded torsion. [Burungale–Tian, Theorem 1.1](https://annals.math.princeton.edu/2026/203-1/p01) [Burungale–Flach](https://arxiv.org/abs/2206.09874)

Let $F_m=K(E[p^m])$ and let $\lambda,\bar\lambda$ be the two residual CM slots of $E$, lifted on the tame part. Since $p\equiv1\bmod8$, the native quadratic character $\delta=(\lambda\bar\lambda)^{(p-1)/2}$ cuts out $K(\sqrt p)$. Indeed $\lambda\bar\lambda$ is the mod-$p$ cyclotomic character and $\mathbf Q(\sqrt p)$ is its unique quadratic subfield. The native angular cubic character $\theta=(\lambda/\bar\lambda)^{(p-1)/3}$ cuts out $K(\sqrt[3]p)$ by R2626. Thus both fields are contained in $F_1$, and their compositum over $K$ is cyclic of degree six.

Equation (2) follows by integral character decomposition of the prime-to-$p$ elementary quadratic group, ordinary local Kummer descent and restriction–corestriction, applied to (1). Taking each of the isogenous point groups gives the corresponding statement for $\Sha[p^\infty]$. In particular at $t=0$ there is no increase over $K(\sqrt p)/K$ or over $\mathbf Q(\sqrt p)/\mathbf Q$. The ranks over $K$ and $K(\sqrt p)$ agree. In fact $E(K(\sqrt p))=E(K)$ for all sufficiently large $p$ in (4): in these degree-four fields the possible torsion is uniformly bounded and its fixed division field for $E$ is unramified at the new $p$. Thus no new torsion occurs, and any $P$ upstairs has $2P\in E(K)$ by the torsion-valued Galois difference. Its halving field is unramified at $p$ by good reduction there, so $P\in E(K)$. The identical argument in degree three using R2626 gives $E(K(\sqrt[3]p))=E(K)$. Every proper intermediate field of $K(\sqrt[6]p)/K$ consequently has the original point group.

For the integral division-field statement set $D_2=K(\sqrt{q_i}:1\le i\le t)$. Denote its quadratic characters by $\xi_e$. For each $e$ the slot
$$
                  z=\lambda\delta\,\xi_e
$$
in $F_m D_2$ has zero one-sided pro-$p$ ray group allowing arbitrary ramification above $\pi$, hence zero ordinary $p$-class group. The conjugate slot has the same vanishing with $\pi,\bar\pi$ interchanged. Indeed over $D_2$ both CM characters of the twist are multiplied by $\delta$, a change that fixes the determinant and hence $\delta$ itself. This gives the same full division fields over $D_2$ at every precision. The two respective inertia exponents at $p$ for $z$ are $1+(p-1)/2,(p-1)/2$; neither is $0$ or $1$ for large $p$. Local Euler characteristic and the differential of $[\pi]$ give the unrestricted and zero local conditions at the indicated two places. A nonzero tame component of the one-sided ray group would give an equivariant mod-$p$ quotient by Nakayama for the wild $p$-group. It would descend by inflation–restriction to a nonzero isogeny Selmer class over $K$, since the decomposition at the forbidden place has nontrivial tame inertia and the other finite inertia groups away from $p$ have order prime to $p$. This contradicts (1). The two pure cubic slots over $F_m$ follow from R2626 at the same primes. We may also adjoin the old cubic radicals to the quadratic argument, or the old quadratic radicals to R2626's cubic argument: the same residual descent over $K$ applies to the inflated characters since these additional extensions are abelian of order prime to $p$. Thus the two families of conclusions can literally be read in the same $F_mK(\sqrt[6]{q_i}:i\le t)$.

Finally, in the cyclic degree-six extension $K(\sqrt[6]p)/K$, decompose the usual Selmer group in both CM slots. The order-two eigenspace is the quadratic twist from (1); the two order-three eigenspaces are the cubic twists from R2626. The only remaining possible contributions are the original eigenspace and the two order-six eigenspaces. This identifies which of the actual sextic directions the argument controls. It does not bound the original rank-two eigenspace at the study prime.
