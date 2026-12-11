# R1886. One conormal equation joins an exact shoulder to the complete elliptic cap

**Proved on an open set of traces about the actual R1878 family.** For the R1808 sphere one may vary the entire boundary height of the northern cap in a uniform open neighborhood of the traces in R1878. For an exact shoulder with the same trace, an explicit single scalar boundary equation suffices to join the full position, frame and second jet, up to one rigid placement of the cap. Its linearization has a positive symmetric conormal form. The interior shoulder equations below keep the complete metric algebraically and require no separate closure integral at the gluing rim. Existence of a solution of these coupled equations across the remaining annulus is open.

## Allowing a free trace on the actual disk

Use the disk $x\ge b=16/5$ and its true metric. Use the downward height $y=-F_z$. For each trace $\phi$ near the corresponding R1878 value let $y(\phi)$ be the strictly convex solution of
$$
 \det_g\nabla^2 y=K(1-|dy|^2),\qquad y|_{\partial M}=\phi .
$$
Take $C^{k,\beta}$ data on the circle, for example $k=3$ and $\beta>0$ sufficiently small. The linearized interior Dirichlet problem is uniformly elliptic with no constant term at every R1878 solution, and its homogeneous zero-trace kernel vanishes. The inverse function theorem, uniqueness and compactness of that path give a common positive trace radius. The solution map is smooth in the trace locally. Uniform strict convexity, the positive vertical normal component $p=\sqrt{1-|dy|^2}$ and positive projected boundary turning persist. The developing argument of R1878 gives an embedded graph for every such trace. No reflection is required for the variations.

On the boundary use intrinsic arclength $s$ in increasing $q$, unit tangent $T$ and unit conormal $D$ pointing into the disk. Put $\nu=-D$ and let
$$
 \mathcal N(\phi)=\partial_\nu y(\phi).
$$
Height constants translate the cap and leave $\mathcal N$ unchanged. The local neighborhood may therefore be taken modulo constants. For a shoulder ending at this circle, require $F_x,F_q$ to give the prescribed metric, $N=T\times D$ with $N_z>0$, and $\phi=-F_z|_{x=b}$ in this trace neighborhood. The joining condition is
$$
                       \mathcal N(\phi)=D_z .                    \tag{1}
$$
Indeed $D_z=\partial_\nu y$ on the cap. With this convention there is no sign inversion in (1).

## Why the one equation pays the full two-jet

The boundary's signed intrinsic curvature $k_g=\nabla_T T\cdot D$ is fixed on both sides. The vertical derivatives $Z_s,Z_{ss}$, $Z=-\phi$, and $D_z$ agree. Since $N_z=\sqrt{1-Z_s^2-D_z^2}$ is positive, the projected speed and tangent angle derivative on both sides must be
$$
 \sqrt{1-Z_s^2},\qquad
 \theta_s=\frac{k_g(1-Z_s^2)-Z_{ss}D_z}
                {(1-Z_s^2)\sqrt{1-Z_s^2-D_z^2}} .               \tag{2}
$$
This follows by resolving the actual curvature vector in $(D,N)$. Therefore one planar rotation and translation superpose the projected traces with their true material synchronization. The heights already agree. Their $D$ vectors agree as well: the horizontal component parallel to the horizontal unit tangent is determined by $D\cdot T=0$, and the remaining horizontal coefficient is positive and fixed by $N_z$. Thus the whole frame agrees.

The angular normal curvature $k_n=(Z_{ss}-k_g D_z)/N_z$ is nonzero by the strictly convex downward height Hessian of the true disk. The mixed coefficient is $D_s\cdot N$, fixed by the common boundary frame. Gauss determines the transverse normal coefficient $(K+(D_s\cdot N)^2)/k_n$. The tangential components of all second derivatives are given by the common connection. This proves equality of the complete two-jets. The resulting maps join in $C^2$. All placements can be made continuously in a time parameter by matching the marked boundary point and its horizontal unit tangent. If the shoulder and trace are the true endpoints, uniqueness recovers the true endpoint placements. Conversely every such smoothly joined graph pair in this branch satisfies (1).

## The positive symmetric derivative

With $A=\nabla^2 y$, view $P=p^{-3}\operatorname{cof}_g A$ as a contravariant tensor. For a trace variation $f$ put $v=Dy(\phi)f$. Then
$$
 \operatorname{div}_g(P\,dv)=0,\qquad v|_{\partial M}=f.
$$
Indeed $\operatorname{div}\operatorname{cof}_g A=-K\,dy$ by the Hessian commutator. Also $d\log p^{-3}=3A(\nabla y,\cdot)/p^2$, whose cofactor contraction is $3K\,dy$. Together they supply exactly the drift $2K\nabla y$ of the linearized determinant equation, times $p^{-3}$. These calculations hold in the regular pole chart.

The outward flux is
$$
 \mathcal L_\phi f
  =p^{-3}\big(A_{TT}\,D\mathcal N(\phi)f-A_{T\nu}\partial_s f\big)
  \quad\text{on }\partial M .
$$
Here $D\mathcal N(\phi)$ means the derivative of the trace map. For any two boundary variations $f,h$ with corresponding extensions $v,w$, Green's formula gives
$$
 \int_{\partial M}h\,\mathcal L_\phi f\,ds
    =\int_M P(dw,dv)\,dA_g .
$$
The derivative in this conormal form is symmetric and positive, with constants as its exact kernel. Its quadratic form is comparable to the squared $H^{1/2}$ trace norm modulo constants. The lower bound follows from the trace and Poincaré inequalities. For the upper bound compare the minimizing extension with a bounded linear trace extension, using the uniform upper and lower eigenvalue bounds of $P$. This estimate is uniform on a sufficiently small trace neighborhood of the compact family. The bare unweighted normal derivative need not itself be symmetric.

There is also an integral constraint on (1). For a fixed trace, the derivative of the right side of (2) in $D_z$ is $-(Z_{ss}-k_g D_z)/N_z^3=A_{TT}/N_z^3$. Thus whenever the interval between two proposed conormal values stays on the strictly convex branch, the two turning rates differ by a positive weight times the conormal difference. For closed projected rims of turning number one, the difference of their integrals is zero. In particular a nonzero mismatch of one sign on that entire branch is impossible. Positivity of $N_z$ and $A_{TT}$ at both ends of the interval suffices because the slope interval is convex and $A_{TT}=-Z_{ss}+k_g D_z$ is affine.

## A first-order shoulder system using the same scalar boundary condition

Use $E=g_{xx}, f=g_{xq}, G=g_{qq}$, $v=\sqrt G$, $a=f/v$, $h=\sqrt{E-a^2}$. In a chart where the material latitude tangent has nonzero horizontal component take angles $\alpha,\theta,\omega$, with $\cos\alpha>0$ and $\theta$ of degree one. Define
$$
 e=(\cos\theta,\sin\theta,0),\quad e^\perp=(-\sin\theta,\cos\theta,0),\quad
 T=\cos\alpha\,e+\sin\alpha\,e_z,\quad W=-\sin\alpha\,e+\cos\alpha\,e_z,
$$
$$
 D=\cos\omega\,W+\sin\omega\,e^\perp,\qquad
 N=T\times D=\sin\omega\,W-\cos\omega\,e^\perp.
$$
Set $F_q=vT$, $F_x=aT+hD$. This gives the full $g$ identically. The exterior derivative of this vector-valued one-form vanishes exactly when
$$
 \begin{aligned}
 a_q-v_x&=h(\alpha_q\cos\omega+\cos\alpha\,\theta_q\sin\omega),\\
 v\alpha_x&=a\alpha_q+h_q\cos\omega+h m\sin\omega,\\
 v\cos\alpha\,\theta_x&=a\cos\alpha\,\theta_q+h_q\sin\omega-h m\cos\omega,\\
 m&=\sin\alpha\,\theta_q-\omega_q .
 \end{aligned}                                                   \tag{3}
$$
Indeed $m=D_q\cdot N$ and the first three rows are the components of $(aT+hD)_q-(vT)_x$ along $T,W,e^\perp$. In particular these equations do not divide by a normal curvature or by $\sin\omega$ on the shoulder. A prescribed periodic waist with its true metric and first jet makes the angular period zero there. Integrating (3) over the cylinder preserves that zero period, so the recovered $F$ is single-valued, with its sole additive position constant set by the waist.

At $x=b$ integrate $\phi_q=-v\sin\alpha$ with arbitrary additive constant. Its period is zero by the preceding exactness. With $\sin\omega>0$ the one joining equation is
$$
             \mathcal N(\phi)=\cos\omega\cos\alpha .
$$
The cap may then be placed by (2). The positive-normal condition and the trace neighborhood are genuine restrictions of this reduction. The immersion yielded by an exact solution would still need global injection and the actual quantitative normal tube. No discretized frame residual is converted here into an isometry claim.
