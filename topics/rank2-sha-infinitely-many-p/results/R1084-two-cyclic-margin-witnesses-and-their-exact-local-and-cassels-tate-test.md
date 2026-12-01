# The two cyclic norm witnesses give an exact order-p obstruction on the original margins

**已证明（同一双三次选择及两方向 usual 计算下）。** Denote the old and fourth coordinate generators of $G=\operatorname{Gal}(N/K)$ by $s,t$. Write $C_s=N^{\langle t\rangle}$ and $C_t=N^{\langle s\rangle}$. Choose actual witnesses $P_s\in E(C_s)$ and $P_t\in E(C_t)$ of
$$N_{C_s/K}P_s=N_{C_t/K}P_t=Z.$$
The complete neutral-plane norm obstruction is $z=\delta_N Z\in\Sha(A_N/K)[p]$. As proved in [the three point-orbit coordinates](R1084-both-protected-classes-in-the-complete-neutral-heegner-point-orbit.md), there is an actual $Y\in E(N)$ with both partial norms equal to the base point $Z$.

Consider the fiber product $F=\operatorname{Res}_{C_s/K}E\times_E\operatorname{Res}_{C_t/K}E$, with the two arrows to $E$ given by norm. There is an exact sequence of abelian varieties
$$0\longrightarrow B_{st}\longrightarrow\operatorname{Res}_{N/K} E
 \xrightarrow{\Phi} F\longrightarrow0.$$
Over a splitting field $\Phi$ is the homomorphism sending an array to its two lists of row and column sums. Given those lists with equal total one can fill one row and column last, so the map is surjective with connected kernel having lattice $I_s I_t$. These arrows descend and all norms have their actual integral normalization.

The global class $a=\delta_\Phi(P_s,P_t)\in H^1(K,B_{st})$ has exact order $p$. The inclusion $B_{st}\to A_N$ sends it to $z$. Indeed the common total $F\to E$ composed with $\Phi$ is the complete norm, giving the literal map of exact sequences. The original norm obstruction gives $z\ne0$. Conversely, the actual point $P_s+P_t-Y\in E(N)$ maps to $p(P_s,P_t)$: for example its $C_s$-margin is $pP_s+Z-Z$, and the same calculation holds at $C_t$. This proves the order claim without first supposing that $a$ is everywhere locally trivial.

The following test is exact for these original witnesses. At an $s$-inertia mark, the $K$-place lies below a totally ramified cyclic extension $L/K_v$ in $C_s$, splits into $p$ branches in $C_t$, and has these same $p$ copies of $L$ in $N$. Thus the point map at $v$ is
$$(T_j)_{j=1}^p\ \longmapsto\
 \left(\sum_{j=1}^p T_j,\ (N_{L/K_v}T_j)_{j=1}^p\right),\qquad T_j\in E(L).$$
The pair of margins is in its image precisely when every individual branch $P_{t,j}$ is in the local point norm. The condition is necessary. If it holds, choose one inverse image of each individual margin. Their sum differs from $P_s$ by a point in $\ker N_{L/K_v}$ because the totals agree. Add this difference to one chosen inverse image. At this good prime of residue characteristic different from $p$ the local norm condition is exactly that the reduction of $P_{t,j}$ lie in $pE(k_v)$. Indeed norm reduces to multiplication by $p$ on the common residue group; adjusting a base lift on the formal kernel is possible since multiplication by $p$ there is invertible. The $t$-inertia test is the same with the actual $P_{s,j}$ on the split $C_s$ branches. It is the full list of all marked branches that enters this criterion.

Outside the original marks the study and fixed bad places split, where the array construction is surjective on points. At all other finite places the splitting algebras are unramified and $E$ has good reduction. The split product, its margins, and its connected kernel descend over the unramified integer ring as abelian schemes. The smooth surjective margin map is onto on residue points by Lang's theorem for the connected abelian kernel, and smooth lifting then supplies an integral local solution for the prescribed margins. Complex places split as well. Consequently $a$ is everywhere usual if and only if the displayed residue tests hold at every original mark. If a test fails it exhibits a nonzero localization of this specified order-$p$ WC class.

When all tests hold, the genuine ordinary Cassels--Tate pairings have the two values
$$\langle a,\eta_{st}\rangle_{B_{st}}
  =\langle z,\eta\rangle_{A_N}\ne0,\qquad
 \langle a,\xi_{st}\rangle_{B_{st}}=0.$$
Here $\eta$ is [the explicit marked tester](R1084-explicit-marked-dual-for-the-neutral-plane-norm-obstruction.md), $\eta_{st}$ is its image in $B_{st}^\vee$, and $\xi_{st}$ is the image of [the specified strict elliptic class](R1084-specified-old-strict-ordinary-class-over-the-neutral-plane.md). They are the two independent negative classes identified by the genuine mixed calculation. The first equality follows from the inclusion $B_{st}\to A_N$ and its dual. For the second use $B_{st}\to\operatorname{Res}_{N/K}E$; exactness sends $a$ to zero in WC on this variety, and $\xi_{st}$ comes from its dual via precisely that map. Both applications are ordinary Cassels--Tate functoriality on the actual classes. In the other case the nonzero residue branch is the conclusion; no ordinary pairing on a class failing the local condition is asserted.
