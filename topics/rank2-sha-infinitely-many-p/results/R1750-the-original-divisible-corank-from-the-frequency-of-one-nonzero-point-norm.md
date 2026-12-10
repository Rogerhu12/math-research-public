# R1750 — The original divisible corank from the frequency of one nonzero point norm

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-original-divisible-corank-from-the-frequency-of-one-nonzero-point-norm.md)。以下保留全部证明正文。

# The original divisible corank from the frequency of one nonzero point norm

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and take any sufficiently large $p$ split in $F$ and $\mathbf Q(\sqrt{-3})$. Put
$$
      T=\Sha(E/\mathbf Q)[p^\infty],\quad
      \delta=\operatorname{corank} T,\quad n=\dim_{\mathbf F_p}T[p],
      \qquad w=\tfrac12\operatorname{length}(T/T_{\rm div}).
$$
At depth $B\ge1$ take all good primes $q\le X$ unramified and split in $F$ with $p^B\mid q-1$ and $a_q\not\equiv2\bmod p$. Let $D(B,X)$ be the compositum over $F$ of their cyclic degree-$p^B$ ring class fields. Among **all distinct cyclic subfields** $D/F$ of degree $p^B$ in this compositum, let $r(B,X)$ be the fraction for which
$$
                 \operatorname{Tr}_{D/F}E(D)\not\subset p^B E(F).    \tag{1}
$$
This is a uniform count of fields with a cut on the largest allowed prime. The numerator needs no information about the rank of the trace kernel, and no choice of a special point, anchor character or auxiliary cohomology class. One may delete any fixed finite set of auxiliary primes.

For every $B>w$ take $h=\delta$. For $B=1$ one may always take $h=n$. In both cases
$$
\boxed{\begin{split}
    (1-p^{-2})\prod_{i=1}^{h/2}(1-p^{1-2i})\,p^{-h}
          &\le\liminf_{X\to\infty}r(B,X)\\
          &\le\limsup_{X\to\infty}r(B,X)
                  \le (1+p^{-1}+p^{-2})\,p^{-h}.
\end{split}}                                                       \tag{2}
$$
Thus the old $p$-torsion dimension and the old divisible corank are both recovered just by counting successes of (1). For example for each indicated $B$, all sufficiently large $X$ give $h$ by rounding $-\log_p r(B,X)$ to the nearest integer. Indeed the product is at least $1-p^{-1}/(1-p^{-2})$, so the two constants are strictly between $p^{-1/2}$ and $p^{1/2}$. Moreover for **every** $B$ the upper bound in (2) holds with $h=\dim p^{B-1}T[p^B]$.

In particular finiteness of $T$ is equivalent to the existence of a single $B$ with $\limsup_X r(B,X)>1/2$. If $T$ is infinite then at every depth that upper limit is at most $(1+p^{-1}+p^{-2})/p^2$. If $T$ is finite, the lower limit is at least $1-p^{-2}$ at every depth $B>w$. No uniformity in $p$ of the cutoff $X$ is used or claimed.

## Distribution of residual obstructions

Write $S=\operatorname{Sel}_p(E/\mathbf Q)$, $k=\mathbf F_p$, $M=E(\mathbf Q)^\wedge_p$, and identify $M/p$ with its Kummer plane. Let $S_B$ here mean the **image** of the positive $p^B$-Selmer group in $S$, and $S_\infty=\bigcap_{b\ge1}S_b$. They contain $M/p$ and have dimensions $2+\dim p^{B-1}T[p^B]$ and $2+\delta$. The latter is the residual image of the compact positive kernel.

The group of the compositum is a product of cyclic groups of order $p^B$ by the ring class description. Uniform choice of a field in the question is obtained from the uniform choice of a surjective character to $\mathbf Z/p^B$, since each kernel occurs with the same multiplicity. Its residue direction is uniform on the nonzero vectors of the corresponding space $V_X$ over $k$. Indeed each such direction has the same number of lifts and every lift is onto. We can include the zero vector in the distribution of residual data at a cost tending to zero.

Use the row $l_\chi$ and the intrinsic alternating form $C_\chi$ on $\ker l_\chi$ of [the quadratic obstruction calculation](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md), with the deep prescriptions over these $F$ verified in [the actual point theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md). For fixed $p,B$ the row map is onto for all sufficiently large $X$. Conditional on a fixed row $l$, $C_\chi$ tends to the uniform distribution on all alternating forms on $\ker l$.

Here are details for this last assertion. On the union $U$ of the zero-row spaces the quadratic form takes values in the alternating forms on $S$. Each nonzero scalar combination of its coefficients has infinite polarization rank. Indeed at every nonzero vector of $U$ a fresh zero-row direction gives an arbitrary mixed alternating form by the triple commutator prescription, with fresh primes admitting full depth $B$. In particular that vector does not lie in the radical of any of the scalar polarizations. The space $U$ is infinite-dimensional. Restricting the *target* to forms on $\ker l$ preserves the infinite rank assertion, since restriction is onto. Translate by one fixed representative of $l$. The homogeneous quadratic parts are unchanged, as is seen by using a homogeneous matrix representative in the common alternating graph and restricting to $\ker l$. For each nonzero Fourier character of the target, the normalized sum on this affine slice is bounded by $p^{-r/2}$ with $r$ the current scalar polarization rank, by summing the squared magnitude along differences. For each character this rank tends to infinity since every finite collection of witnessing vectors is eventually included. The finite Fourier inversion formula proves the assertion. In particular it applies to the restrictions of $C_\chi$ to $\ker l\cap S_B$ and $\ker l\cap S_\infty$.

## A necessary condition at every depth

Set $V=S_B$ and $h=\dim V-2$. For any success either $l_\chi|_V=0$ or
$$
         \operatorname{rad}\big(C_\chi|_{\ker l_\chi\cap V}\big)
                               \cap(M/p)\ne0.                        \tag{3}
$$
Indeed use the cyclic graph through degree two as in [the two-prime norm obstruction](../notes/2026-12-10-a-two-prime-density-gap-using-four-ordinary-point-norms.md). When $l_\chi|_V\ne0$ the degree-one equation paired with a lift in the constant kernel where the mixed row has unit value kills the negative component of the norm modulo $p^B$. Write the positive component as $p^t P$, $t<B$, with $P$ primitive. The last equation gives $l_\chi(P)=0$ modulo $p$. The degree-two equation paired with that same lift shows the linear negative coefficient is divisible by $p^t$. Pairing with every lift in the constant kernel and dividing by $p^t$ now gives (3), since contraction with $P$ on $V$ is a multiple of the row. This uses only that the trace is nonzero at precision $B$.

If $l_\chi|_{M/p}\ne0$, the intersection of the point plane with the hyperplane in $V$ is a line in dimension $h+1$. Its inclusion in the radical imposes $h$ independent linear conditions on the uniform alternating form. The conditional probability is $p^{-h}$. If the row vanishes on the plane but is nonzero on $V$, there are at most $p+1$ candidate lines and the same bound applies to each. The zero restriction to $V$ has probability $p^{-h-2}$. Summing gives at most
$$
      (1-p^{-2})p^{-h}+p^{-2}(p+1)p^{-h}+p^{-h-2}
                         =(1+p^{-1}+p^{-2})p^{-h}.
$$
This is the upper bound at all depths. For $B>w$ all finite pairs have disappeared in the residual image, so $V=S_\infty$.

## Sufficient residual events involving the actual points

Suppose first $B>w$, set $V=S_\infty$, and take the event that the row is nonzero on $M/p$ and the radical in (3) **equals** the point line in that hyperplane. We show it implies (1) for every lift. Write $z=(\sigma-\sigma^{-1})/2$ in the cyclic group and take the formal alternating lift over $\mathbf Z_p[[z]]$ preserving parity. The signed Pfaffian is
$$
               z^{\delta+1} H(z),\qquad H(0)=p^w u ,
$$
where $u$ is in the original positive compact kernel and reduces to a generator of the indicated line. Indeed the constant block has the finite elementary pairs and the $\delta+2$ free positive coordinates. To attain degree $\delta+1$ one must use all finite pairs, one linear entry of the last column and the remaining quadratic pairs on the free block. The resulting divided column modulo $p$ is the Pfaffian line of the row and restricted alternating form on $V$. Its nonzero value follows from the specified radical. This is the coefficient calculation of [the cyclic index formula](../notes/2026-12-10-the-minimum-index-of-one-actual-heegner-orbit-in-the-entire-cyclic-trace-kernel.md).

The vector $H$ is in the formal matrix kernel by cancellation, hence gives a compact class $U$ in the field. All its nontrivial rational character components belong to the point space by the unit Pfaffian theorem, since $z$ is invertible there. Choose $P\in M$ lifting $u\bmod p$ and write $u=P+p u'$ in the original compact lattice, possible by the residual injection. Set
$$
                        U'=p^{B-1-w}U-\operatorname{res}_{D/F}u'.
$$
Its trace is $p^{B-1}P$ and the nontrivial components still belong to the point space. Hence $U'$ is a completed point by saturation, and approximation by integral points proves (1).

At $B=1$ the same sufficient event works with $V=S$, even if $w>0$. Pass to the cyclotomic order $\mathcal O=\mathbf Z_p[\zeta_p]$ on the nontrivial rational orbit. Now $p$ has $z$-order $p-1>2$. In the positive block the constants are multiples of $p$, so division of the signed Pfaffian column by $z^{d-1}$ gives an integral vector whose reduction is exactly the residual Pfaffian column up to a unit. Indeed using a constant pair in place of a quadratic pair strictly raises the order, independently of $d$. The residual vector is nonzero on the point line by the event. The divided vector belongs to the kernel over $\mathcal O$ and is a point after inverting $p$. Take any matching old point vector lifting its reduction. The fiber product
$$
                  \mathbf Z_p[C_p]=\mathbf Z_p\times_{\mathbf F_p}\mathcal O
$$
glues the parameters to an integral compact class with that old trace. Both rational projections are point classes, so saturation again gives (1).

## Counting the sufficient event

The row is nonzero on the plane with probability $1-p^{-2}$. Conditional on such a row, the candidate line is in the radical with limiting probability $p^{-h}$ as above. Given this inclusion, the induced form on its dimension-$h$ quotient is uniform. Its probability of being nonsingular is $\prod_{i=1}^{h/2}(1-p^{1-2i})$. Indeed in even dimension $2i$ the first row off the diagonal must be nonzero, of probability $1-p^{1-2i}$. Given such a row split off a symplectic pair. Conditional on the interactions of the second vector with the others, the residual alternating block is still uniform by translation. Induction gives the product, with the empty form counted as nonsingular. This proves the lower bound and all conclusions.
