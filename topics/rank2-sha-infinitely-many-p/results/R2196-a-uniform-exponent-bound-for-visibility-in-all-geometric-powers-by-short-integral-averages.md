# R2196 — A uniform exponent bound for visibility in all geometric powers by short integral averages

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-uniform-exponent-bound-for-visibility-in-all-geometric-powers-by-short-integral-averages.md)。以下保留全部证明正文。

# A uniform exponent bound for visibility in all geometric powers by short integral averages

Let $E:y^2=x^3+225$ over $\mathbf Q$ and $K=\mathbf Q(\sqrt{-3})$. Let $p$ be any sufficiently large good prime of **either** type. Suppose $i:E\hookrightarrow A$ is any closed embedding of abelian varieties over $\mathbf Q$, where $A_{\overline{\mathbf Q}}$ is isogenous to $E^g$. Neither its isogeny degree nor a polarization nor the field of definition of the geometric isogeny is bounded. Put
$$
 \begin{split}
    D&=1+\lfloor\log_p g\rfloor,\qquad
    a=\max\big(\{0\}\cup\{j\ge1:\varphi(p^j)\le g-1\}\big),\\
    B&=\left\lfloor\sum_{j=1}^a\sum_{t=0}^\infty
                \min\left(1,\frac{(g-1)p^{-tj}}{\varphi(p^j)}\right)
                                                     \right\rfloor .
 \end{split}                                                        \tag{1}
$$
An empty sum is zero. Let $P$ be a Sylow $p$-subgroup of the finite Galois image over $K$ on $\operatorname{Hom}_{\bar{\mathbf Q}}(E,A)\otimes\mathbf Q$. Denote by $l$ its derived length, zero for the trivial group.

**Theorem.** One has $l\le D$. There is a $\mathbf Q$-homomorphism $r:A\to E$ with $r i=[b]$ for a nonzero integer $b$ satisfying
$$
         v_p(b)\le 1+a+l B .                                         \tag{2}
$$
In particular the whole kernel of
$$
               H^1(\mathbf Q,E)[p^\infty]\longrightarrow H^1(\mathbf Q,A)
$$
is killed by $p^{1+a+lB}$. This bound is uniform under varying the embedding and the variety and applies to the actual usual locally trivial subgroup. For $P$ cyclic one can replace $lB$ by $a$, and for $P$ of exponent $p$ by $l\lfloor\log_p(1+(g-1))\rfloor$ as shown below.

In general $B\ll D\log(2D)$ with an absolute constant. Consequently a visible class of exact order $p^m$ requires
$$
       1+\log_p g \gg \sqrt{m/\log(2m)} .
$$
For abelian $P$ the lower bound is $\gg m/\log(2m)$, and for cyclic $P$ it is $\gg m$. These are restrictions on arbitrarily deep classes even when the visibility varieties change with $m$.

## Short integral averaging in finite representations

Use a finite-dimensional characteristic-zero representation of a finite abelian $p$-group $H$ over an unramified $p$-adic field. Suppose the complement to the invariant subspace has dimension at most $d=g-1$. We seek an integral group-algebra element acting as $p^k$ times the invariant projector. We are free to exploit the representation kernel at each stage.

Choose independent uniform $x_1,x_2,\ldots$ in $H$. After $t$ choices retain the character spaces where every $x_1,\ldots,x_t$ acts trivially. Let $p^{a_t}$ be the exponent of the image on this subspace, with $a_t=0$ if only the invariant characters remain. For the next choice average over $x_{t+1}^i$, $0\le i<p^{a_t}$, **without dividing**. On the retained subspace this is $p^{a_t}$ times the projection to the next retained subspace. All prior zero spaces stay zero. At $t=0$ every character of exact order $p^j$ occurs with all its $\varphi(p^j)$ conjugates, by total ramification of the cyclotomic extension. This remains true after any choices, so $a_t\le a$. Each original orbit of order $p^h$, $h\ge j$, survives with probability $p^{-th}$. Thus
$$
        \Pr(a_t\ge j)\le
                 \min\left(1,\frac{d}{\varphi(p^j)}p^{-tj}\right).
$$
By summation of tails the expected total cost $\sum_t a_t$ is at most the sum before the floor in (1). Almost surely the process stops, and there is a finite choice with cost at most $B$. This is an integral lift of a multiple of the projector for **every** stable lattice of the representation. If the group is cyclic, averaging once over a generator of its image costs at most $a$.

For the bound on $B$, use $d<p^D$, $a\le D$ and $\varphi(p^j)\ge(1-1/p)p^j$. For a given $j$ the sum over $t$ is at most $D/j+O(1)$ by a geometric tail. For a group of exponent $p$ there is a sharper elementary argument. Choose a subgroup of smallest order having the same fixed vectors as $H$. If its order is $p^b$, then each hyperplane in it fixes some additional character line. The rational orbit of a character with this kernel accounts for $p-1$ dimensions. The hyperplanes have distinct kernels, so $d\ge p^b-1$. Averaging over this subgroup costs $b\le\lfloor\log_p g\rfloor$.

Now let $P$ be any finite $p$-group acting with at least one invariant line in dimension $g$. Write $P^{(j)}$ for its derived series and take the image to be faithful. Its length is at most $D$. For clarity, every irreducible complex representation of a finite $p$-group is monomial. To see this by induction, pass to its faithful quotient. In the nonabelian case take a noncentral element central modulo the center and the abelian normal subgroup generated by it and the center. This subgroup cannot act by scalars in the faithful representation. Its different character spaces form a transitive orbit by irreducibility, so the representation is induced from the action of a proper stabilizer on one space. Apply induction there. For degree $p^j$ the permutation image thus embeds up to conjugacy in a Sylow subgroup of the symmetric group on $p^j$ letters, of derived length at most $j$ by its iterated cyclic wreath construction. The remaining diagonal kernel is abelian. Taking the maximal degree in the decomposition proves $l\le D$.

On the fixed space of $P^{(j+1)}$ apply the abelian construction for $P^{(j)}/P^{(j+1)}$. Lift its operators to integral sums of elements of $P^{(j)}$. In order from $j=l-1$ down to zero, the running image is in the fixed space used for the next construction. At each stage it contains the original invariant line. The product acts as $p^k$ times the projector onto $P$-invariants with $k\le lB$, since the successive normalized subgroup averages are nested projections. This also proves the exponent-$p$ refinement. Finally, for a finite group $\Gamma$ with Sylow subgroup $P$, multiply this operator on the left by a sum of representatives of the left cosets of $P$ and divide by $[\Gamma:P]$, a $p$-adic unit. The result acts as $p^k$ times the average over $\Gamma$, again preserving all stable lattices.

## Separating the two CM characters on a potentially glued lattice

Let $F$ be $\mathbf Q_p$ at split primes and the unramified quadratic field at inert primes, and write $\mathcal O$ for its integers. Over $G_K$ the two characters of $V_pE\otimes F$ are denoted by $\psi,\psi'$. The corresponding integral lines split $T_pE\otimes\mathcal O$ because the full CM order is defined over $K$ and is étale here. We use just one fact about the quotient character $\alpha=\psi'/\psi$. There is $x\in G_K$ with $\alpha(x)$ of principal depth one and trivial tame component. Indeed at all sufficiently large primes the CM image over $K$ contains the full local units, by complex multiplication and the fixed conductor. More explicitly, in the ideal formula of the class-number-one CM Hecke character one can choose a principal generator congruent to one modulo the fixed conductor and to any prescribed local unit modulo $p^h$ by CRT. Its ideal gives the required pair of conjugate components, up to simultaneous inversion according to reciprocity convention. In the split case use $(1,1+p)$ and in the inert case $1+p\sqrt{-3}$, already modulo $p^2$. This proves the stated property.

The finite-dimensional $K$-space $W=\operatorname{Hom}_{\bar{\mathbf Q}}(E,A)\otimes\mathbf Q$ has dimension $g$ over the CM field using precomposition, and $G_K$ acts through a finite group $\Gamma$. Every geometric homomorphism is defined over a finite extension and there is a finite basis. The embedding $i$ supplies a trivial line. Evaluation gives the rational decomposition
$$
           V_p A\otimes F
            =(\psi\otimes W_1)\oplus(\psi'\otimes W_2),
$$
where the $W_j$ are the two extensions of $W$ to $F$ along the two CM embeddings. This follows by using any geometric isogeny to a power of $E$. No splitting of $T=T_pA\otimes\mathcal O$ according to these summands is presumed.

Use first the $\psi$ normalization of the action, multiplying each Galois operator by $\psi^{-1}$, an integral unit. Let $h$ be the order of the image of $x$ in $\Gamma$. We have $v_p h\le a$, since in either faithful $W_j$ a primitive eigenvalue for the $p$-part requires at least $\varphi(p^{v_p h})$ dimensions away from the fixed line when $p\mid h$. If $X$ denotes the normalized operator for $x$, then
$$
                   X^h-\alpha(x)^h
$$
acts as zero on the second slot and as $1-\alpha(x)^h$ on the first. This scalar has valuation $1+v_p h$. Thus $p^{1+a}$ times the rational projector to the first slot preserves $T$. Every element of $\Gamma$ lifts to a Galois element, and on the first slot its normalized action is precisely the given representation. Apply the integral group-algebra construction after the first projector. It follows that $p^{1+a+k}$ times the projection to
$$
                U_1=\psi\otimes W_1^\Gamma
$$
preserves $T$ and takes it into $T\cap U_1$. The composite rational projection is equivariant, since on the first slot it is the group average and it is zero elsewhere. Exchanging the two slots proves the same assertion for $U_2=\psi'\otimes W_2^\Gamma$, with the same allowed bound on $k$. We can increase either exponent to the common integer $c=1+a+lB$ or to the refined bound in the theorem.

## From the integral maps to an actual retraction

The map $T_p E\to T_p A$ has torsion-free cokernel by the exact sequence for the abelian quotient. Thus the image of the corresponding rank-one line of $T_pE\otimes\mathcal O$ is primitive even in $T\cap U_j$. A linear left inverse on this latter free lattice exists by primitivity. It is $G_K$-equivariant because the whole space has a scalar action by the appropriate character. Composing with the two scaled projectors and adding gives an integral equivariant map $T\to T_pE\otimes\mathcal O$ with composite $p^c$ on the source elliptic curve. Taking a $\mathbf Z_p$-linear coordinate projection $\mathcal O\to\mathbf Z_p$ fixing $1$ descends the map, and averaging with its complex conjugate, dividing by two, gives a $G_{\mathbf Q}$-equivariant integral map.

For clarity, the rational Tate comparison here can be seen directly. Over a finite extension of $K$ splitting the geometric homomorphisms, the two CM characters remain distinct by the infinite image of their ratio. Between powers of the given curve the equivariant rational maps are exactly matrices over $K\otimes\mathbf Q_p$, by the two inequivalent characters, and are all realized by geometric CM homomorphisms tensored with $\mathbf Q_p$. Taking invariants descends this assertion to $\mathbf Q$. Integral homomorphisms tensored with $\mathbf Z_p$ give the full integral lattice: if a rationally defined homomorphism is zero on the Tate modules modulo $p$, it kills $A[p]$ and factors over $\mathbf Q$ through $[p]_A$. Reduction modulo $p$ of the homomorphism lattice is therefore injective into the space of maps of residual modules, which proves saturation also after completion. Consequently our integral map lies in $\operatorname{Hom}_{\mathbf Q}(A,E)\otimes\mathbf Z_p$. The ideal of composites with $i$ in $\operatorname{End}_{\mathbf Q}(E)=\mathbf Z$ thus contains $p^c$ after completion, so its positive generator $b$ has $v_p b\le c$. This proves (2) and the cohomological assertion by functoriality.

The numerical consequences follow from $a\le D$ and (1). For instance $m\le C D^2\log(2D)$ implies the stated lower bound by separating $D\ge m$ from $D<m$. In particular if the primary group has positive divisible corank, any sequence of such varieties realizing the orders $p^m$ must have growing dimension at least as specified, even if each class is treated separately. This gives no matching uniform construction in smaller dimension and does not assert finiteness at unbounded primes.
