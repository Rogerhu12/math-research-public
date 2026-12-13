# R2974 — An absolute deficit in the tame ray class length at every inert and split prime, with the identical support at all wild depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-absolute-deficit-in-the-tame-ray-class-length-at-every-inert-and-split-prime-with-the-identical-support-at-all-wild-depths.md)。以下保留全部证明正文。

# An absolute deficit in the tame ray class length at every inert and split prime, with the identical support at all wild depths

Let $K=\mathbf Q(\sqrt{-3})$, let $\mathfrak p\mid p$ have norm $q=p^f$, and let $R_a$ be its ray class field of conductor $\mathfrak p^a$. These are native subfields for $E:y^2=x^3+225$: at a split prime use the single matching CM division tower, and at an inert prime use the full division tower. Removing the scalar $\mu_6$ gives the indicated pure ray fields. Put
$$
 m=(q-1)/6,\qquad c=2-\log(4\sqrt3/\pi)>0,
 \qquad \Delta=\operatorname{Gal}(R_1/K).
$$
For **every** sufficiently large study prime, with the error tending to zero uniformly for the two possible residue degrees, the ordinary ideal class group satisfies
$$
 \operatorname{length}_{\mathbf Z_p}\operatorname{Cl}(R_1)[p^\infty]
 \le \frac{f(m-1)}{2}-(c+o(1))\frac m{\log p}.                       \tag{1}
$$
At split $p$ this forces more than half of all $m$ tame characters to have zero ordinary class component, by a margin $(c+o(1))m/\log p$. At inert $p$ it forces at least $(c+o(1))m/\log p$ zero geometric characters among all $m$, with characters counted over an unramified splitting ring. In particular the inert lower bound is $\gg p^2/\log p$. The same characters vanish through **every true wild depth**, and no character nonzero at depth one becomes zero later. For the genuine single-sided elliptic division field at split $p$, including its fixed old ramification, the identical support principle also holds; at least $(1/2-O_E(1/\log p))$ of all $p-1$ full tame characters there vanish at every depth.

These conclusions are class estimates on the given fields, uniformly in the study prime. They make no selection of the original residual CM character. In particular the original weight one acts nontrivially on the removed $\mu_6$.

## The ray splitting condition and its normalized Euler sum

The class number of $K$ is one, so its tame ray group is $(\mathcal O_K/\mathfrak p)^\times/\mu_6$, of order $m$ for $p>3$. The ray extension is totally ramified at $\mathfrak p$, its only ramified prime. In the original CM division field the action of an ideal on the specified torsion is the residue of its CM Hecke value. For ideals prime to the old and study conductors this value is a generator of the ideal up to a sixth root of unity, using the consistent CM orientation for $\mathfrak p$. Modulo $\mu_6$ this is exactly the pure ray Artin map. Its higher-depth version follows by reduction at $\mathfrak p^a$. Equality of the corresponding fields follows by Artin reciprocity or Chebotarev on the unramified ideals. At an ordinary prime the other embedding gives the conjugate single-sided assertion.

Let $M=R_1$. For real $s=1+\eta>1$ the Euler sum for $m^{-1}\log\zeta_M(s)$ at unramified primes is
$$
 \sum_{\mathfrak l\nmid\mathfrak p}\sum_{j\ge1}
 \frac{\mathbf 1_{\operatorname{Frob}_{\mathfrak l}^{\,j}=1}}
      {j(N\mathfrak l)^{js}} .
$$
In fact $m$ divided by the residue degree counts primes above $\mathfrak l$, and only multiples of that degree contribute. The total contribution from $\mathfrak p$ itself is $O(1/(mq))$ since there is one prime with norm $q$ in $M$. Drop the factor $1/j$ and the prime-power restriction to upper bound the unramified sum by the sum over all nonunit integral ideals in the trivial ray class. Each such ideal has a generator $\alpha\equiv1\bmod\mathfrak p$. The only unit in that residue class is $1$. As the Eisenstein integers are principal and the complex lattice of $\mathfrak p$ is a rotation of $\sqrt q\,\mathcal O_K$, every relevant $\alpha$ has $|\alpha|\ge\sqrt q-1$. The number of them with $T\le|\alpha|^2<2T$ is $O(T/q)$ for $T\ge q/4$, by disjoint disks of radius a fixed multiple of $\sqrt q$. Summing the dyadic shells gives, uniformly for $0<\eta\le1$,
$$
                \frac1m\log\zeta_M(1+\eta)\ll\frac1{q\eta}.            \tag{2}
$$
The lattice estimate includes composite ideals and uses no distribution theorem for primes.

## Counting representatives with the full Minkowski constant

Every ideal class of $M$ has an integral representative of norm at most
$$
       Z=\left(\frac4\pi\right)^m
          \frac{(2m)!}{(2m)^{2m}}\sqrt{|\operatorname{disc}M|}.
$$
Here the signature is $(0,m)$. The discriminant is exactly $3^m q^{m-1}$, since the relative extension is tame with one totally ramified prime of degree $m$. Stirling's estimate consequently gives
$$
                 \log Z=\frac{m-1}{2}\log q-cm+O(\log m).             \tag{3}
$$
Independently of the size of $Z$, the number of integral ideals of norm at most $Z$ is bounded by $Z^{1+\eta}\zeta_M(1+\eta)$. Take $\eta=q^{-1/3}$ in (2). Then $\log\zeta_M(1+\eta)=o(m)$ and $\eta\log Z=o(m)$. Inserting (3) and dividing by $\log p$ proves (1). In particular the negative term survives for every sufficiently large $p$ without a zero-free region, a regulator lower bound, or any assumption on class groups.

To count tame characters, tensor the finite $p$-class group with the unramified valuation ring containing the values of $\Delta$. The length over that ring is the old $\mathbf Z_p$ length, since an elementary factor of length $k$ becomes one factor of length $k$. As the order of $\Delta$ is prime to $p$, each nonzero geometric character summand contributes at least one to the length. Subtract (1) from $m$. This proves the two different support bounds, including the genuinely positive inert bound.

## Exact support in a tower with one totally ramified prime

We give the precise class group assertion used for propagation. Suppose $V/U$ is a cyclic $p$-extension with only one ramified finite prime, which is totally ramified; assume no archimedean ramification, as here. Write $G=\operatorname{Gal}(V/U)$. Then
$$
      (\operatorname{Cl}(V)[p^\infty])_G
               \ \simeq\ \operatorname{Cl}(U)[p^\infty]                 \tag{4}
$$
by ideal norm. To see this, take the Hilbert abelian $p$-class field of $V$ and its quotient field $W$ on which $G$ acts trivially on $\operatorname{Gal}(W/V)$. Now $\operatorname{Gal}(W/U)$ is a central extension of the cyclic group $G$ and is therefore abelian. At the unique ramified prime its inertia maps isomorphically to $G$, since $W/V$ is unramified and $V/U$ is totally ramified. Its fixed field is everywhere unramified over $U$ and $W$ is the compositum of this fixed field with $V$. Conversely, the Hilbert abelian $p$-class field of $U$ is disjoint from $V$ by total ramification, and after compositing with $V$ gives just such a quotient. This proves (4) with the stated canonical map by the functoriality of Artin symbols.

Each ray wild layer is obtained by cyclic $p$ steps with this ramification property. The tame group acts compatibly with every step since the whole tower is abelian over $K$. Formula (4) is equivariant. A nonzero finite $p$-module acted on by a $p$-group has nonzero coinvariants, also on each tame component after extending scalars and projecting by its integral idempotent. Thus tame support is identical at all levels. This applies also to the inert two-dimensional wild Galois group by filtering one cyclic step at a time. It asserts equality of supports, not equality of lengths before and after taking coinvariants.

For the whole split single-sided division field $D_1=K(E[\mathfrak p])$ of degree $n=p-1$ over $K$, the conductor–discriminant formula gives
$$
             |\operatorname{disc}D_1|\le q^{n-1}C_E^{\,n}.
$$
The old part of every character conductor is bounded by the fixed CM Hecke conductor; no ramification is present at the opposite prime above $p$. Since $D_1$ contains $R_1$ with degree six, its Euler factors at real $s>1$ give $\zeta_{D_1}(s)\le\zeta_{R_1}(s)^6$. Indeed the local degrees at each prime of $R_1$ have sum at most six after residue degrees are counted, and each residue norm is at least the old one. Thus the same small normalized logarithm holds at $1+q^{-1/3}$. The preceding representative count gives $v_p(h(D_1))\le(n-1)/2+O_E(n/\log p)$. The old inertia has finite prime-to-$p$ image in the CM unit group and hence does not ramify further above $D_1$. At the matching prime $\mathfrak p$, ordinary connected CM division is totally ramified of full local degree, for instance by its height-one Lubin–Tate module. Thus (4) applies to this full wild tower as well, proving its asserted all-depth estimate.

R2455 obtains a half bound for division in a lattice of elliptic points. In the companion two-curve project, R57 supplement 288 bounds the total faithful tame class length for two Gaussian curves by elliptic-unit and height methods. Here all characters, including imprimitive ones, are counted on the Eisenstein ray fields. The short Euler sum (2) retains a strict deficit of order $m/\log p$, which is essential for the inert nonzero count, and (4) keeps every vanishing component at all true wild levels.
