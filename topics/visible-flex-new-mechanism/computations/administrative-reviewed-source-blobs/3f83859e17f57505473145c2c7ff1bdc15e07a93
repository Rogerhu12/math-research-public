# The Gauss equation and both material Hessians in a moving plane of physical positions

Take a positive material metric $g$ and three actual, synchronously labelled Cartesian fields $X_0,X_1,X_2$. They can be three complete macroscopic positions or three positions at the same time in three complete trajectories. Write $V_\alpha=X_\alpha-X_0$ and $V=(V_1,V_2)$. The [first-jet completion for two physical differences](R940C-two-independent-physical-differences-and-the-complete-material-gram-jet.md) describes all possible differentials of $Y=X_0+Vw$ at one point. The second-order condition below determines both Hessians of $w$ and gives a scalar trigonometric polynomial in the remaining angle. It applies on the open set $\operatorname{rank}V=2$, where the proposed tangent frame is transverse to the plane normal as specified below.

## The second form depends on one angle

Use positively oriented material coordinates $p^1,p^2$. Fix $w$ at one material point. Put $e=(V_1\times V_2)/|V_1\times V_2|$, choose $U=(u,e\times u)$ as a proper orthonormal plane basis, and choose $G$ with $G^\top gG=I$ and $\det G>0$. With $B_i=X_{0,i}+\sum_\alpha w_\alpha V_{\alpha,i}$ and $a=e^\top BG$, assume $|a|<1$. Write $L=(I-a^\top a)^{1/2}$ and $K=U^\top V$. For each $O\in O(2)$ the complete candidate tangent matrix $T$ and coefficient slopes $w_i$ are given by
$$
 TG=e a+UO L,\qquad
 Dw=K^{-1}(O L-U^\top BG)G^{-1}.
$$
Here $T_i$ are columns. The unit normal $N=(T_1\times T_2)/\sqrt{\det g}$ satisfies $b=e\cdot N=(\det O)\sqrt{1-|a|^2}$. Indeed the oriented area of the plane projection of $TG$ is $\det(OL)$. Thus $b$ is bounded away from zero on each compact range $|a|\le 1-\delta$.

Denote the Christoffel symbols of the original material by $\Gamma^k_{ij}$. Form the three symmetric entries
$$
 R_{ij}=X_{0,ij}+\sum_{\alpha=1}^2
 (w_\alpha V_{\alpha,ij}+w_{\alpha,i}V_{\alpha,j}+w_{\alpha,j}V_{\alpha,i}),
 \qquad M_{ij}=e\cdot(R_{ij}-\Gamma^k_{ij}T_k).
$$
For an isometry, $Y_{ij}=\Gamma^k_{ij}T_k+h_{ij}N$. Also $Y_{ij}=R_{ij}+Vw_{ij}$. Projecting on $e$ gives every entry of the second form and then every coefficient Hessian:
$$
 h_{ij}=M_{ij}/b,\qquad
 w_{ij}=V^+(\Gamma^k_{ij}T_k+h_{ij}N-R_{ij}).
$$
Here $V^+=(V^\top V)^{-1}V^\top$. The last parenthesis lies exactly in the plane, by the first equation. Conversely these choices give that Cartesian two-jet and its correct first derivatives of the three metric coefficients. For an isometric patch the additional necessary Gauss equation is
$$
 P(\chi)=\det M(\chi)-K_g(\det g)b^2=0 .
$$
If $g$ comes from a known reference immersion $X^g$, both $\Gamma$ and $K_g$ can be obtained from its six Cartesian entries, using $\Gamma^k_{ij}=g^{k\ell}X^g_\ell\cdot X^g_{ij}$ and $\det(N^g\cdot X^g_{ij})/(\det g)$. The pointwise formulas use only the supplied two-jets. For smooth isometries this necessity is the usual Gauss equation. For two $C^2$ immersions inducing the same $C^1$ metric, orthonormalizing the coordinate tangents in the same order gives the same continuous Levi-Civita connection one-form in both frames. Its distributional exterior derivative is the normal connection product giving Gauss curvature times material area, by the weak product rule for the $C^1$ frames. Both extrinsic curvature densities are continuous and therefore agree pointwise.

For either fixed sign of $\det O$, write $O$ as a rotation of angle $\chi$ times a fixed orthogonal matrix of this sign. Then $T_i,w_i$ and each $M_{ij}$ are affine in $(\cos\chi,\sin\chi)$. Consequently $P=A+B\cos\chi+C\sin\chi+D\cos 2\chi+E\sin 2\chi$. Under $t=\tan(\chi/2)$ the polynomial $(1+t^2)^2P$ has its five coefficients, in ascending order,
$$
 A+B+D,\quad 2C+4E,\quad 2A-6D,\quad 2C-4E,\quad A-B+D .
$$
The missing angle $\pi$ is checked directly. The identically zero polynomial allows every angle in that handedness. A nonzero polynomial has at most four roots on the projective real line, counted with multiplicity. If no root exists, the minimum of $|P|$ follows by checking the stationary points of $P$, including the constant case. This can prioritize a numerical change. An interval-certified nonzero value for the minimum excludes only exact second-order compatibility at these prescribed material values and physical alternatives. It does not exclude a small $C^0$ metric error for the original problem.

## Local transport and its scalar curvature

For the differential statement suppose the inputs are smooth on a coordinate patch. The same proof works with $e,s$ of class $C^3$ and $g$ of class $C^2$, which ensure $C^1$ horizontal vector fields. Write $s=e\cdot X_0$. The affine plane constraint is $e\cdot Y=s$. The state over a material point consists of $Y$ in that plane and an oriented tangent frame $T,N$ for $g$ satisfying $e\cdot T_i=s_i-e_i\cdot Y$, with $b=e\cdot N\ne0$. The Christoffel expression above is equivalently
$$
 b h_{ij}=(\nabla_g^2s)_{ij}-(\nabla_g^2e)_{ij}\cdot Y-e_i\cdot T_j-e_j\cdot T_i .
$$
Define horizontal operators $D_i$ by their projection $\partial_i$ on the base and by their action on the state:
$$
 D_iY=T_i,\qquad D_iT_j=\Gamma^k_{ij}T_k+h_{ij}N,\qquad
 D_iN=-h_{ij}g^{jk}T_k .
$$
These operators preserve the scalar plane constraint, its two differentiated constraints, the frame metric and orientation. This follows on differentiating those constraints once, using the displayed formula for $b h_{ij}$. The commutator $[D_1,D_2]$ annihilates $Y$ by symmetry of $\Gamma$ and $h$. It acts on the frame by a common skew operator $\omega\times$, since it projects to zero on the base and preserves all frame inner products. Commuting the differentiated constraints gives $(e\times\omega)\cdot T_i=0$ for both tangents. Thus $e\times\omega$ is parallel to $N$ and perpendicular to $e$. Since $e\cdot N\ne0$, $\omega$ is parallel to $e$.

The component of frame curvature along $N$ is, up to the orientation convention, $\sqrt{\det g}(K_g-\det h/\det g)$. This follows by projecting $[D_1,D_2]T_j$ on $T_k$, where the terms are the intrinsic curvature of $\Gamma$ and $h_{1j}h_{2k}-h_{2j}h_{1k}$. Its vanishing therefore forces $\omega=0$. If the Gauss equality holds throughout an open part of the state bundle, or on a smooth state submanifold to which both $D_i$ are tangent, their horizontal fields commute there. Local commuting flows then integrate through each of its states to a genuine isometric $Y$ in the prescribed planes. A root chosen separately at each material point need not define such a submanifold. An initial root alone does not imply persistence along either flow. Extension between patches requires consistent states at overlaps and trivial holonomy along closed paths used for continuation. The classical commutator assertion imposes the additional regularity stated here. The pointwise second-jet test and the construction of smooth global trials from its outputs do not differentiate the given two-jets.

## Application to the moving R940C bodies

For each studied time on the recorded $85$ and $47$ alternatives and their physical bend variants, a choice of $w$ and either handedness gives a finite angular root problem. Recover the value, two slopes and three Hessian entries for each scalar. Fit these six entries to each of two common spatial and temporal coefficient fields. In particular, six independent per-point adjustments do not supply the derivatives of a global field. For each selected proposal, re-evaluate the actual position, its two-jets and both end shapes, including all three Gram entries, curvature, both ordered contacts and the two independent size requirements. This calculation may also use the full independent Cartesian coordinates. Points where the two differences become dependent, and points where $b=0$, require a different parametrization or a direct Cartesian step. No division by a vanishing area or vanishing support is required by the general physical search.

## Recovering a surface by two successive integrations on the material

Consider a compact material rectangle in the rank-two region. Use a single smooth choice of the two columns of $U$, and fix one component of $O(2)$. Lift its angle to a real coordinate on each required interval. Use the state $q=(w_1,w_2,\chi)$ and the tangent matrix $T$ above. Everything below stays in a compact state region on which $\operatorname{rank}V=2$, the eigenvalues of $g$ stay positive and $|b|$ is bounded away from zero.

The horizontal right-hand sides can be recovered from the original position two-jets. Denote the two entries in the $i$th column of $Dw$ by $W_i$. In the convention $O=R(\chi)O_0$, $\partial_\chi T_j=e\times T_j$. Form
$$
 C_{ij}=\Gamma^k_{ij}T_k+h_{ij}N
       -\left(\partial_i+W_i\cdot\partial_w\right)T_j,\qquad
 H_i=\frac{\sum_j C_{ij}\cdot(e\times T_j)}
           {\sum_j |e\times T_j|^2},\qquad F_i=(W_i,H_i).
$$
The indicated partial derivative in $p$ holds the state fixed. Its evaluation uses the second derivatives of the actual donors and the first derivatives of $g$. The denominator is positive: two independent tangents cannot both be parallel to $e$. The horizontal derivative on the frame in the preceding section projects to $W_i$ in the two weight coordinates. At the fixed base and weight slopes its only remaining freedom is a scalar multiple of the simultaneous rotation $e\times T_j$. This gives $C_{ij}=H_i(e\times T_j)$ and the displayed formula. Thus $D_i=\partial_i+F_i\cdot\partial_q$ in these coordinates.

For the ordered bracket $[D_1,D_2]=D_1D_2-D_2D_1$, write $e_3=(0,0,1)$ in **state** coordinates. Then
$$
 [D_1,D_2]q=e_3 f,\qquad
 f=\frac{\sqrt{\det g}}{b}\left(\frac{\det h}{\det g}-K_g\right).
$$
Indeed its weight components vanish because it annihilates $Y$ and $V$ is injective. On the tangent frame its remaining action is $f(e\times T_j)$. With $R(\partial_1,\partial_2)=\nabla_1\nabla_2-\nabla_2\nabla_1$, the intrinsic contribution to $[D_1,D_2]T_1\cdot T_2$ is $-K_g\det g$. The second-form contribution is $h_{11}h_{22}-h_{12}^2$. On the other hand $f(e\times T_1)\cdot T_2=f b\sqrt{\det g}$, giving the stated sign.

Write $x=p^1,y=p^2$. Starting with a state at one bottom corner, solve $q_x=F_1$ on $y=0$ and then $q_y=F_2$ on each vertical interval. These are ordinary differential equations. They prescribe one actual field $Y=X_0+Vw$. On this particular sweep set
$$
 v=q_x-F_1,\qquad A(x,y)=\partial_qF_2(x,y,q(x,y)).
$$
In the smooth case differentiation of the vertical equation, followed by subtraction of the total vertical derivative of $F_1$, gives exactly
$$
 v_y=A v+e_3 f,\qquad v(x,0)=0,\qquad
 v(x,y)=\int_0^y\Phi_x(y,t)e_3 f(x,t)\,dt .
$$
Here $\partial_y\Phi_x(y,t)=A(x,y)\Phi_x(y,t)$ and $\Phi_x(t,t)=I$. In particular **the only forcing term is the Gauss error along the constructed surface of states**. This is a posteriori information about the one chosen sweep. Selecting a different angular root at every evaluation does not produce it.

Let $\Pi(w_1,w_2,\chi)=(w_1,w_2)$. The physical errors are the exact identities
$$
 Y_y=T_2,\qquad Y_x=T_1+d,\qquad d=V\Pi v .
$$
The identity $\Pi e_3=0$ gives a second factor of strip width. For $0\le y\le h$, using Euclidean operator norms and $L\ge\sup\|A\|$ on the sweep,
$$
 |d(x,y)|\le \|V(x,y)\|\,\sup|f|\,
 \begin{cases}
 (e^{Ly}-1-Ly)/L,&L>0,\\
 0,&L=0 .
 \end{cases}
$$
In fact $\|\Pi\Phi_x(y,t)e_3\|\le\|\Phi_x(y,t)-I\|\le e^{L(y-t)}-1$. The actual position derivative is $T+d\,dx$, whence, at a point with $\epsilon=|d|\sqrt{g^{11}}$,
$$
 \|g^{-1/2}((dY)^\top dY-g)g^{-1/2}\|_{\rm op}
 \le 2\epsilon+\epsilon^2 .
$$
The estimate also follows directly with $|V\Pi\int\Phi e_3 f|$ in place of its absolute upper bound, preserving cancellation of the signed curvature error. These inequalities integrate over one strip. If independently fitted strips overlap, their states, physical positions and derivatives still have to agree in the overlaps.

There is a low-regularity case in which the integral identity and the zero-defect construction survive without differentiating $K_g$. Suppose the three physical positions and an actual isometric reference immersion defining $g$ are $C^2$ on a neighborhood of the closed rectangle. Approximate all four in $C^2$ on that rectangle by smooth maps. Use each approximating reference's own induced metric and extrinsic Gauss curvature. The original material $g$ remains the limiting prescribed metric. Compact transversality permits a common local frame and state chart on slightly smaller rectangles; the approximating sweeps stay inside them by continuous dependence. The functions $F_i$, their vertical derivatives $\partial_qF_i$, and $f$ converge uniformly on compact state regions: their expressions are smooth algebraic and trigonometric functions of the physical two-jets, the positive Gram matrices and the state, with all relevant denominators separated from zero. In particular $\partial_q$ requires no third physical derivative. Use the same initial chart coordinates for the approximating bottom corner. The two ODE solutions and the fundamental matrices converge uniformly by the integral equations and Gronwall's inequality. The variation-of-constants formula above therefore makes the smooth $q_x$ converge uniformly as well; $q_y=F_2$ converges directly. The limiting sweep is $C^1$ and satisfies the same integral identity. If its $f$ vanishes everywhere it satisfies both horizontal equations, $dY=T$, and $T$ is $C^1$. Hence the resulting $Y$ is a genuine $C^2$ isometry on the rectangle. When $f$ is nonzero, this argument gives a first-derivative bound and supplies no general second-derivative control of $Y_x$. Smooth actual positions and a fresh curvature and normal-ball evaluation are required for physical numerical trials.

## The tangential case and a bounded second-order fit on both sides

Keep the rank-two hypothesis on the physical differences $V$. At a point with $|a|=1$ the tangent plane of a first-order isometry contains $e$. In the positively oriented orthonormal material frame put $\alpha=a^\top$ and $\gamma=J\alpha$, where $J$ denotes positive rotation by $\pi/2$. Every first-order completion has
$$
 (TG)\alpha=e,\qquad (TG)\gamma=d,\qquad
 |d|=1,\quad d\perp e,\qquad N=e\times d .
$$
These assertions follow from equality in the unit-vector Cauchy–Schwarz inequality for $(TG)\alpha$ and from orthogonality of the two image columns in the frame $(\alpha,\gamma)$. Conversely those two images define an isometry of tangent planes, and $Dw=V^+(T-B)$ is uniquely determined. The two handedness parametrizations on $|a|<1$ have the same circle of tangent frames at this boundary.

Use $M$ as in the first section. At $b=0$, the second-order position and Gauss requirements reduce to
$$
 M_{11}=M_{12}=M_{22}=0,\qquad \det h=K_g\det g .
$$
For necessity project $R_{ij}+Vw_{ij}=\Gamma^k_{ij}T_k+h_{ij}N$ on $e$. For sufficiency, any symmetric $h$ with the required determinant gives $w_{ij}=V^+(\Gamma^k_{ij}T_k+h_{ij}N-R_{ij})$. Projection onto the plane produces the entire required vector because its component along $e$ vanishes. Thus the constructed two-jet has the prescribed metric and its first derivatives and satisfies the Gauss equation. This is a pointwise compatibility statement. On an actual patch, the weights, slopes and Hessians must belong to two functions there. If a positive curvature cap $\kappa$ is imposed, such an $h$ exists exactly when $|K_g|\le\kappa^2$ in addition to $M=0$. In an orthonormal frame take eigenvalues $\sqrt{|K_g|}$ and $\operatorname{sign}(K_g)\sqrt{|K_g|}$, with both zero for $K_g=0$. Writing $d=u\cos\chi+(e\times u)\sin\chi$, all three entries of $M$ are affine in $(\cos\chi,\sin\chi)$. Solve their three real linear equations and intersect the solution affine space with the unit circle. If equality fails, the squared weighted norm of the three equations is trigonometric of degree at most two; its extrema can be determined by its derivative on the full circle, including the missing half-angle point and the constant case.

For any $|a|\le1$ and any one first-order completion, minimize the error in the actual Cartesian second jet under the exact Gauss determinant and absolute principal-curvature cap. Whiten the material metric by setting $\widehat h=G^\top hG$ and $\widehat M=G^\top M G$. For each proposed $\widehat h$, choose the three physical weight Hessians by the same $V^+$ formula. The full residual has only its component along $e$ left:
$$
 R_{ij}+Vw_{ij}-\Gamma^k_{ij}T_k-h_{ij}N=e(M_{ij}-b h_{ij}).
$$
This choice minimizes the Frobenius norm of the whitened Cartesian residual over the three Hessian columns, since its in-plane and out-of-plane parts are orthogonal and the in-plane part can be made zero. The remaining problem is exactly
$$
 \min_{\widehat h^\top=\widehat h,\;\det\widehat h=K_g,\;\|\widehat h\|_{\rm op}\le\kappa}
       \|\widehat M-b\widehat h\|_F .
$$
This form remains finite as $b$ passes through zero. The local bounded Gauss-pair projection on the quartic material already treats the usual nonsingular spectral fit. Here the factor $b$ measures the projection of the actual normal on the prescribed plane normal, and the attained error is the physical second-jet residual after the two actual weight Hessians are eliminated.

When $b\ne0$ and $0<|K_g|\le\kappa^2$, let $m_1,m_2$ be the eigenvalues of $\widehat M$. For any fixed eigenvalues of $\widehat h$, its angle-dependent cross term with $\widehat M$ is affine in the squared cosine of their relative principal-axis angle. Minimization therefore permits coincident eigenaxes, including their exchange. In one such ordering the squared objective is
$$
 (m_1-b\lambda)^2+(m_2-bK_g/\lambda)^2,\qquad
 |K_g|/\kappa\le|\lambda|\le\kappa .
$$
Its derivative vanishes only at real roots of
$$
 b\lambda^4-m_1\lambda^3+K_gm_2\lambda-bK_g^2=0 .
$$
Test the four signed endpoints and all feasible real roots. At $K_g=0$ test both eigenaxes, assigning the other eigenvalue zero and projecting $m_i/b$ to $[-\kappa,\kappa]$. At $b=0$ the error is $\|\widehat M\|_F$ for every admissible $\widehat h$, so a second form nearest the original physical one can be chosen without affecting this minimum. Both assignments of the two eigenaxes may be tested, especially when $b<0$; allowing both signs of $\lambda$ and their exchange gives the same minimum. If $|K_g|>\kappa^2$ the admissible set is empty. For $\kappa=0$ it is empty unless $K_g=0$, when its sole element is $\widehat h=0$ and the residual is $\|\widehat M\|_F$. This exhausts the feasible cases. The formula neither divides by $b$ in the residual nor uses a curvature of the moving trial in place of the prescribed $K_g$.

These formulas permit joint value, slope and bounded-Hessian proposals on nearly tangential patches, including exact tangency and both adjacent handedness choices. A finite scan over the free angular variable away from exact tangency only produces candidate angles. A spatial improvement must still fit common coefficient functions, move the actual closed body, and pay the new full-body observations.


## Forced tangencies on a closed sphere and the use of three physical differences

Consider one phase. Suppose that two continuous physical differences are independent everywhere on the material sphere. Their plane then has a continuous unit normal $e$, fixed by the order of the two differences. It has degree zero. Indeed $u=V_1/|V_1|$ is everywhere perpendicular to $e$. The two quarter-circle rotations in the plane of $(e,u)$ give homotopies $e\simeq u\simeq -e$. The antipodal map of the two-sphere has degree $-1$, so $\deg e=-\deg e$. In contrast, the oriented Gauss map $N$ of a closed $C^2$ immersed two-sphere has degree one with the orientation from its material parametrization. This is also the usual formula $\int K\,dA=4\pi\deg N$ together with Gauss–Bonnet. Thus there is a point with $N=e$ and another with $N=-e$. If either equality failed, normalized straight segments would homotope $N$ to $-e$ or to $e$, respectively. Any path joining these two points crosses $N\cdot e=0$. The conclusion concerns an immersed body independently of the precision to which its induced metric fits the target.

For the actual field $Y=X_0+Vw$ put $h=(dY)^\top dY$ and $\xi=e^\top dY=e^\top B$. Its norm satisfies $|\xi|_{h^{-1}}^2=1-(N\cdot e)^2$ because $dY\,h^{-1}dY^\top$ is the tangent projector. For $0\le\eta<1$ and $(1-\eta)g\preceq h\preceq(1+\eta)g$ this gives on the complete sphere
$$
 (1-\eta)(1-b^2)\ \le\ |\xi|_{g^{-1}}^2\ \le\ (1+\eta)(1-b^2).
$$
Hence $\xi$ vanishes at the two alignments and $\sup |\xi|_{g^{-1}}^2\ge1-\eta$ at a crossing. For example an upper bound $1-\epsilon$ for this squared norm over the entire allowed position field implies $\eta\ge\epsilon$ for that field. The hypothesis of global independence is necessary for the stated degree argument. Differences between coincident physical positions at a shared phase can have smaller rank.

There is a direct way to choose a transverse pair locally from three independent differences. Write $A=(V_1,V_2,V_3)$ with singular values $\sigma_1\ge\sigma_2\ge\sigma_3>0$. The columns of $\operatorname{cof}A$ are the three cyclic cross products. For every unit $N$,
$$
 |(\operatorname{cof}A)^\top N|\ge\sigma_2\sigma_3,\qquad
 |V_i\times V_j|\le\sigma_1\sigma_2 .
$$
Consequently some normalized pair normal satisfies $|N\cdot e_{ij}|\ge\sigma_3/(\sqrt3\,\sigma_1)$. A pair with a strict margin can be used on an open neighborhood. Pointwise selection by this inequality only chooses local representations. The final Cartesian surface must use weight functions with consistent derivatives in overlapping neighborhoods.

A full-rank triple also permits a constructive spatial fit on such a neighborhood. Fix a single proper Euclidean placement $Z=R X_{\rm ref}+d$ of an actual isometric reference. The pointwise relation $w=A^{-1}(Z-X_0)$ then gives three functions whose two derivatives are obtained by twice differentiating $Aw=Z-X_0$. In particular
$$
 \begin{aligned}
 A w_i&= Z_i-X_{0,i}-A_iw,\\
 A w_{ij}&=Z_{ij}-X_{0,ij}-A_{ij}w-A_iw_j-A_jw_i .
 \end{aligned}
$$
The same construction works on two separate source and partner neighborhoods using one placement. Inside these neighborhoods it then reproduces their mutual ordered normal-ball tests at the chosen radius, since both positions and tangent planes are related to the same reference by the same isometry. Different placements in other neighborhoods can express different physical motions. A finite fit can use all the local value, gradient and Hessian requests in one collection of global weights and allow additional global Cartesian fields. Exact reproduction on a whole neighborhood requires those weights to realize the displayed functions there. Every transition and overlap of a finite fit needs evaluation on its actual recombined surface. The [two curvature-component development](R809-two-scalar-spatial-frame-and-actual-two-cap-material-development.md) starts from a prescribed moving frame. Here the directions are the differences of given complete physical positions and all terms in this local inverse are their actual position jets.
