# Local detection between two last edges in every deep auxiliary layer

**Proved.** Let $p$ be sufficiently large, let $E/\mathbf Q_p$ have potentially good supersingular reduction, and let $r\not\equiv0,\pm1\bmod p$ be any prime. For **each** $n$ with
$$
                                r^{n-2}\ge p^5                 \tag{1}
$$
there are two cyclic subgroups $C_1,C_2\subset E[r^n]$ of order $r^n$ with the same subgroup $B$ of order $r^{n-1}$ such that their $u_{r^n}$ ratio has nonzero class modulo local $p$-th powers. Equivalently, at some actual endpoint $E/B$ the last two cyclic $r$-isogenies, both different from the dual of the incoming edge, satisfy
$$
       \left[\frac{u_r(E/B,C_1/B)}{u_r(E/B,C_2/B)}\right]\ne0      \tag{2}
$$
in the multiplicative group of the local projective $r^n$-division field modulo $p$-th powers. The equivalence uses multiplicativity of the discriminant ratio under composition. The point of fixing $B$ is that this detects the part of the permutation module lost by summing over the last extensions of each subgroup.

## 1. Endpoints with a specified last direction

Use Section 1 of
[the large-degree local detection theorem](R2119-unconditional-local-detection-at-all-large-cyclic-degrees-in-every-supersingular-disc.md)
with projective markings modulo $p$, so $V=V_1\ll p^4$. Write $k=n-1$, and let $N_j(y)$ count cyclic paths from the identity marking to vertex $y$ of length $j$. Set $d_0=1$ and $d_j=(r+1)r^{j-1}$ for $j>0$. The squared norm estimate from Section 2 there gives
$$
        \|N_j-(2d_j/V)\mathbf1_{\text{compatible part at }j}\|_2
                                                 \le 2(j+1)r^{j/2}.
$$
For an oriented edge $e:z\to y$ let $P_k(e)$ count paths of length $k$ whose last edge is $e$. With $\bar e$ the dual,
$$
                          P_k(e)=N_{k-1}(z)-P_{k-1}(\bar e),
                              \qquad P_0=0 .
$$
All terms of the iterated recursion for compatible $e$ have their compatible degree square class. Their main terms sum to $2r^{k-1}/V$ by $\sum_{i=0}^{k-1}(-1)^i d_{k-1-i}=r^{k-1}$. On oriented edges the pullback of a vertex function by either endpoint multiplies its counting norm by $\sqrt{r+1}$. Thus the total error in this norm is at most
$$
                  2\sqrt{r+1}\sum_{j=0}^{k-1}(j+1)r^{j/2}
                               \ll \sqrt{r+1}\, k r^{(k-1)/2}.
$$
Among the $(r+1)V/2$ compatible final edges the fraction missed is consequently $O(k^2V/r^{k-1})=o(1)$ by (1), uniformly in $r,n$. This count keeps edge multiplicities even when several targets are isomorphic.

At each geometric supersingular $Y$ choose two $r$-lines $D_1,D_2$ for which the logarithmic derivative of $u_{D_1}/u_{D_2}$ is nonzero on the deformation disc. They exist by the two logarithmic moments of
[the elliptic-disc theorem](R2119-auxiliary-logarithmic-moments-and-uniform-detection-in-both-elliptic-residue-discs.md).
We explain the choices with markings precisely below. At most two of the $r+1$ possible incoming directions forbid one of these lines as an outgoing line. Even when $r=2$ at least a third of the incoming directions are allowed.

## 2. A comparison of marked deformations

Let $X$ denote the special fibre of a chosen good model over an extension of absolute ramification index $e\le6$. Complete and enlarge the residue field as necessary. Work with smooth one-parameter deformation spaces with identified special fibre, so that even at $j=0,1728$ the parameter is a stack parameter before the finite automorphism quotient. These are power series discs over the Witt ring. They may be obtained by adjoining a prime-to-$p$ fine marking and using the smooth moduli curve. Fix an unramified origin in the source disc and let $t$ be the value of its parameter on the actual lift, with $v_p(t)>0$.

Precomposition by a chosen $h\in(\mathcal O/p\mathcal O)^\times$, $\mathcal O=\operatorname{End}(X)$, permutes the compatible marked endpoints when its norm is a square. We show that one can choose $h$ so that any two realized endpoints
$$
                        (Y,[f]),\qquad (Y,[fh])
$$
give two lifts of the marked $Y$ whose parameters differ by valuation at most one. We use target identifications realizing these displayed markings, and multiply $h$ by a scalar to arrange norm one modulo $p$. If the two actual isogenies are $f,f'$ in characteristic $p$, we can take $f'\equiv fh\bmod p$ after changing the target sign, since their degrees are both $r^k$.

**Case $v_p(t)<1$.** Choose $h$ with norm-one residue in $\mathcal O_p/\mathcal P=\mathbf F_{p^2}$ whose square is not one. The induced isogeny maps of deformation discs are power series over unramified integers. The two constant terms vanish modulo $p$. Their linear terms modulo $p$ are units with ratio $(dh)^2$ by the Kodaira–Spencer identity: the alternating pairing scales by the common degree and the source differential multipliers enter squared. In compatible trivializations this is also the identity used in (3) of
[the marked isogeny expansion](R2119-a-fixed-quaternion-theta-coefficient-for-the-actual-b2-torsion-corrections.md).
Here the ratio is not one. Evaluating the two power series at $t$, the linear difference strictly dominates the constant and all higher terms. The valuation of the parameter difference is $v_p(t)$.

**Case $v_p(t)\ge1$, including the center.** Choose $h=1+\Pi$ modulo $p\mathcal O_p$ for a uniformizer $\Pi$ of the division order. Its reduced norm is one modulo $p$ since the residue is one. If the two endpoint parameters agree modulo $\varpi^{e+1}$, where $\varpi$ is a uniformizer of the good-model field, their lifts with the specified special-fibre identifications are isomorphic over $S=R/(\varpi^{e+1})$. Composing the second isogeny with the dual of the first, in the order $\widehat f f'$, and subtracting the scalar $[r^k]$ gives an endomorphism of the lifted source over $S$. Its special-fibre endomorphism $a$ satisfies
$$
                           a\equiv r^k\Pi\bmod p\mathcal O_p .
$$
Thus $v_p(\deg a)=1$ by $\mathcal P^2=p\mathcal O_p$. Both $a$ and its dual have zero differential in the special fibre, since $X$ is supersingular. The lifted source modulo $p$ is constant, as $t$ is zero there. Any endomorphism of this constant deformation modulo $p$ is the constant lift of its reduction by rigidity of homomorphisms of abelian schemes across nilpotent thickenings. Hence both lifted differential multipliers belong to $p S$. Their product is zero in $S$, whereas it equals $\deg a$, nonzero in $S$ since $p\ne0$ there. The dual identity follows either from the isogeny or by rigidity applied to the composition and the scalar $[\deg a]$. This contradiction proves the parameter separation.

## 3. Choosing both final edges and detecting the difference

For precision about target identifications, consider the permutation of compatible **incoming edges** obtained by precomposing all the markings along an edge by $h$. It preserves the underlying target and its reverse kernel direction. For each marked endpoint choose a representative $(Y,[f])$ and two derivative-distinct lines on that representative. The image edge is compared on the representative $(Y,[fh])$ obtained by transport, using the very same two lines. The stabilizer $\{\pm1\}$ acts trivially on lines. Even if the permutation fixes an isomorphism class, these representative choices and the comparison in Section 2 are still valid.

A fraction at least $1/3$ of the compatible incoming edges avoid both forbidden directions. The fraction of edges missed by the walks, or whose images under this permutation are missed, is $o(1)$. Pick an allowed edge with both realizations. Lift the two paths from the actual source using their unique prime-to-$p$ kernels. By Section 2 their terminal parameters $t_1,t_2$ in the common target disc satisfy $0<v_p(t_1-t_2)\le1$.

Let $V$ denote the ratio of the units of the two chosen lifted lines on that disc. The unit logarithmic derivative gives
$$
                    v_p\big(V(t_1)/V(t_2)-1\big)
                             =v_p(t_1-t_2)\le1 .
$$
All these marked points are defined after unramified extension of the same good-model field. A principal unit which is a $p$-th power there has difference from one of valuation strictly greater than one by the binomial theorem. Thus $V(t_1)$ and $V(t_2)$ cannot both be $p$-th powers. Choose a path on which the class is nonzero. The two allowed outgoing edges extend its kernel $B$ to two cyclic kernels $C_1,C_2$ of the required order. Their ratio already has nonzero class in the indicated projective division field, proving (2).

This compares actual neighbors above a single prefix at every sufficiently deep layer. It does not imply nonvanishing at the first star by taking traces down the tower.
