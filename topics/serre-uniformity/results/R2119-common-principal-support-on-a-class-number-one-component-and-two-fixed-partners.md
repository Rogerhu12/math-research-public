# Common principal systems at a class-number-one component, including the Gaussian component

Let $p$ be sufficiently large, $X=X_{\rm ns}^+(p)$, and let $P\in X(\mathbf Q)$ specialize at the multiplicity-one supersingular leaf of invariant $x$. Write $\mathcal F(P)$ for the support of $P$ minus a cusp modulo torsion as in [the common support theorem](R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md). Let $K$ be an imaginary quadratic field of class number one, of fundamental discriminant $-D$, inert at $p$, and $P_K$ its rational maximal-order CM point with canonical marking. Assume
$$
                              x\equiv j(P_K)\pmod p .
$$
In particular this includes $x=1728$, $p\equiv3\pmod4$, with $K=\mathbf Q(i)$, and $x=8000$, $p\equiv5\pmod8$, with $K=\mathbf Q(\sqrt{-2})$.

**Theorem (proved).** For every odd $s^v\Vert p-1$ with $s$ prime, every $1\le j\le v$ and every unordered principal inertia label of order $s^j$, the intersection
$$
                       \mathcal F(P)\cap\mathcal F(P_K)
$$
contains $\gg\sqrt p/\log p$ geometric systems at this label. It contains $\gg\sqrt p$ at each such label if $s\ge A\log\log p$ for an absolute constant $A$. Altogether there are at least
$$
                    \gg\sqrt p\frac{(\log p)^2}{\log\log p}            \tag{1}
$$
common systems of odd prime-power principal type whenever the odd part of $p-1$ is $\ge p^c$ for some fixed $c>0$, with the implied constant allowed to depend on $c$. This includes both displayed special cases. Every system counted satisfies
$$
                     L'(f,1)L(f\otimes\chi_{-D},1)\ne0 .
$$
All constants can be uniform over the nine fields. Equal reduction is the only comparison of the two sources used in this theorem.

## 1. Exact conductor columns and their reduction

Write $w=|\mathcal O_K^\times|/2$, $\chi=\chi_{-D}$ and $Z_m$ for the sum of all conductor-$m$ CM points of $K$ with canonical markings, one per class, for $m$ prime to $2Dp$. Thus $Z_1=P_K$, and for $m>1$
$$
              h_m=\deg Z_m=\frac{m}{w}\prod_{q\mid m}
                                      \left(1-\frac{\chi(q)}q\right),       \tag{2}
$$
with $q$ prime. For $l\nmid2Dp$ prime, $u_l=l-\chi(l)$, the relations are
$$
 T_lZ_1=(1+\chi(l))Z_1+w Z_l,
 \qquad T_lZ_m=(1+\chi(l))Z_m+Z_{lm}\quad(m>1,\ l\nmid m),
$$
$$
                 T_l Z_m=\frac{h_m}{h_{m/l}}Z_{m/l}+Z_{lm}
                   \qquad(l\mid m).                                   \tag{3}
$$
Here $h_1=1$. For example, in the CM lattice description the invertible norm-$l$ ideals supply the horizontal isogenies when $l\nmid m$. Each conductor-$lm$ curve has a unique ascending kernel, so every descending target occurs once when the source units are only signs. At conductor one the same fact and the $w$ source automorphisms modulo signs give the first formula. When $l\mid m$ there is one ascending line on each source, and extension of ideal classes to conductor $m/l$ is surjective with constant fibres. These descriptions follow also by inspecting index-$l$ overlattices of a rank-two local lattice. All the isogenies transport the indicated marking. In particular there is an integral polynomial $U_m$ in good operators with
$$
                             U_mP_K=wZ_m \qquad(m>1),
$$
by induction in (3). Only primes dividing $m$ are used.

Let $M$ satisfy $4DM^2<p$. All reductions in the columns $Z_m$ with $1<m\le M$ are nonspecial, pairwise distinct within each column and disjoint from the other columns. Here is the application of the cyclic generator argument of [the CM orbit theorem](R2119-simultaneous-separation-of-all-small-cm-traces-at-inert-primes.md). Generators of the free rank-one $\mathcal O_K/m$-module $E[m]$ on the initial curve give cyclic subgroups after quotienting the generators by $(\mathbf Z/m)^\times$. Such a subgroup gives conductor exactly $m$, since the multiplier order of the enlarged lattice is $\mathbf Z+m\mathcal O_K$: locally the generator may be made $1$ by an $\mathcal O_K$-unit at each prime of $m$. There are $m\prod_{q\mid m}(1-\chi(q)/q)=w h_m$ such subgroups, and every orbit of the units modulo signs has size $w$. On reduction, comparison of any two such targets at degrees $m'\le m$ by an isomorphism gives an endomorphism of degree $mm'$ commuting with $\mathcal O_K$ by [the CM orbit theorem](R2119-simultaneous-separation-of-all-small-cm-traces-at-inert-primes.md) §1. It kills the first subgroup and therefore the whole $m$-torsion. Hence $m=m'$ and the two kernels are related by a unit as in §2 there. The same argument with a target automorphism gives only signs. This proves the assertions, since we have accounted for $h_m$ different targets already.

For the Brandt pairing of geometric columns
$$
                      (a,b)_w=\sum_z w_z a_z b_z
$$
it follows that $(\overline{Z}_m,\overline{Z}_n)_w=h_m\delta_{mn}$ for $1<m,n\le M$ under consideration. The bar denotes the sum of geometric good reductions. By the full specialization theorem [on individual tame targets](R2119-the-full-supersingular-relation-for-tame-isogeny-targets.md), the same formal Hecke polynomial applied to either source gives identical columns of reductions.

## 2. An integral diagonal Gram matrix

For each odd prime $s\mid p-1$ choose distinct odd primes $l,r$ not dividing $Ds$ such that
$$
                         s\nmid u_l(u_l+1)u_r(u_r+1).
$$
Only a bounded set of primes is needed, independent of $p,s$. Indeed one may start with any fixed pair prime to $2D$ and replace it for the finitely many bad $s$. Here $s\nmid D$: for $D=4,8$ this is immediate and for the remaining fields $D$ is a prime congruent to three modulo four, with $\chi(p)=(p/D)=-1$. Thus one may choose replacements with $l,r\equiv1\bmod D$, $l,r\equiv2\bmod s$ by Dirichlet's theorem. This gives $u_l,u_r\equiv1\bmod s$. Also $s\nmid w$ by inertness. For the Gaussian case one can explicitly take $3,5$ when $s\ge7$, $5,17$ when $s=3$, and $7,11$ when $s=5$.

Take a fixed integer $F$ divisible by $2D$ and all the chosen primes. Choose $R=c_0\sqrt p$ with $c_0>0$ so small that $4DM^2<p$ for $M=\max(l^2,r^2)R$ for every pair used. Write $B_l=T_l-l-1$. For $1<m\le R$, $(m,F)=1$, (3) gives
$$
            B_l^2 Z_m=u_l(u_l+1)Z_m-(u_l+l+1)Z_{lm}+Z_{l^2m}.
$$
Hence the two lists $B_l^2 U_m P$ and $B_r^2 U_n P_K$ give the following **integral** Gram matrix of their geometric reductions:
$$
 \boxed{\displaystyle
         (\overline{B_l^2 U_mP},\overline{B_r^2 U_nP_K})_w
                  =w^2u_l(u_l+1)u_r(u_r+1)h_m\delta_{mn}.}            \tag{4}
$$
Indeed the only possible common conductor is $m=n$, by the coprimality with $F$ and $l\ne r$. The left list lies in $B_l I$ for a fixed $l$ and the right list in $I^2$, as allowed by the common-support pairing criterion ([component pairing bound](R2119-component-pairings-force-common-support-at-every-inertia-label.md)). On restricting the indices to $s\nmid h_m$ this matrix has full rank modulo $s$. By that criterion each order $s^j$, $1\le j\le v$, contributes at least $\varphi(s^j)/2$ times the number of retained indices in common systems. These systems are equidistributed among the unordered labels of that order by Galois conjugacy, since both characteristic-zero supports are rational and the trace of a tame generator distinguishes the labels. The period implication is [the CM derivative theorem](R2119-inert-cm-traces-force-many-simple-derivatives-at-each-inertia-order.md) §2.

## 3. Counting the conductors and summing the orders

Here are details of the uniformity in $s$. First restrict to prime $m=q$. For each fixed $s$ the simultaneous conditions $q\equiv1\bmod D$, $q\equiv2\bmod s$ give $\gg_s R/\log R$ primes by the prime number theorem in progressions, and $s\nmid h_q$. For all sufficiently large $s$ uniformly it suffices to discard the primes $q\equiv\pm1\bmod s$. When $s\le\sqrt R$, Brun–Titchmarsh bounds the number discarded by $8R/((s-1)\log R)$, and otherwise the elementary bound is $O(\sqrt R+1)$. Excluding the fixed divisors of $F$ costs only $O(1)$.

Next use all $m$ prime to $F$. By (2) the unwanted integers are contained among multiples of $s^2$ and multiples of primes $q\equiv\pm1\bmod s$. Their proportion is bounded above by
$$
 \frac1{s^2}+\sum_{q\le R,\ q\equiv\pm1\bmod s}\frac1q
             \ll \frac{1+\log s+\log\log R}{s}.
$$
Indeed sum over the two integer progressions up to $s^2$ and use partial summation with Brun–Titchmarsh thereafter, where $\log(t/s)\ge(\log t)/2$. This is less than $\varphi(F)/(2F)$ when $s\ge A\log\log p$ with $A$ a sufficiently large fixed constant and $p$ sufficiently large. This proves both uniform per-label estimates.

Finally put $L=\log p$ and assume the odd part of $p-1$ is at least $p^c$. Summing $\varphi(s^j)/2$ over $1\le j\le v$ gives $(s^v-1)/2$. If the factors with $s<A\log L$ contribute at least $cL/2$ to the logarithm of the odd part, one of these powers is at least $\exp(cL/(2A\log L))$, and the prime-index estimate more than suffices for (1). Otherwise the factors with $s\ge A\log L$ contribute at least $cL/2$. Among those, the powers $s^v\le c_1 L$ contribute $\le\sum_{q^k\le c_1L}\log q\le cL/4$ by Chebyshev for sufficiently small $c_1>0$. On the remaining powers use $x-1\gg_c(L/\log L)\log x$ for $x>c_1 L$. Thus their sum of $s^v-1$ is $\gg_c L^2/\log L$, giving (1).

## 4. One field at all components when $p\equiv5\pmod8$

Take $K=\mathbf Q(\sqrt{-2})$, always inert here. At $8000$ the theorem applies. At any other rational invariant there are at least $h(-4p)/6$ common **toric** systems with this same CM point.

Indeed in the notation of [the common support theorem](R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md) §2 the exact 2-part $n$ of the class number is two. The unique ramified prime above two in $\mathbf Q(\sqrt{-p})$ has class the nontrivial element $x$ of the 2-part, since a norm-two generator is impossible for $p>8$. Its action on rational vertices sends $a=(x^u,v)$ to $xa$, equal to the same geometric vertex precisely when $xa=x/a$, equivalently $v=1$. This singles out just one vertex. It is $8000$: the CM endomorphism $\sqrt{-2}$ reduces to a self-isogeny of degree two, whose kernel is Frobenius-stable by conjugation up to sign. The rational order is maximal and this is its unique rational line at two. Thus the CM source has $v=1$ and each other vertex has $v\ne1$. For every inverse pair $\chi$ on the odd group with $\chi(v)\ne1$ the two ideals of [the common support theorem](R2119-one-cm-trace-with-large-common-support-for-every-rational-source.md) §2 have orders zero and one. Their pairing rank is one since $n=2$. There are at least $m/3=h(-4p)/6$ such inverse pairs, as asserted.


## 5. The Gaussian field for all rational sources

For $p\equiv3\bmod4$, this theorem on the Gaussian leaf and [the Gaussian partner theorem](R2119-the-gaussian-period-meets-every-nongaussian-residual-block-of-a-rational-source.md) off it give the same **fixed** partner $P_{\mathbf Q(i)}$ for every rational source. At the Gaussian leaf the odd part of $p-1$ is $(p-1)/2$, so (1) applies. Off it the dyadic bound is at least $h(-4p)\varphi(2^{v_2(p+1)})/18$. Both cases give $p^{1/2-o(1)}$ common systems by the class number bound, as do the two cases of §4.
