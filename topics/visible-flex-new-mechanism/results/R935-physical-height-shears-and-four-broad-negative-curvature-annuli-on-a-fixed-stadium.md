# True Cartesian shears on the rounded stadium and a fixed material with four broad annuli of negative curvature

## An embedded motion with a bounded full Gram error

Use the [rounded-stadium material](R935-a-rounded-stadium-sphere-with-displaced-parallel-disks-and-a-fixed-nonrotational-first-form.md), its initial sphere $X_0$ and heights $H=h+\rho=.514$. Keep the prescribed translation $T_\beta=2(R_{-\beta}e_x-e_x)$ on the upper hard disk and the pointwise prescription on the lower disk. For any real $z$ put
$$
s(z)=\min(1,\max(0,(z+H)/(2H))),\qquad
Y_\beta(X)=X+s(z)T_\beta .
$$
This is a homeomorphism of the ambient space, with inverse obtained by subtracting the same horizontal displacement at height $z$. The material position is $C^2$: on both entire faces the displacement is constant, and on the actual side its scalar coefficient is the affine function of height. At its two boundaries the side height has vanishing first and second material derivatives, as do the face heights on their flat collars. The upper bump lies above $H$ and the four lower profiles lie below $-H$. Hence there are no extra internal transition loci on the surface. The whole initial position at $\beta=0$ is unchanged.

On the side the ambient differential is $L=I+T_\beta e_z^t/(2H)$. For $a=|T_\beta|/(2H)$ the squared singular values are $1$ and
$$
1+a^2/2\ \pm\ a\sqrt{1+a^2/4}.
$$
Restriction to any actual tangent plane bounds both eigenvalues relative to the original physical first form. On the faces the relative form is exactly the identity. Since $a\leq4/1.028<3.9$, the true peak operator error over the whole surface and every time is less than $17$. This estimate includes the short physical material direction where the first stadium computation had a peak exceeding $55000$. It leaves a considerable gap to solver precision. The entire shear preserves embeddedness and the original two hard-label discrepancy. Curvature, both normal-ball orders and a uniform lower reach of $.1D_0$ do not follow from the Gram estimate.

A second position shears the *inner* convex core, then adds its true outward parallel displacement $\rho N_{\rm new}$. For the side write $P=a_{\rm rim}'$, $Q=-z_{\rm rim}'$ as in the original definition, with outward normal proportional to $(Qn,P)$. The inner affine map has horizontal shear $T_\beta/(2h)$, so the new normal is the normalization of
$$
\left(Qn,\;P-\frac{Q T_\beta\cdot n}{2h}\right).
$$
This yields the exact physical position throughout the side and the translated upper and stationary lower planar faces. At each side endpoint $Q$ vanishes through second order and $P\ne0$, so the spatial jets still match. The unmarked convex body thus carries interior and exterior rolling balls of radius $\rho$ at every phase. In the actual smooth graph areas and between any pair of modified and unmodified regions the solver measures the complete geometry again. The two positions can be combined with independent three-dimensional fields; neither endpoint's geometric conclusions by themselves transfer to combinations.

## Four measurable domains of negative Gaussian curvature

We also specify a separate initial surface and set its material $g_{\rm hills}$ to the exact induced tensor of this entire new initial surface in the same chart. The small original upper saddle is replaced. On the upper horizontal face take two outward graphs centered at $(-.53,\pm.46)$, and on the lower face at $(.53,\pm.46)$. Each has radius $R=11/25$ and curvature parameter $c=5/3$. Their supports on either face are disjoint, contained in its planar oval and separated from their unit material disk. Let $d=1/32$ and let $S$ denote the clipped quintic step. On $0\leq t\leq1/2$ put
$$
w(t)=S(t/d)-S((t-1/2+d)/d),\qquad
w(1-t)=-w(t).
$$
Define $G(s)=\int_0^s w(t)\,dt$ and $f(r)=cR^2\int_{r/R}^1 G(s)\,ds$ on $0\leq r\leq R$, with $f=0$ outside. Then $G(1-s)=G(s)$, $0\leq G(s)\leq\min(s,1-s)$ and $|G'|\leq1$. Using the reflection identity for the quintic step, the two transition losses on the first half sum exactly to $d$. Thus $G(1/2)=1/2-d$. On the same half $G(s)\geq s-d$. The maximum height satisfies
$$
cR^2(1/4-d)\le f(0)\le cR^2/4<.081 .
$$
In particular $f(0)>.070$. Each graph is $C^2$ across its center and support boundary, with both Hessian eigenvalues bounded by $c$: they are $f''$ and $f'/r$, where $f'(0)=0$. Its maximum slope is $cR(1/2-d)=11/32$. At that material circle the relative radial metric increment from the flat mother is $121/1024$.

On the outer half of each radial graph, $f'<0$ and $f''>0$ away from the transition endpoints and any isolated zero. The two principal curvatures have opposite signs there. In polar coordinates its exact negative-curvature mass is
$$
\int_{R/2<r<R}(-K)\,dA
=2\pi\int_{R/2}^R\frac{-f'f''}{(1+f'^2)^{3/2}}\,dr
=2\pi\left(1-\frac{32}{\sqrt{1145}}\right).
$$
The four annuli contribute $8\pi(1-32/\sqrt{1145})>1.3$ to the new material. This amount is independent of any discrete mesh and excludes the additional fixed lower relief described below. The statement concerns the actual intrinsic curvature, and does not give an isometric deformation.

Place a further stationary lower profile of the same formula with radius $.18$ about $(-.84,0)$. The previous four lower Hölder profiles remain fixed. This larger stationary relief has height greater than $.011$ and support strictly inside the prescribed lower disk, away from the material witness circle. The four uniquely identifiable profile centers retain their distinct exponents. The larger smooth profile adds equal heights at the two right centers by symmetry and vanishes at the two left centers, so the four original marked centers are still affinely independent.

## Diameter, seed thickness and phase registration for the new sphere

On the original phase family rotate the unmarked mother carrying the four broad hills by $-\beta$ about the vertical line through $b_-$ after shifting material angle by $+\beta$. Then restore the fixed lower relief and four marks. A broad-hill support point has distance from the center of its physical oval less than $\sqrt{.53^2+.46^2}+.44<1.143$; the oval contains a centered disk of radius $1.904$. Thus its horizontal distance from every rim point at turning angle $\alpha$ is at least $l=.76+\rho\sin\alpha$ on its own face. Here angles and normal vertical components are measured from that face's outward vertical. All these estimates remain valid after the mother rotates. The fixed lower relief stays within $.34$ of $b_-$ and thus has the same lower bound with $.66$ in place of $.76$, since the actual rotating oval contains the radius-$1.004$ disk there. It stays disjoint from the two moving broad lower-hill supports, whose center distances from $b_-$ exceed $1.59$.

On a whole face the disjoint smooth graphs, including the small stationary relief when appropriate, have Hessian norm at most $5/3$. The graph Taylor inequality gives both normal orders and signs for $\tau=.51$. Opposite-face pairs have vertical separation at least $2H>1.02$. For a broad hill and a side point on the same half, horizontal separation exceeding $1.02$ suffices as soon as $\sin\alpha\ge .52$. If $\sin\alpha<.52$ and $\cos\alpha<0$, the vertical separation exceeds $\rho(1+.85)$, and together with horizontal separation $>.76$ gives the required diameter of a ball. In the remaining case the vertical separation is at most $2h+\rho(1-.85)+.081<.163$. For a horizontal chord component of length $q>.76$, the two absolute normal projections are bounded above by $.52q+.163$ at the side and $(11/32)q+.163$ at the graph. Both give $1.02|\langle N,\Delta X\rangle|<q^2$.

For the fixed lower relief put $d_0=.66$. Its height is at most $(5/3)(.18)^2/4<.014$ and its slope is less than $.15$. If $\sin\alpha\ge .71$, then $q>d_0+.512(.71)>1.02$. If $\sin\alpha<.71$ and $\cos\alpha<0$, use vertical separation $>\rho(1+.70)$ and $q>.66$. Otherwise $\cos\alpha>.70$ and the vertical separation is at most $.004+.512(.30)+.014<.172$. For $s=\sin\alpha<.71$ we have $q>d_0+.512s$ and hence
$$
q^2-1.02sq \ \geq\ d_0^2-.261\,s^2>1.02(.172).
$$
Indeed the left side increases with $q$ in this range and substitution gives the stated bound with an additional nonnegative linear term. The graph normal bound uses $.15q+.172$ and $q>.66$. These estimates establish both normal directions and orders for the entire closed mother including the stationary relief. They give disjointness of the changed patches from the rim and the opposite face. The unchanged regions satisfy the convex parallel-body inequalities. Finally the four tiny profiles are added by the original ambient vertical perturbation. Its cutoff can be taken equal to one for vertical distances up to $.03$ from the lower face, including the entire $.014$ relief. The gradient and Hessian bounds $10^{-5},.0005$ still apply, giving reach $>.509$ by the original two-point Taylor estimate.

At time zero all broad-hill points have norm below $\sqrt{1.143^2+(.514+.081)^2}<1.3$; the stationary relief and marks also lie strictly inside the ball of radius $2.53$. The original unmarked remainder has the same radius bound, so $D_0<5.06$. The two hard-circle labels still give $\delta_{\rm mat}/D_0>.30652$ for both rigid-registration components. At the half-turn the upper center reaches $x=-3$ and the four individually recognizable stationary centers force any congruence with the initial surface to be the identity. Hence $\delta_E>0$. The added lower relief is a finite stationary feature as the rest of the mother turns. The registered image discrepancy has no macro-amplitude requirement. These full-geometry conclusions apply to the described seed on the new material. Its three Gram errors after the initial phase remain to be solved.

## Actual position updates

The two numerical tracks retain separate fixed descriptors. One starts from the unchanged marked H43 material with its returned 34-step field available as one complete finite direction. The other fixes the entire four-hill material once, including the larger stationary relief. Both use the direct height shear as an initial space path. The physical-coordinate deformation fields are products of functions of the true initial Cartesian coordinates and smooth time harmonics that vanish at time zero. A smooth cutoff on each hard disk fixes its full two-jet. Compactly supported Cartesian polynomials and smooth radial basis functions on the actual three-dimensional initial shape give common directions for all times. Thus the initial short radial chart direction scales with its true spatial length even when the original coordinate tangents meet at a very small angle.

At each sampled label, let $A=g^{-1/2}dX$ in any orthonormalizing frame. Projection onto the upper operator ball clips singular values at one. An alternative local target also raises small singular values. A single least-squares system fits both tangents of a single space-time field to the projected matrices and to current curvature, ordered-ball and two-phase shared-chord rows. Finite candidates are evaluated again directly on both work meshes with the same fixed metric, and the retained field is evaluated on a separate mesh. The approximation theorem for the upper bound supplies no finite-space error rate. Qualifying the complete metric and the true time-dependent thickness requires independent continuous control.
