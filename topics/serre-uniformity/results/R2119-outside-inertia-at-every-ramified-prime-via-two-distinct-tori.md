# Outside inertia at every ramified prime via two distinct tori

**Proved.** For a non-CM $E/\mathbf Q$ with a sufficiently large actual exceptional prime $p$, let $K$ be the actual Cartan quadratic field, $J=j(E)$ and $H=h(J)$. Put
$$
 W_{\rm out}=\sum_{\substack{q\ge5,\ q\ne p\\q\mid\operatorname{disc}K}}
                              v_q(J-1728)\log q.
$$
Then with absolute constants
$$
 \boxed{\displaystyle
  \log|\operatorname{disc}K|\le W_{\rm out}+O(1)
       \ll H/p+\sqrt{p(H+1)\log p}+p\log p .}                       \tag{1}
$$
This treats the full exponents. In conjunction with [R1851](R1851-original-full-Cartan-discriminant-and-outer-elliptic-divisor-height.md) the last two terms on the right can be replaced by their minimum with $p^2\log p$. In particular $W_{\rm out}=o(H)$ whenever $H/(p\log p)\to\infty$, including the range well below $p^2\log p$. No height hypothesis is needed for (1).

## 1. Orbit sizes under the actual image

Let $C$ be the nonsplit Cartan and let $G$ be the actual image inside its normalizer, in a basis $B$ of $E[p]$. We need only $|G|\gg p^2$. Here are details avoiding an exact full-image assumption. By §1 of [the level-prime calculation](R2119-the-level-prime-itself-and-a-global-radical-bound-for-dense-polarized-contacts.md), there is a totally ramified good supersingular extension $L/\mathbf Q_p$ of degree $e\le6$. Every nonzero torsion point is in the formal group. If its nonzero $p$-torsion points have more than one parameter valuation, the points of largest valuation together with zero form a proper nontrivial subgroup, of size $p$. In fact every valuation threshold gives a subgroup, so there are just two nonzero valuation levels, with $p^2-p$ points on the lower one.

Normalize $v_L(p)=e$. The sum of the parameter valuations is $e$, since the formal $[p](T)/T$ has constant term $p$, is distinguished of Weierstrass degree $p^2-1$ by supersingularity, and has precisely those roots. In the two-level case the contribution from the lower level is an integer $0<a<e$, by Galois invariance of that set of roots. Each valuation there is $a/(p^2-p)$, impossible because $L(E[p])/L$ has degree prime to $p$. Thus all valuations equal $e/(p^2-1)$. The ramification degree is at least $(p^2-1)/e$, proving the claim. Also $p$ is unramified in $K$: inertia over $L$ acts through a cyclic group of this large size since the torsion extension is tame, and inertia over $\mathbf Q_p$ likewise acts cyclically and contains this group. Every element outside $C$ has order at most $2(p-1)$, so an inertia generator belongs to $C$.

Write $G_0=G\cap C\cap \mathrm{SL}_2(\mathbf F_p)$. Then $|G_0|\gg p$ by the determinant and the index two. Every determinant-one element $g$ outside $C$ in its normalizer has trace zero, $g^2=-I$. There are $p+1$ such elements in the full normalizer, by the norm map in $\mathbf F_{p^2}$. The centralizer
$$
                  U_g=Z_{\mathrm{SL}_2(\mathbf F_p)}(g)
$$
is a torus of order $p-1$ or $p+1$, and its intersection with $C$ consists only of $\pm I$. Indeed commuting with $g$ on $C$ is fixedness under the field involution. Thus each conjugacy orbit under $G_0$ has size $\gg p$ and only $O(1)$ conjugacy classes under $G$ can occur among the outside determinant-one elements of $G$.

## 2. Identifying every supported local branch

For $q\ge5$, $q\ne p$, a pole of $J$ has scalar inertial image up to a unipotent group of exponent $p$ by Tate uniformization and quadratic twisting. The unipotent part is trivial in the normalizer. At an integral $J$ use a minimal short equation, with discriminant valuation $b$. Scale by $q^{b/12}$ to good reduction. The resulting inertia action on the good fibre consists of the scaling automorphisms of order dividing $e_q=12/\gcd(12,b)$, and a generator has exact order $e_q$: the scaling parameter changes by a primitive $e_q$-th root of unity over the maximal unramified field. This action on prime-to-$q$ torsion is the original inertia action by smooth proper specialization. It is faithful on $p$-torsion, since for a nonidentity automorphism its difference from the identity has degree at most four. The possible $e_q$ are $1,2,3,4,6$. Only $4$ can give an outside generator: the other noncentral cases have projective order three. In the fourth-order case $b$ is odd, a multiple of three, and
$$
            v_q(J)=0,\qquad w_q=v_q(J-1728)=2v_q(c_6)-b>0
$$
is odd. The formulas follow from $e_q=4$ and integrality of $c_4,c_6$ after scaling. Conversely $w_q>0$ odd forces this order four since then $v_q(J)=0$, $3v_q(c_4)=b$ and $b$ is odd.

Partition the ramified primes in (1) by the $G$-conjugacy class of a chosen inertia generator in the basis $B$. Fix one class represented by $g$. In [the Weierstrass parameter family](R2119-uniform-divided-derivatives-at-full-level-on-a-weierstrass-parameter-line.md) take either root $u_*$ over $J$, and choose an isomorphism $\phi:E\to\mathcal E_{u_*}$ over $\overline{\mathbf Q}$. Use the pairing value of $B$ to define the basis curve. At every embedding above a prime of this class,
$$
             (1+864u_*)^2=(J-1728)/J,\qquad
             v_q(u_*-u_0)=w_q/2,\qquad u_0=-1/864 .
$$
The model is good and $D(u_*)$ a unit. The isomorphism extends after a suitable extension between the good models. Thus the inertia automorphism of order four on the original good fibre transports to one of the two fourth-order automorphisms on the reduction at $u_0$. Both are reductions of the two characteristic-zero automorphisms $\pm i$ there, by the short equation with vanishing constant term.

Let $Z_g$ be the bases at $u_0$ on which either of these automorphisms acts by the matrix $g$. It is stable over $\mathbf Q(\zeta_p)$ since both signs are included. Each automorphism has characteristic polynomial $T^2+1$ on $p$-torsion. Bases with a fixed pairing and prescribed matrix exist: the $\mathrm{GL}_2$-centralizer has surjective determinant in both the split and nonsplit cases, so one can correct the pairing. There are exactly $2|U_g|$ such bases in total, since each of the two disjoint choices has stabilizer $U_g$.

## 3. Quadratically many tests with the same lower bound

Use the following set over $u_*$, writing basis changes on the right:
$$
            \mathcal T=\{\phi(B a h):a\in G_0,\ h\in U_g\}.
$$
Its size is $|G_0||U_g|/|G_0\cap U_g|\gg p^2$. For **each** such point $x$ the proximity sum of [the small-section theorem](R2119-small-auxiliary-sections-tested-on-a-two-torus-orbit.md) satisfies
$$
        \mathcal P_{Z_g}(x)\ge
               \frac1{2(p+1)}\sum_{q\ {\rm in\ this\ class}} w_q\log q .       \tag{2}
$$
To verify this, fix a local embedding over $q$ and write $g_q$ for the chosen generator on $B$. Count all embeddings into the same local algebraic closure by taking a finite Galois field of definition containing the torsion, $\phi$, the bases and automorphisms in question. On conjugating $x$ by $\sigma$, its basis before applying the conjugated $\phi$ is $B\,\rho(\sigma)a h$. The condition
$$
                  (\rho(\sigma)a)^{-1} g_q(\rho(\sigma)a)=g
$$
suffices, since $h$ commutes with $g$. Indeed on the good special fibre the transported automorphism then acts on the conjugated basis by $g$. The basis lifts uniquely to a $p$-torsion basis on the good CM model at $u_0$ with the conjugated pairing, and the corresponding lift of the automorphism acts there by $g$ as well, by étaleness. Such bases form the conjugate of $Z_g$, so this is exactly an allowed match at the place defined by the embedding. The variable $\rho(\sigma)a$ is uniform in $G$. The conjugacy class of $g_q$ has size at most $p+1$, and hence the displayed equality holds for a fraction at least $1/(p+1)$. Grouping embeddings by places gives precisely their local degree weights. Together with the depth $w_q/2$ this proves (2).

The small-section theorem and $h(u_*)\le H+O(1)$ from the square identity now give
$$
              W_{\rm out}\ll (H+1)/p+\epsilon(H+1)+p\log p/\epsilon
$$
by addition over the bounded number of classes. Take $\epsilon=\min(1/8,\sqrt{p\log p/(H+1)})$. This proves the upper bound of (1). The discriminant assertion follows since $p$ is unramified, the contributions at two and three are bounded for quadratic fields, and all other ramified primes have $w_q\ge1$ by §2.
