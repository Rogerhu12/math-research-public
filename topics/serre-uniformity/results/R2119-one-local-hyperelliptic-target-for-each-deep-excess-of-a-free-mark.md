# One locally rational hyperelliptic target for each deep contribution

Use the [Legendre disk theorem](R2119-the-exact-legendre-disk-factorization-and-a-common-vertical-bound.md), the [collision set](R2119-a-small-total-height-and-a-uniform-collision-set-for-all-horizontal-theta-targets.md) $\mathcal B$, and the notation $F,H,\delta_p$ of the [pairwise height theorem](R2119-pairwise-gcd-heights-and-completely-split-finite-mass-for-all-free-marks.md). Work at an actual exceptional pair. Fix a free mark $m$, with normalized value $W_m$, and a place $v$ of $F$ above a rational prime $q$ splitting completely in $F$. Fix a compatible geometric embedding. The source Legendre coordinate $\lambda(P)$ of the ordered two-frame is in $\mathbf Q_q$. Choose a lift to the oriented eight-level modular family. The orientation and ordered two-frame are the actual ones, and the choice of extra level does not change any of the thirty-six values or labels.

Define $D_2(m)$ to be the weighted positive valuation mass of $W_m$ over $2$ if $2$ splits completely in $F$, and zero otherwise. For odd completely split $q$ at a potentially good place, consider the finite set of horizontal zeros of $s_m$ in the disk of this lift. If there is a **unique closest** point $x_v$ in the set for the Legendre distance, and this point carries a smooth hyperelliptic Jacobian, put
$$
           b_v=e_m(x_v)\,v_q(\lambda(P)-\lambda_{x_v}).
$$
Otherwise put $b_v=0$. Also put $b_v=0$ at true poles. We normalize $v_q(q)=1$.

**Theorem (proved).** For every nonzero term, $\lambda_{x_v}$ and $j_{x_v}$ belong to $\mathbf Q_q$. If the marked actual threefold reduces to a product at that place then $q\in\mathcal B$, with $\sum_{q\in\mathcal B}\log q\ll p^2\log(2p)$. Uniformly,
$$
  D_2(m)+\sum_{\substack{q\ {\rm odd}\\q\ {\rm completely\ split\ in}\ F}}
                 \sum_{v\mid q}d_v b_v\log q
   =2H+O\left(\delta_p H+p^2\sqrt{(H+1)\log(2p)}+
                                    p^4\log(2p)\right).           \tag{1}
$$
Here $d_v=[F_v:\mathbf Q_q]/[F:\mathbf Q]$. In particular the error is $o(H)$ when $H/(p^4\log p)\to\infty$. The statement includes nonintegral $j(E)$. The conclusion about local rationality concerns the two indicated scalar coordinates, without imposing rationality of the extra eight-level frame.

## 1. The cost of all other distances

Count all geometric targets $x$ in the finite Galois-stable set $\mathcal T$ of the collision theorem, including all level pairing components. By $h(j_x)=6h(\lambda_x)+O(1)$ for the fixed Legendre rational function, that theorem yields
$$
     |\mathcal T|\ll p^2,\qquad
     \sum_{x\in\mathcal T}h(\lambda_x)\ll p^2\log(2p).
$$
The height relation is the elementary functorial estimate for a fixed degree-six map of projective lines, also obtained by bounding the two homogeneous polynomials above and below via their nonzero resultant. For each rational prime take any embedding into $\overline{\mathbf Q}_q$. Then
$$
  \sum_q\log q
     \sum_{\substack{x,y\in\mathcal T\\\lambda_x\ne\lambda_y}}
             \max(0,v_q(\lambda_x-\lambda_y))\ll p^4\log(2p).     \tag{2}
$$
Indeed the inner multiset of nonzero differences is Galois stable, so its sum can be bounded globally by adding $h(\lambda_x-\lambda_y)\le h(\lambda_x)+h(\lambda_y)+\log2$ over ordered pairs. The inner sum is independent of the chosen embedding.

At a specified place with nonempty root set choose any nearest root $x$ of the mark in the disk, even in case of a tie. For any different root $y$ there the two Legendre values are distinct and
$$
        v_q(\lambda(P)-\lambda_y)\le v_q(\lambda_x-\lambda_y).
$$
In a tie the same bound holds for the distance to $x$ by reversing the ordered pair with a tied root. Thus (2), the absolute horizontal order bound $M$ and $\sum_{v\mid q}d_v=1$ pay for every non-nearest contribution and all the contributions in a tie. The vertical constants in the disk factorization cost only $O(p^2\log(2p))$ in total.

If the unique nearest root $x$ carries a product, at least one other mark $n$ vanishes there. Its contribution to $v_q(W_n(P))$ is at least $v_q(\lambda(P)-\lambda_x)$ by the same disk factorization. Consequently the $m$ contribution of $x$ is bounded by
$$
                M\min(v_q(W_m(P)),v_q(W_n(P))).
$$
All these valuations are nonnegative since $q\nmid2p$ and the source is potentially good. Sum the pairwise gcd bound over the at most 35 other marks. The prime $p$ itself cannot split in $F$ since it is inert in $K$. The positive mass of $W_m$ at completely split places is $2H+O(\delta_p H+p^2\sqrt{(H+1)\log(2p)})$ by §3 of the pairwise height theorem and its upper bound (5). True poles contribute no positive part by (4) there for large $p$. This proves (1). At a smooth hyperelliptic target just the one mark vanishes, so reduction to a product gives a new vanishing mark and hence a prime in $\mathcal B$.

## 2. Descent of the nearest coordinate

Over $\mathbf Q_q$ the source, its two-frame and the actual oriented $p$-operator are defined, since the sign is trivial and all elliptic two-torsion is rational at a completely split place. More explicitly the endomorphism on $E[p]$ transforms by the Cartan sign, so it commutes with this decomposition group. After passing to the Legendre equation there can be a scalar quadratic twist, which does not change the operator. At a potentially good place this Legendre equation has unit discriminant for odd $q$ and gives a good model.

In the residue disk of $\lambda(P)$ the sheet specified by that $p$-operator and the two-frame, forgetting the extra eight-frame, is invariant under local Galois. Indeed the finite étale choice of the operator specializes to a rational point in the closed fibre and lifts uniquely on this sheet. The extra level does not change the zero condition on the sheet. To check this directly, the first two-gluing gives the intermediate cube and the odd isogeny identifies its two-torsion with that of the threefold. The label $m$ uses only this two-frame and the fixed multiplicity basis. Changing the eight-frame above the same two-frame has no effect on the labeled threefold or its evaluation. Any such change lifts throughout the disk by finite étaleness. Therefore the set of Legendre coordinates of the zeros being compared is invariant under $\operatorname{Gal}(\overline{\mathbf Q}_q/\mathbf Q_q)$, even when a conjugate marked point initially uses a different eight-frame. The distance to $\lambda(P)$ is invariant as well. Uniqueness fixes the nearest coordinate, so it lies in $\mathbf Q_q$, and the rational Legendre formula gives the same for $j_{x_v}$.
