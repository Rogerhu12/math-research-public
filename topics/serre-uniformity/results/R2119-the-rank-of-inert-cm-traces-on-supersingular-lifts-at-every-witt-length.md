# The rank of inert CM traces on supersingular lifts at every Witt length

Let $p>37$, $q=p^2$, $W=W(\mathbf F_q)$, and let $\mathscr D_r$ be the isomorphism classes of elliptic curves over $W/p^r$ whose special fibre has $q$-Frobenius $[-p]$. Use the CM class multisets and their formal sums $g_{-D,r}$ of [the angular edge theorem, §5](R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve.md), reducing the good scalar-Frobenius models instead to length $r\ge1$. The cited uniqueness over $W$ gives these multisets at every length. Their elements retain the full CM action, by good reduction and definition of the endomorphisms over the ring class field.

**Theorem (proved).** Fix $r\ge1$ and $0<\epsilon<1/6$. Set
$$
       X=p^{(4r-2)/3-\epsilon},\qquad
       \mathcal I=\{D\in[X/2,X]:D\text{ squarefree},\
                      D\equiv3\bmod4,\ (-D/p)=-1\}.
$$
For every $D\in\mathcal I$, all but $O((X^2/p^{2r-1})X^{o(1)})$ of the ideal classes have a nonelliptic special invariant and a length-$r$ class occurring exactly once in the entire union of these multisets, including the one for $D$. Here nonelliptic excludes $0,1728$. The error is $o(h(-D))$ uniformly. Thus the formal sums span a direct summand of the free lattice of rank at least $\gg X$ in the sense that their span has rank $\#\mathcal I\gg X$ and is saturated in $\mathbf Z[\mathscr D_r]$. In particular they remain independent over every field. For $r=2$ this supplies $p^{2-o(1)}$ independent relations on arbitrary functions vanishing on the inert CM traces, including the edge of the angular theorem. It also gives that rank on Frobenius-invariant functions in odd characteristic, as explained below. It does not assert that the restrictions to any given Hecke constituent have that rank.

For $r=1$ we use the collision estimate already proved in [the affine splitting and trace theorem, §2](R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md). We give an elementary proof of the extra divisibility for arbitrary lifts, then the full counting argument.

## 1. A zero differential in the truncated formal group

Suppose an endomorphism $u$ of a curve in $\mathscr D_r$ has zero differential over $W/p^r$ and nonzero special endomorphism $u_0$. Then
$$
                         p^{2r-1}\mid\deg(u_0).                    \tag{1}
$$
Indeed choose a short equation and lift it to $W$. Its formal law has a strict coordinate with multiplication by $p$ given by $M(T)=pT-T^q$, by the Lubin–Tate identification in [the two divided derivatives formula, §1](R2119-two-divided-derivatives-for-the-first-full-precision-angular-test.md). This uses $[-p]$ as uniformizer, since $[-p]_E(t)\equiv t^q\bmod p$. Transport the given endomorphism to the reduction of this coordinate without lifting the endomorphism. Write $F(T)=\sum_{i\ge1}a_iT^i$. Then
$$
               F(M)=pF-F^q,\qquad F'(T)=0.
$$
The derivative vanishes identically because the pullback of an invariant differential is its value at the origin times that differential. Thus $a_i=0$ for $1\le i<p$.

We claim
$$
          a_i\in p^{r-j}(W/p^r)
          \quad(0\le j\le r-1,\quad 1\le i<pq^j).                  \tag{2}
$$
Having proved a range $j-1$, induct on $i$ in range $j$, starting with $i\ge p$. The linear term after comparing the two sides is $(p^i-p)a_i$. In $F(M)$ every contribution of a smaller index $l$ with a factor from $pT$ belongs to $p^{r-j+1}$ by induction on $i$. A contribution with no such factor requires $l=i/q<pq^{j-1}$ and has the same divisibility by induction on $j$. Products in $F^q$ use only smaller indices and $q(r-j)\ge r-j+1$. Since $v_p(p^i-p)=1$, this proves (2). The reduced series therefore starts in degree at least $pq^{r-1}=p^{2r-1}$. Its initial degree is the inseparable degree of $u_0$, since a separable elliptic isogeny is étale. This proves (1).

## 2. Simultaneous embeddings

Suppose two distinct CM classes, of discriminants $-D,-d$ in the collection, give the same class over $W/p^r$. Also allow $d=3,4$ for a comparison with a scalar-Frobenius CM lift of an elliptic invariant when applicable. Transport both actions to one lift and let $v,w$ be the special endomorphisms induced by $\sqrt{-D},\sqrt{-d}$. They are pure quaternions in a maximal order of $B_{p,\infty}$. With $s=-\operatorname{trd}(vw)/2$ we have $s\in\mathbf Z$ by $(1+v)/2$ integral and
$$
            \operatorname{nrd}(vw-wv)=4(Dd-s^2).
$$
Indeed $vw+wv=-2s$, and the pure commutator has square $4(s^2-Dd)$. As in the affine trace theorem, dependence of the two pure vectors implies the same class, by uniqueness of the characteristic-zero CM lift for the fixed embedding. The commutator is thus nonzero. It lifts as an endomorphism of the common curve modulo $p^r$, with **zero** differential because the two multipliers on the tangent line commute. By (1),
$$
                       Dd-s^2=p^{2r-1}m,\qquad m\ge1.                \tag{3}
$$

For fixed $D$ there are at most $(X^2/p^{2r-1})X^{o(1)}$ colliding pairs within the collection. Indeed $m\le X^2/p^{2r-1}$, and each $m$ permits at most $O(2^{\omega(D)})$ integers $|s|\le X$ since $s^2\equiv-p^{2r-1}m\bmod D$, $D$ is squarefree and $D\ge X/2$. This determines $d$. For each $D,d,s$ the marked order count in §2 of the affine trace theorem bounds all pairs even on the special fibre by a constant times $2^{\omega(D)}\tau(Dd-s^2)=X^{o(1)}$. Its proof has no size restriction on $D$ relative to $p$: the local order at $p$ is unique, the split lattice count at any other prime uses the valuation of $Dd-s^2$, and the embedding determines the characteristic-zero class.

We must separately discard **all** classes above elliptic special invariants, even if they do not lift to the elliptic CM equations at length $r$. Use the same marked count at length one with $d=3,4$. Now $|s|\le2\sqrt X$, $s^2\equiv Dd\bmod p$ has at most two residue solutions, and each $s$ costs $X^{o(1)}$. For $r\ge2$ this costs
$$
              (1+\sqrt X/p) X^{o(1)}
                       \ll (X^2/p^{2r-1})X^{o(1)} .
$$
Indeed $X^2/p^{2r-1}=p^{(2r-1)/3-2\epsilon}$ and $\epsilon<1/6$. For $r=1$ the comparisons are already included in the original collision count. This proves the uniform bound. By the imaginary quadratic class number formula and Siegel's lower bound, its ratio to the class number is at most $X^{3/2+o(1)}/p^{2r-1}=p^{-3\epsilon/2+o(1)}$.

## 3. The integral and Frobenius assertions

The same squarefree progression count with Pólya–Vinogradov as in the affine trace theorem gives $\#\mathcal I\gg X$, since $X\ge p^{1/2+\delta}$ for some fixed $\delta>0$. Its error $O(X^{1/2}p^{1/4}\sqrt{\log p})$ is valid also for $X>p$. Choose a class occurring exactly once for every $D$ as above. Reading those coordinates supplies an integral left inverse to the matrix of the CM sums. The multisets are Frobenius-stable by the uniqueness of the CM models. The orbit of each chosen coordinate under Frobenius occurs only for that same $D$, with each coordinate of multiplicity one. Testing with its characteristic function therefore gives a diagonal entry one or two. This gives the assertion on invariant functions. All asymptotic lower bounds here are ineffective through the class number estimate.
