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
