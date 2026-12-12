# R2279 — Ordinary class number growth in all but two top cyclic directions and a line of true unit norms at equality

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-ordinary-class-number-growth-in-all-but-two-top-cyclic-directions-and-a-line-of-true-unit-norms-at-equality.md)。以下保留全部证明正文。

# Ordinary class number growth in all but two top cyclic directions and a line of true unit norms at equality

Let $p$ be a sufficiently large split study prime of [R2256](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md) for $E:y^2=x^3+225$ over $K=\mathbf Q(\sqrt{-3})$. Write $F$ for one residual CM field and $\Delta=\mathrm{Gal}(F/K)$ with scalar character $\beta$. Take **any** $d$-dimensional subspace $D$ of the residual strict space, with $d\ge3$. Form the compositum $Y/F$ of its strict cyclic fields $M_x$, with $V=\mathrm{Gal}(Y/F)=D^\vee$ in fixed coordinates. Put $k=\mathbf F_p$, $P=\mathrm{Cl}(Y)[p^\infty]$, and write $I$ for the augmentation ideal of $\mathbf Z_p[V]$. Let $\omega\in\bigwedge^2 V$ represent the square compact pairing on $D$, after a choice of its one-dimensional target. Denote the order of the ordinary $p$-class group of a field $A$ by $h_p(A)$. Put
$$
         w=\binom d2-\mathbf1_{\omega\ne0},\qquad
                      n_d=(p^d-1)/(p-1).
$$

For every line $\ell\subset V$ the top extension $Y/Y^\ell$ is cyclic of degree $p$ and
$$
 \frac{h_p(Y)}{h_p(Y^\ell)}\ge p^{w-2}.
                                                                    \tag{1}
$$
For all but at most two of the $n_d$ lines the ratio is at least $p^{w-1}$. There is at most one exception when the rank of $\omega$ is different from two. Two different exceptions must span the unique supporting plane of the rank-two bivector $\omega$.

If equality occurs in (1) at $\ell$, the cubic elliptic unit $\varepsilon_3$ normalized modulo $p^d$ as in R2274 is a **norm of an ordinary unit from the entire degree-$p^{d-1}$ field $Y^\ell$**. Its $p$-th power is a norm of an ordinary unit from $Y$, and its full joint norm obstruction has order exactly $p$. In each of the $n_{d-1}$ fields $M_x$ with $x(\ell)=0$, this gives an actual unit norm also for the original representative of R2256. This gives a positive arithmetic test involving two ordinary class numbers, independent of any assumption on a Bogomolov multiplier or on higher augmentation powers. For $d=3$ and $\mathrm{rank}(\omega)=2$, all the top ordinary class numbers are nondecreasing, with a factor at least $p$ in every direction except possibly two. Equality yields a projective line of $p+1$ genuine unit norms, and two equalities force two distinct such lines with their intersection at the radical of the square compact pairing. For $d=3$ and $\omega=0$ all top steps gain at least a factor $p$. Nonzero usual $\Sha(E/\mathbf Q)[p]$ gives enough residual strict classes to apply these assertions to a three-dimensional subspace by R2249.

## The square coinvariants in any dimension

Let $e_j$ be the tame idempotent of $\beta^j$ and $W=e_2(P_V)$. The construction in [R2263](../notes/2026-12-12-one-simultaneous-norm-and-the-split-prime-formula-for-the-cubic-class-conic.md), equations (3)–(5), gives
$$
                   W=\bigwedge^2V/k\omega.                          \tag{2}
$$
Here $k\omega=0$ if $\omega=0$. To check equality of the kernel in general dimension, the compact Heisenberg lifts for each $\kappa_2(x,y)=0$ show that the corresponding $x\wedge y$ factors through the commutator surjection $\rho:\bigwedge^2V\to W$. These isotropic decomposable forms span the hyperplane annihilating $\omega$ if it is nonzero, and all of $\bigwedge^2D$ if it is zero. Indeed in a symplectic basis with additional radical vectors all off-diagonal wedges already vanish on $\omega$. Differences of the diagonal symplectic wedges are spanned by $(x_i+x_j)\wedge(y_i-y_j)$ and off-diagonal wedges. This shows $\ker\rho\subset k\omega$.

If $\omega\ne0$ and this kernel were zero, any $x\wedge y$ of nonzero pairing would factor through $\rho$. Push the central quotient of the unramified tower over $F$ over $V$ along this equivariant functional on its square class group. As in [R2268](../notes/2026-12-12-the-exact-minimum-number-of-split-primes-in-the-joint-norm-conic.md), the result has exponent $p$ because the $p$-power map factors through the downstairs class group, whose square component is zero. The preimage of the radical of $x\wedge y$ is central elementary abelian. Quotient its tame-stable complement to the central kernel there to obtain the Heisenberg group on the specified two coordinates. The local images above the study and old places have trivial translations and trivial central Frobenius, because the local tame decomposition group has nontrivial square character and the extension is unramified over $F$. Thus it is the compact Heisenberg lift, contradicting the nonzero compact pairing. This argument applies to any chosen subspace $D$. It proves (2).

## All relations in the third augmentation layer

Set $T=e_3(IP/I^2P)$. It is killed by $p$, since $(1+(v-1))^p=1$ implies $p(v-1)\in I^2$ for every $v\in V$. Multiplication gives a surjection
$$
             \mu:V\otimes W\longrightarrow T,\qquad
                   v\otimes\bar c\longmapsto(v-1)c\bmod I^2P.       \tag{3}
$$
The long exact homology sequence for $IP\to P\to P_V$ identifies its kernel with the image of $e_3H_1(V,P)$ in $e_3H_1(V,P_V)=V\otimes W$, as the connecting map has the formula (3). Tensor products of $k$-spaces are over $k$.

Let $J$ be the image of
$$
 \bigwedge^3V\longrightarrow V\otimes W,\qquad
 u\wedge v\wedge z\longmapsto
 u\otimes\overline{v\wedge z}-v\otimes\overline{u\wedge z}
                      +z\otimes\overline{u\wedge v}.                \tag{4}
$$
Then
$$
           J\subset\ker\mu,\qquad \dim((\ker\mu)/J)\le1.            \tag{5}
$$
Indeed the full joint unit norm sequence of [R2274](../notes/2026-12-12-a-smooth-cubic-norm-conic-forces-a-bogomolov-multiplier-in-the-ordinary-hilbert-class-field.md), equation (2), gives the exact quotient of $e_3H_1(V,P)$ by the image of $\bigwedge^3V$ as the cyclic cubic unit norm quotient. The image of that exterior cube after passage to $V\otimes W$ is (4). In the relative Weil group, ordering three lifts in the two possible ways gives the generator with the three commutator classes as in R2268, equations (5)–(6). Equivalently the alternating bar three-cycle capped with the extension factor set gives the three signed commutator coefficients in (4). Therefore (5) follows, even if the whole joint unit norm quotient has order larger than $p$.

We record two linear facts. The contraction map from $V^\vee$ of a nonzero exterior three-vector $r$ has rank at least three. Its kernel consists of the forms whose annihilating hyperplanes support $r$, so the dual of the quotient by the kernel is the minimal subspace supporting $r$. Consequently (4) is injective. If its value were zero all contractions of $r$ would belong to $k\omega$. Furthermore, for every $v\ne0$,
$$
                            J\cap(v\otimes W)=0.                    \tag{6}
$$
Otherwise the contraction map of some nonzero $r$ would have image of dimension at most one on the hyperplane of forms killing $v$, and hence total rank at most two.

In particular $\dim T=dw-\binom d3-\delta$, where $\delta$ is zero or one. If desired this gives an absolute bound at the top of the joint extension:
$$
     v_p\frac{h_p(Y)}{h_p(F)}
                \ \ge\ (d+1)w-\binom d3-d-1.                       \tag{7}
$$
Indeed $P_V\to\mathrm{Cl}(F)[p^\infty]$ has cokernel $V$ and kernel $W$. The kernel is generated by commutators of lifts of $V$ in the central quotient over $V$, all of square weight, as in R2263. Multiplying the size of $P_V$ by the lower bound $|T|$ for the size of $IP$ gives (7).

## Counting the possible exceptional directions

For $v\ne0$ let $\mu_v$ be (3) restricted to $v\otimes W$. By (5) and (6) its kernel has dimension at most one. If it is zero its image has dimension $w$. Call its line $kv$ exceptional if this kernel is nonzero. In that case $(\ker\mu)/J$ has dimension one, and the tensor witnessing each exceptional direction represents the same nonzero class there after rescaling.

Suppose $v$ and $z$ represent distinct exceptional lines. There are nonzero $\bar c,\bar c'\in W$ such that $v\otimes\bar c-z\otimes\bar c'$ is the image of some nonzero $r\in\bigwedge^3V$ under (4). For every linear form killing $A=\langle v,z\rangle$, contraction of $r$ belongs to $k\omega$. The contraction map thus has rank at most $1+2=3$, hence rank exactly three. Its support $S$ is a three-plane, and $r$ spans $\bigwedge^3S$. Restrictions of the forms in $A^\perp$ to $S$ span a space of dimension $\dim S-\dim(S\cap A)$. Contraction by a volume element on $S$ is injective on $S^\vee$, so this dimension is at most one. It follows that $A\subset S$, and these contractions have image exactly $\bigwedge^2 A$. Thus $k\omega=\bigwedge^2 A$, forcing rank two and uniquely determining $A$.

To rule out three exceptional directions in this plane choose a complement $T_0$ to $A$. We have $W=(A\wedge T_0)\oplus\bigwedge^2T_0$. Under $A\wedge T_0=A\otimes T_0$,
$$
      (A\otimes W)/(J\cap(A\otimes W))
          =(\operatorname{Sym}^2 A\otimes T_0)
                         \oplus(A\otimes\bigwedge^2T_0).             \tag{8}
$$
Indeed the contraction argument just given shows that any nonzero $r$ whose image belongs to $A\otimes W$ is of the form $v\wedge z\wedge t$ for $t\in T_0$. Its image in (4) is the alternating two-tensor in $A\otimes A$ times $t$. All such tensors occur. This proves (8). The common nonzero class of the exceptional tensors in (8) has zero second component since this would have to be divisible in the $A$ factor by each of two distinct vectors. Contract the nonzero first component by a suitable linear form on $T_0$. The result is a nonzero binary quadratic divisible by a representative of every exceptional line. It has at most two distinct linear factors. This proves the count, including the stronger count of one when $\omega$ has rank different from two.

For $\ell=kv$, the entire subgroup $(v-1)P$ has order at least $p^{\mathrm{rank}\mu_v}$ since the indicated cubic image is a quotient of a subgroup of it. Ordinary Artin reciprocity in the cyclic unramified extension $Y/Y^\ell$ gives
$$
         P/(v-1)P \simeq
          \ker\bigl(\mathrm{Cl}(Y^\ell)[p^\infty]\to\ell\bigr),
           \qquad
           |(v-1)P|=p\,\frac{h_p(Y)}{h_p(Y^\ell)} .                \tag{9}
$$
For instance in the full unramified pro-$p$ group over $Y^\ell$ the cyclic quotient has zero second homology, so the coinvariants of the abelianization of the subgroup over $Y$ inject into the downstairs abelianization. Their image is the displayed kernel. This proves (1) and the strengthened bound off the exceptional lines.

## What exact equality supplies

Suppose $|(v-1)P|=p^{w-1}$. Then $\ker\mu_v$ has dimension one, and the image of $(v-1)P$ in $IP/I^2P$ already has at least $p^{w-1}$ elements. Hence $(v-1)P\cap I^2P=0$. Choose $0\ne\bar c\in W$ with $\mu(v\otimes\bar c)=0$ and lift it to $c\in P$. The class $(v-1)c$ lies in $I^2P$ and is consequently zero. The coefficient $c$ on the one-chain with group direction $v$ therefore gives an actual class in $H_1(V,P)$. Its image in $H_1(V,P_V)$ is $v\otimes\bar c$. Taking the cubic tame component preserves this tensor, and (6) shows that it does not belong to $J$.

The induced map of the cubic unit norm group in R2274, equation (2), to $(V\otimes W)/J$ takes this cycle's unit class to a nonzero element. That target is killed by $p$, and the source is cyclic of $p$-power order. Thus this particular unit class generates the whole cubic joint norm quotient. Already on passing to $Y^\ell$ the cycle maps to zero in $H_1(V/\ell,\mathrm{Cl}(Y^\ell)[p^\infty])$. Functoriality sends its group element to the identity, a degenerate bar one-chain. Tame projection commutes with that map. The compatibility of R2274, equation (2), holds for this intermediate elementary abelian quotient too. On kernels the map is the ideal norm, and on bar one-chains it sends a coefficient on $g$ to its norm on the image of $g$. The connecting construction with unit idèles then gives the unchanged base unit modulo the larger norm subgroup, by taking the norm of a representative idèle and of its principal correction. The natural surjection of cubic unit norm quotients therefore kills a generator, so its target vanishes. The unit $\varepsilon_3$ normalized modulo $p^d$ has purely cubic class even in that quotient. It follows that $N_{Y^\ell/F}u=\varepsilon_3$ for an ordinary unit $u$. Viewing $u$ in $Y$ gives $N_{Y/F}u=\varepsilon_3^p$. The full joint quotient is nonzero since it has a nonzero moment modulo $J$, and $\varepsilon_3$ generates it, so its order is exactly $p$. Finally each $M_x$ with $x(v)=0$ lies in $Y^\ell$. Taking the intermediate norm of $u$ proves the assertion for $M_x$, including the original representative modulo $p$ since the cyclic norm quotient has exponent $p$.

In the three-dimensional rank-two case, $w=2$. Whenever equality occurs, the moment tensor just constructed is outside $J$. In the notation of R2268 its image quadratic is nonzero, since $J$ is exactly the kernel of the quadratic map there. The norm class of that tensor is a primitive multiple of the cubic elliptic unit in the joint quotient, so its quadratic is a nonzero scalar multiple of the conic $h$. Equivalently the map to $(V\otimes W)/J$ takes the primitive unit to a nonzero element of the same one-dimensional image. Each equality gives a whole true-norm line contained in $h=0$. Two equalities give two distinct rational components. The radical point $[a]$ belongs to their union since $h(a)=0$. Hence its cyclic unit is a true norm. By R2263, equation (8), and R2256, equations (4)–(5), a smooth point at $a$ would give a norm failure. Therefore $[a]$ is the intersection of the two components. This also follows from the supporting-plane determination above.

These bounds and equality implications hold for the actual top cyclic class numbers. Obtaining the required small growth in enough directions at infinitely many distinct study primes remains open.
