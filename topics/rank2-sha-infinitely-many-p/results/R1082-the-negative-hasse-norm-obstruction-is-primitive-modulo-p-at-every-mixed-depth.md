# The negative Hasse norm obstruction is primitive modulo $p$ at every mixed depth

**已证明。** 对同一个深辅助素数的每一个混合层，固定负点的通常范数障碍在整个辅助范数核的 $\Sha$ 中都不能被 $p$ 整除。每层都有一个阶恰为 $p$ 的 Cassels–Tate 对偶类检测它。这个结论也适用于最上层和完整 Heegner 点在 $p$-完成点格中为零的斜率。

Retain the fields, points, and identifications of [the negative norm obstruction](R1082-a-fixed-negative-point-fails-the-global-norm-in-every-mixed-unramified-extension.md). In particular $C/K$ is the prescribed old degree-$p$ field, $x\in\operatorname{Sel}_p(E/K)^+$ is its non-point class, and $Z\in E(K)^-$ is the fixed negative point. At the inert rational prime $t$, the finite evaluations of $x$ and $Z$ are nonzero in opposite Frobenius lines of $E(\mathbf F_{t^2})/p$. Write $L=L_i$ for the pure subfield of degree $p^i$ at $t$, $U=CL$, $a=v_p(t+1)$, and $1\le i\le a$. Let $D$ be any of the cyclic degree-$p^i$ mixed fields fixed by an order-$p$ diagonal subgroup with nontrivial projections to both circles. Put $B=\ker(\operatorname{Res}_{U/D}E\to E)$ and $\delta_D Z\in\Sha(B/D)[p]$ for the boundary of $Z$.

We prove an inclusion on the whole usual Selmer group of the elliptic curve over $U$. For $f\in\operatorname{Sel}_p(E/U)$ take the two genuine corestrictions
$$
 g=\operatorname{cor}_{U/L} f,\qquad
 b=\operatorname{cor}_{U/D} f.
$$
Both are usual: local corestriction of a finite Kummer class is the Kummer of the local point norm. Each old marked place splits completely in $L/K$. At every one of its branches over $L$, the extension $U/L$ is totally ramified of degree $p$ and $E$ has good reduction in residue characteristic different from $p$. The residue fields agree. The norm of a point reduces to $p$ times its reduction, and the formal reduction kernel is uniquely $p$-divisible. Thus $g$ has zero local value at every individual old branch. The [whole old-strict calculation, including the top layer](R1082-the-only-usual-class-lost-from-each-pure-deep-layer-is-the-prescribed-class.md) gives
$$
 g\in k\,\operatorname{res}_{L/K}x,\qquad k=\mathbf F_p .
$$

Over the place of $K$ at $t$, both $L/K$ and $D/K$ are totally ramified of degree $p^i$, and $C/K$ splits. There are exactly $p$ places $w$ of $U$ over $t$, and exactly one such place $v_L,v_D$ in each of $L,D$. For each $w$, the inclusions of completed fields give the literal equalities
$$
 L_{v_L}=U_w=D_{v_D}
$$
inside $U_w$, since both local degrees from the intermediate fields to $U$ are one. All have the canonically identified residue field $\mathbf F_{t^2}$. In computing the two corestrictions one transports the $p$ local Kummer classes to $L_{v_L}$ and $D_{v_D}$ respectively. The two transports for a branch induce the same identification on the residue field: both extend the identity on the residue field of $K_t$, already the whole residue field. The finite Kummer group at these places is identified by reduction with $E(\mathbf F_{t^2})/p$. It follows that the two local values are exactly the same sum of the same $p$ residue-point classes, with multiplicity one for each branch. In particular
$$
 \operatorname{loc}_{v_D} b
   =\operatorname{loc}_{v_L} g
   \in k\,x(t)\subset E(\mathbf F_{t^2})/p .
$$
The identification also carries the Kummer of $Z$ to its original nonzero negative evaluation. Consequently $\kappa_p(Z)$ over $D$ is outside the image of $\operatorname{cor}_{U/D}\operatorname{Sel}_p(E/U)$.

For completeness, suppose $\delta_D Z=p\eta$ for a usual class $\eta$ of $B/D$. Let $e_g$ be a cocycle for $\eta$ and let $Q\in(\operatorname{Res}_{U/D}E)(\overline D)$ be a norm-preimage of $Z$. Adding a point of $B(\overline D)$ to $Q$ makes $p e_g=gQ-Q$. Choose $pR=Q$. The cocycle $gR-R-e_g$ then takes values in $(\operatorname{Res}_{U/D}E)[p]$ and its norm is the $p$-Kummer of $Z$. At a place of $D$ write $e_g=gP_v-P_v$ locally. The displayed cocycle is the Kummer of the local rational point $Q-pP_v$. Shapiro therefore supplies exactly the usual $f$ just excluded. This proves $\delta_D Z\notin p\Sha(B/D)$.

The finite nondivisible quotients of the usual $p$-primary groups for $B$ and $B^\vee$ are in perfect Cassels–Tate duality; see [Milne, Arithmetic Duality Theorems, I, Theorem 6.13(a)](https://www.jmilne.org/math/Books/ADTnot.pdf). The annihilator of the order-dividing-$p$ subgroup on the dual side equals $p$ times the first finite quotient. Divisible subgroups do not affect the test, and a dual quotient class of order $p$ has a representative of order $p$ after subtracting a divisible element. Hence there exists $\eta_D\in\Sha(B^\vee/D)[p]$ with $\langle\delta_D Z,\eta_D\rangle\ne0$. This detects the auxiliary norm boundary for every selected $i,D$. Its relation to the divisibility of the original base elliptic class $\xi$ is a further question.
