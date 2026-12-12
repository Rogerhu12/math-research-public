# R2377 — Uniform primitive nonvanishing above arbitrary regular tame layers and their exact primary orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-uniform-primitive-nonvanishing-above-arbitrary-regular-tame-layers-and-their-exact-primary-orders.md)。以下保留全部证明正文。

# Uniform primitive nonvanishing above arbitrary regular tame layers and their exact primary orders

Write $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Use the regular split primes of [the coherent toric form](../notes/2026-12-12-the-coherent-quadratic-toric-form-on-all-regular-split-auxiliaries-and-its-exact-two-prime-test-for-the-original-selmer-group.md): $t$ good, $6r\mid t-1$ and $r\nmid\#E(\mathbf F_t)$. For all sufficiently large study primes $r$ outside a relative density zero set take one prime $q$ from [the cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md), with order-$r$ character $\chi$ and genuine augmentation order
$$
            w\le r-2-(1-o(1))\sqrt r.
$$
In fact any regular $q$ with $w<r-1$ suffices. The uniformity below includes arbitrarily many other prime factors and arbitrarily high order at each fixed such $r$.

Let $\psi$ be **any** anticyclotomic ring class character of order $r^m$, $m\ge1$, of squarefree conductor supported on regular primes $S$ disjoint from $q$. Use its actual conductor, so it ramifies everywhere on $S$. Put $h=r^{m-1}$, $n=h(r-1)$, and for $a\in\mathbf F_r^\times$ use
$$
                 \theta_a=\psi\chi^a .
$$
Write $F_a/K$ for the field cut out by $\theta_a$, $F_-/K$ for the common field cut out by $\psi^r$, and $L_a,L_-$ for the respective fixed fields of complex conjugation. With $R_D=\operatorname{Res}_{D/\mathbf Q}E$ define
$$
             B_a=\ker(R_{L_a}\xrightarrow{N}R_{L_-}).
$$
The kernel is connected of dimension $n$, since geometrically the map sums disjoint blocks of $r$ coordinates.

**Theorem.** There are an even integer $d\le hw$ and a nonzero polynomial $P\in\mathbf F_r[X]$ of degree at most $\lfloor d/h\rfloor$ such that for every $a$ with $P(a)\ne0$ both individual type-one critical values for every primitive conjugate of $\theta_a$ are nonzero. Moreover
$$
       \operatorname{rank} B_a(\mathbf Q)=0,\qquad
       \#\Sha(B_a/\mathbf Q)<\infty,\qquad
       \Sha(B_a/\mathbf Q)[r^\infty]\simeq(\mathbf Z/r)^d.        \tag{1}
$$
Here and below $\Sha$ is the usual group. No nonvanishing at lower levels is assumed. At most $w$ indices are excepted, even when $m$ and $S$ depend on the initial prime. If $m\ge2$ these are genuinely different lifts as fields: equality would identify the two characters up to a unit power, necessarily one modulo $r^m$ by restriction to the $S$-coordinates. The same argument in fact works for $m=1$.

## Weighted specialization of the single integral sum

Take the unaveraged integer toric sum for the fixed quaternionic vector at conductor $q\prod_{t\in S}t$. Label its terms by the exponents of $\psi,\chi$ in $\zeta=\zeta_{r^m},\zeta^h$, respectively. With integer representatives in $[0,r^m)$ and $[0,r)$ this gives
$$
 A(T,Y)=\sum c_{ij}(1+T)^i(1+Y)^j=\sum b_{ij}T^iY^j.
$$
The conductor trace of the coherent toric form, applied down to the nonempty conductor $q$, gives
$$
           \operatorname{ord}_Y\big(A(0,Y)\bmod r\big)=w .
$$
Indeed each removed prime gives the factor $a_t-[\mathfrak t]-[\mathfrak t]^{-1}$ on the old classes, a unit with augmentation $a_t-2$ modulo $r$. Reduction of exponents modulo $r$ only changes powers of $Y$ of degree at least $r$. This projection forgets the whole $S$-label, even if the local orders in $\psi$ differ.

Set
$$
 d=\min_{r\nmid b_{ij}}(i+hj),\qquad
 P(X)=\sum_{i+hj=d}\bar b_{ij}X^j .
$$
Then $d\le hw<n$ and $P\ne0$ because each $j$ occurs at most once in this initial form. For $\varpi=\zeta-1$ the specialization $Y=(1+\varpi)^{ha}-1$ has first term $a\varpi^h$ modulo $\varpi^{h+1}$ by the characteristic-$r$ power identity and $v_\varpi(r)=n$. Thus
$$
  v_\varpi A(\varpi,\zeta^{ha}-1)=d \quad\text{if }P(a)\ne0.     \tag{2}
$$
The same is true of every cyclotomic conjugate. All these characters ramify at every prime used. The split local calculation of the cardinality formula applies to every nontrivial tame local character: the squared Gauss integral is $t/(t-1)^2$. The squared ring class denominator is $\prod_{t\in S\cup\{q\}}(t-1)^2/9$. Consequently the normalized Rankin value is the absolute square of the specialized sum times $c/(q\prod_{t\in S}t)$ for the same fixed nonzero algebraic constant $c$ as at one prime. The old local characters are trivial since they are unramified of odd order at nonsplit places. This proves the claimed nonvanishing by Waldspurger and the CM factorization, and gives the exact valuation after taking a full orbit product. The constants are units above all sufficiently large $r$ independently of $S$.

## The integral top factor and all its local corrections

Fix a successful $a$. Over $K$ let $s$ generate $\operatorname{Gal}(F_a/K)$. The twisting lattice of $B_a$ is
$$
  J=\ker(\mathbf Z[C_{r^m}]\to\mathbf Z[C_h])
       =(s^h-1)\mathbf Z[C_{r^m}]\simeq\mathbf Z[\zeta].
$$
Indeed the annihilator of $s^h-1$ is generated by $\Phi_{r^m}(s)$. The endomorphism algebra over $K$ is the centralizer of this cyclic action in $M_n(K)$, hence $K(\zeta)$ by coprimality of the discriminants. The integral action already contains its full integer ring $\mathcal O_K[\zeta]$. The torsion fields over $K$ are abelian, for the action commutes with this rank-one CM structure (also by splitting over the cyclic field and using CM for $E$). Artin formalism gives precisely the product of the primitive Rankin values for $B_a/K$. Thus the rank-zero CM theorem of [Burungale and Flach, Theorem 1.2 and Corollary 6](https://arxiv.org/pdf/2206.09874) gives finiteness and BSD over $K$. Restriction and corestriction give finiteness over $\mathbf Q$ as well, since the restriction kernel on $\Sha$ is killed by two and the two-torsion is finite.

The determinant of the action on $J$ is one since it has odd order. Taking any integral basis over the splitting field gives the product differential volume at the complex place and a descended top form. At places above $r$ the splitting field is unramified and this form generates the determinant of Néron differentials, by unramified base change. Hence the BSD period divided by $\Omega(E/K)^n$ is an $r$-unit as in the cardinality formula. Also $E(F_a)[r]=0$: otherwise the $r$-group acting on it has nonzero fixed space, whereas $E(K)[r]=0$ for large $r$. The variety and its dual split as $E^n$ over $F_a$, proving the required torsion assertions.

At an added place with inertia order $r^k$ put $b=r^{m-k}$, so $1\le b\le h$. The torsion in inertia cohomology on the $r$-adic Tate module is
$$
 H^1(\langle s^b\rangle,T_r E\otimes J)
        =(T_r E\otimes J)/(s^b-1)(T_r E\otimes J).
$$
The remaining inertia contributes torsion-free cohomology in inflation–restriction and the cyclic norm vanishes on $J$. This quotient is killed by $r$ since $v_\varpi(\zeta^b-1)=b<n$. Frobenius commutes with the inertia quotient over $K$ and its action on the residual lattice factor is unipotent. On the $E[r]$ factor it has no eigenvalue one by regularity. Thus the geometric $r$-component group has no rational invariants, exactly the local correction needed for BSD. At all other places unramified splitting leaves only the fixed old component primes.

The orbit product in (2) now gives $v_r\#\Sha(B_a/K)=2d$, using residue degree one in $\mathbf Q(\zeta)$. The componentwise CM map $\sqrt{-3}$ identifies the two quadratic descent parts up to a power of three. This gives $v_r\#\Sha(B_a/\mathbf Q)=d$. The real subfield $K(\zeta)^+$ acts over $\mathbf Q$ by its full integer ring and $r$ is totally ramified there of degree $n$: the inertia subgroup on $\zeta$ alone maps isomorphically onto its Galois group. Since $d<n$, this proves the elementary assertion.

Finally $s^h-1$ identifies the permutation lattice modulo the block diagonals with $J$, and $1+s^{-h}$ is a unit on $J$. Hence $\sqrt{-3}(s^h-s^{-h})$ defines a symmetric isogeny $B_a^\vee\to B_a$ over $\mathbf Q$ of degree a power of three, using the product polarization to form the quotient. Both factors change sign under conjugation and under adjunction. Cassels–Tate duality therefore gives a perfect alternating pairing on the finite $r$-primary group. This proves evenness and completes (1). The argument gives a uniform supply of finite top factors. It leaves the original lower-field obstruction in place.
