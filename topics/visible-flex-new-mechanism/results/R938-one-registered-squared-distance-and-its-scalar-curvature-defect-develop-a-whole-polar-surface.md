# One squared distance develops a registered polar surface and controls its metric error

Let $g$ be the **fixed** smooth material metric of the proposed surface. Fix a world point $O$. The classical squared-distance reduction of the Weyl problem uses $f=|X-O|^2/2$. We give the registered two-boundary version, including a physical position for an imperfect scalar trial and a bound on the error of that position. The exact identities below hold classically for smooth data. The estimates on an annulus apply piecewise with the stated derivatives and matching traces. The historical closed convex problem is treated in [Nirenberg, 1953](https://doi.org/10.1002/cpa.3160060303).

For the [convex polar finish of the relieved shoulder](R938-the-relieved-rim-admits-a-convex-closure-and-forces-support-inequalities-on-a-positive-polar-tail.md), one fixed choice of $O$ works for all finishes having the specified hard sets. Choose four affinely independent prescribed points in their common supporting body and take their barycenter. Every supporting plane is at distance at least
$$
 h_*=\min_i \frac{3\,\mathrm{Vol}(\mathcal T)}{4\,\mathrm{Area}(F_i)}>0
$$
from $O$, where $F_i$ are the faces of their tetrahedron $\mathcal T$. For the aligned shoulder and upper pole, the two opposite $x$-axis rim points have equal height $z_0$, the $y$-axis rim point has nonzero $y_1$, and the polar point is at height $H>z_0$. The absolute edge determinant is $2|x_0y_1(H-z_0)|$. This argument uses physical positions and the supporting body, so it supplies a positive denominator even on the rank-one rim.

Write
$$
 R=\sqrt{2f},\qquad h=\sqrt{2f-|\nabla f|_g^2},\qquad
 A=I-(\nabla^2 f)^\sharp,\qquad S=A/h,\qquad
 b(v,w)=g(Sv,w),\qquad E=\det A-K_g h^2 .
$$
Assume $h>0$. For a true isometry, with support $h=(X-O)\cdot N>0$ and sign $dN=dX\circ S$, the tangential and normal components of $X-O$ are $dX(\nabla f)$ and $hN$. Two differentiations give $\nabla^2 f=g-hb$ and $E=0$.

## Sufficiency and registration

On the oriented Euclidean bundle $TM\oplus\mathbb R$ define the metric connection and two bundle-valued fields by
$$
 \mathcal D_i(V,a)=(\nabla_iV+aS\partial_i,\ \partial_i a-b(\partial_i,V)),
 \qquad W=(\nabla f,h),\qquad \vartheta_i=(\partial_i,0).
$$
Differentiating $h^2$ gives $h_i=b(\partial_i,\nabla f)$, hence $\mathcal D_iW=\vartheta_i$. Symmetry of $b$ and zero torsion give $d^{\mathcal D}\vartheta=0$. In particular $\mathcal F_{su}W=0$ for the curvature $\mathcal F$ of this connection, for **every** trial.

With $R^g(v,w)z=K(g(w,z)v-g(v,z)w)$, commute the two derivatives of $\nabla f$, then use the two-dimensional determinant identity for $b$. The exact Codazzi residual is
$$
 \nabla_i b_{jk}-\nabla_j b_{ik}
   =\frac{K-\det S}{h}(f_i g_{jk}-f_j g_{ik}).
$$
In an orthonormal positively oriented material basis the tangential skew block of $\mathcal F_{12}$ has amplitude $|K-\det S|$. Its three-dimensional rotation axis is parallel to $W$, whose normal component is $h$ and whose norm is $R$. This also covers the zero block since the axis has nonzero normal component. In any two coordinates the operator norm is therefore
$$
 \|\mathcal F_{su}\|_{\rm op}
    =\sqrt{\det g}\,|K-\det S|R/h
    =\sqrt{\det g}\,|E|R/h^3.                                      \tag{1}
$$
Thus $E=0$ suffices for the complete Gauss and Codazzi equations. On a simply connected disk the connection admits a parallel Euclidean trivialization $Q$, with $\partial_i(QV)=Q\mathcal D_iV$. Then
$$
                      X=O+QW,\qquad X_i=Q\vartheta_i .
$$
This is an immersion with metric $g$, support $h$, and shape operator $S$. At a regular pole use smooth Cartesian coordinates on the disk and require $f$ and $g$ to extend with the stated regularity there. No nondegeneracy of the Gauss map at a flat seam is needed.

For an annulus the angular holonomy is trivial if one rim has the registered full scalar two-jet of an actual isometric hard surface with positive support at $O$. Indeed these jets give its actual $b$ there, and the old tangent/normal frame gives the same connection around that entire physical rim. For each hard donor the data are $f=|X-O|^2/2$, $f_i=(X-O)\cdot X_i$, $f_{;ij}=g_{ij}+(X-O)\cdot(X_{ij}-\Gamma^k_{ij}X_k)$. Initialize $Q$ in this true frame. The result agrees there in position, first derivatives and all second derivatives. If the scalar agrees with the donor on an open collar, the positions agree on that collar. With scalar jets prescribed also on the opposite rim, compare the transported frame there at **one registered material point** to the hard frame. Their discrepancy is one constant rotation about $O$ around the entire opposite rim, because both frames solve the same angular connection. A fixed receiving pose requires the identity discrepancy. A free receiving pose can use that rotation only within its independently allowed window. These statements fix the material labels on both rims.

There is also a spherical check. Set $\widehat g=(g-dR^2)/R^2$, where $dR^2=dR\otimes dR$. The graph $(R(x),x)$ in the metric cone $d\rho^2+\rho^2\widehat g$ has induced metric $g$ and support $h$ against the radial position vector $\rho\partial_\rho$, since its radial tangential gradient has norm $|dR|_g$. The ambient Hessian of $\rho^2/2$ equals the ambient metric, so the graph has shape $S$. In its tangent two-plane the squared horizontal area fraction is $h^2/R^2$. Radial sectional curvature vanishes and horizontal sectional curvature is $(\widehat K-1)/R^2$. The Gauss equation consequently gives the exact identity
$$
                     \widehat K-1=-R^4 E/h^4 .
$$
When $E=0$, the radial directions develop locally into the unit sphere and $X=O+R\widehat n$ gives the same position after matching the initial frame.

## Actual position and metric error for an imperfect trial

Use ordered coordinates $s,u$ on an annulus with $g=\lambda^2ds^2+P^2du^2$, where $s$ increases away from the registered starting rim at $s=0$ and $u$ is periodic. Choose a smooth periodic orthonormal bundle frame. Write $\mathcal D_i=\partial_i+C_i$ in it, $\mathcal F_{su}=\partial_s C_u-\partial_u C_s+[C_s,C_u]$, and let the frame and all its derivatives below act on columns. The $C_i$ are skew. From the registered starting rotation solve only
$$
        Q_s=Q C_s,\qquad X=O+QW .
$$
The result is a single periodic world position for every smooth trial which has the registered starting jets. Set $B=Q_u-QC_u$. Then
$$
 B(0,u)=0,\qquad B_s=B C_s-Q\mathcal F_{su},\qquad
 X_s=Q\vartheta_s,\qquad X_u=Q\vartheta_u+BW,\qquad
 (BW)_s=B\vartheta_s .                                              \tag{2}
$$
The last equality uses $\mathcal F_{su}W=0$, so a first-order defect in the frame accumulates once more in the angular position derivative. Let $I(s,u)=\int_0^s\|\mathcal F_{\sigma u}\|_{\rm op}d\sigma$. Right multiplication by the homogeneous orthogonal propagator preserves the operator norm. Thus $\|B\|\le I$, and
$$
 \delta(s,u)=P^{-1}\min\left\{ R(s,u)I(s,u),\
                    \int_0^s\lambda(\sigma)I(\sigma,u)\,d\sigma\right\}
\quad\Longrightarrow\quad
 \|g^{-1/2}(DX^{\!T}DX-g)g^{-1/2}\|_{\rm op}\le 2\delta+\delta^2.    \tag{3}
$$
In particular $\delta<1$ gives rank two. Formula (1) in (3) only uses the scalar two-jet and intrinsic $K$. It holds on an annulus with any number of curvature turns whenever $h>0$; positivity of $K$ is needed for specific convex relaxations below. On a disk reaching $P=0$ the annular estimate requires a regular limiting bound or a separate Cartesian pole chart.


For the exact equivalence the unknown is allowed to be only $C^2$. In a compact coordinate rectangle approximate $f$ in $C^2$ by smooth scalar functions and keep $h$ uniformly positive. Their $C_i$ converge uniformly because they use only the scalar two-jet and the metric connection. Formula (1) gives uniform convergence of their curvatures to zero when $E(f)=0$. Prescribe their starting frames by angular parallel transport on the initial edge. The frame equation in $s$ and the estimate for $B$ in (2) give uniform convergence of both first derivatives of $Q$ to $QC_i$. This constructs true flat $C^1$ gauges on every rectangle. They differ by constant rotations on connected overlaps. Simple connectivity or the registered angular holonomy gives the global gauge as above. Since $X_i=Q\vartheta_i$ is $C^1$, the resulting position is $C^2$. The forward direction for a $C^2$ isometry follows directly from its two spatial derivatives. Bounds using $\partial_u\mathcal F$ require the additional differentiability stated for those bounds.

The following formulas give the six physical derivatives without differentiating an independently fitted angular field. Put $H_{ij}=\partial_i\vartheta_j+C_i\vartheta_j=H_{ji}$. Then
$$
 \begin{split}
 X_{ss}&=QH_{ss},\\
 X_{su}&=QH_{us}+B\vartheta_s,\\
 X_{uu}&=QH_{uu}+B\vartheta_u+B_u W+B\,\partial_u W .
 \end{split}
$$
Here $B_u(0)=0$ and
$$
 (B_u)_s=B_u C_s+B\,\partial_u C_s
            -(Q C_u+B)\mathcal F_{su}-Q\,\partial_u\mathcal F_{su}.
$$
This supplies a second-derivative estimate by integrating the norms of the last three terms, with $\|B\|\le I$. Alternatively evolve these variational equations and test the actual first and second forms and all ordered normal balls of $X$. The smallness of $E$ alone in (3) supplies no bound on $\partial_u E$ or on reach.

If the second boundary misses the fixed pose, its six residuals must be measured on this position. For a smooth receiving donor $Y$, a collar correction can be defined by three radial Hermite basis functions times $\partial_s^i(Y-X)$ at the terminal rim for $i=0,1,2$. Clamp the other side of the collar to second order. This gives one Cartesian position and six exact rim traces, with all angular derivatives taken from the same three trace functions. A literal receiving open collar uses the donor itself there, with the transition completed before that collar begins. The new position requires its own metric, immersion, curvature and tube checks. A scalar residual or a single low Fourier mode cannot certify a correction of all these traces.


## A position with both open hard collars and the prescribed squared distance

There is a second development for nonzero residual which incorporates both poses. Keep the same $g,f,O$. Prescribe $f$ on open collars from the two actual isometric donors with their physical poses and positive support. Develop $Q^-$ forward from the first hard frame and $Q^+$ backward from the second, using the same periodic bundle frame. Define
$$
 L(u)=Q^+(s,u)(Q^-(s,u))^T,\qquad I_{\rm all}(u)=\int_0^{s_1}\|\mathcal F_{su}\|\,ds .
$$
The two equal radial connections give $L_s=0$. Differentiating in $u$ cancels $C_u$ and leaves $L_u=B^+(Q^-)^T+Q^+(B^-)^T$. Forward and backward versions of (2) show that $\|L_u\|\le I_{\rm all}$. Let $\theta(u)$ be the rotation angle of $L(u)$. Its value at one material angle plus the integral of $I_{\rm all}$ along either arc to $u$ bounds $\theta(u)$, by the rotation-angle length on $SO(3)$. In particular the phase-dependent increase is at most half the full angular integral. The value at the initial angle is determined by both hard poses and radial transport.

Assume $\sup\theta=\theta_*<\pi$. Let $V(u)=\log L(u)$ use the principal skew logarithm. It is single valued, periodic and smooth for smooth data. Put $c_*=\theta_*/[2\sin(\theta_*/2)]$, with $c_*=1$ at zero. The left-trivialized differential of the exponential in rotation-vector coordinates has singular value one on the axis and $2\sin(\theta/2)/\theta$ on its perpendicular plane, by integrating the rotations through angles $t\theta$ for $0\le t\le1$. Thus $\|V_u\|\le c_* I_{\rm all}$.

Choose one smooth radial cutoff $\chi\in[0,1]$, identically zero on the first hard collar and one on the second. The **same physical position** has two equivalent expressions
$$
  X=O+\exp(\chi V)Q^-W
    =O+\exp((\chi-1)V)Q^+W.                                      \tag{5}
$$
It agrees with each true donor on its full collar, with all six traces. At every point it preserves the scalar $f=|X-O|^2/2$ exactly. The determinant of the proposed shape tensor remains a diagnostic of the scalar trial; the second form of (5) is measured on (5).

Put $d_-(s,u)=\min\{RI^-,\int_0^s\lambda I^-d\sigma\}$ and $d_+(s,u)=\min\{RI^+,\int_s^{s_1}\lambda I^+d\sigma\}$, with $I^\pm$ integrating (1) from the respective rim to the point using positive measure. The orthogonal reference columns agree in the two representations of (5), since $\exp(\chi V)Q^-=\exp((\chi-1)V)Q^+$. Differentiating the exponential by its integral formula gives normalized column error bounds
$$
 d_s=R|\chi_s|\theta/\lambda,\qquad
 d_u=\frac1P\min\{d_-+R\chi c_* I_{\rm all},\
                        d_++R(1-\chi)c_* I_{\rm all}\}.
$$
Consequently (3) holds for this clamped physical position with $\delta=\sqrt{d_s^2+d_u^2}$. A wide transition reduces the radial cost of a residual relative rotation. For exact data, a fixed opposite pose can still impose a nonzero constant relative rotation. Equation (5) measures explicitly the cost of that discrepancy.

For the actual Cartesian second derivatives write $C=\chi V$, $G=\exp C$, and $Y=Q^-W$. Then
$$
 X_{ij}=G Y_{ij}+G_iY_j+G_jY_i+G_{ij}Y,\qquad
 \|G_{ij}\|\le\|C_{ij}\|+\|C_i\|\|C_j\|.
$$
The estimate follows from the two ordered integrals for the second derivative of the exponential of a skew matrix; their simplex measures sum to one. The $Y_{ij}$ are the derivatives of (2), and $V_{uu}$ can be differentiated directly from the periodic relative rotation. If a bound is desired, differentiating $L=\exp V$ twice and using the same two estimates gives $\|V_{uu}\|\le c_*(\|L_{uu}\|+\|V_u\|^2)$. This explicitly includes angular variation of the relative register. Bounding $E$ alone does not control that second derivative.

## Searching in the scalar variable

An exact convex cap with principal curvatures in $[0,B_0]$ obeys $0\preceq A\preceq B_0 h I$. At fixed $g$ the full pointwise bound together with $h\ge h_*>0$ is an exact convex constraint on the scalar two-jet after introducing one auxiliary $y$:
$$
      y\ge h_*,\qquad |\nabla f|^2+y^2\le 2f,\qquad
                 0\preceq A\preceq B_0 y I .
$$
Both hard scalar two-jets are affine data fixed by the actual donors. The remaining pointwise determinant equation $E=0$, the receiving rotation, and the nonlocal tube are additional conditions.

There is also an inexpensive variational choice of initial scalar on a rotational positive annulus. Use outward unit conormal $\nu$, boundary arclength $dl$, and surface measure $dA_g$. The divergence of $(\Delta f)\nabla f-(\nabla^2 f)^\sharp\nabla f$ is $2\det(\nabla^2f)^\sharp-K|\nabla f|^2$, by the Ricci commutator. Since $\det A=1-\Delta f+\det(\nabla^2 f)^\sharp$, integration gives
$$
 \begin{split}
 \int E\,dA_g={}& |M|_g-\int_{\partial M}f_\nu\,dl
   +\tfrac12\int_{\partial M}
       [(\Delta f) f_\nu-\nabla^2 f(\nabla f,\nu)]\,dl\\
   &+\int_M K\left(\tfrac32|\nabla f|^2-2f\right)dA_g .
 \end{split}                                                       \tag{4}
$$
The boundary expression only uses $f,df$ on the rim and their tangential derivatives: in a unit tangent $\tau$ its square bracket is $f_\nu\nabla^2f(\tau,\tau)-f_\tau\nabla^2f(\tau,\nu)$. It is fixed by the registration. On $K\ge0$ the last integral is convex. Its weighted linear Dirichlet problem $\operatorname{div}(K\nabla f)=-2K/3$ gives the unconstrained interior minimizer with fixed values when $K$ is uniformly positive. In using that Dirichlet minimum as a lower bound for fully registered trials, keep the **prescribed** boundary expression in (4). On an annulus reaching a flat seam one may use the variational infimum or work directly with admissible trial functions. For $K,P,\lambda$ radial the interior problem separates into ordinary Fourier modes. A positive lower bound excludes that registered scalar problem; satisfying the integrated constraint does not force the pointwise equation. If an actual trial has $E\ge0$ everywhere and the right side of (4) is nonpositive, continuity forces $E=0$ throughout.


For example, in physical arclength coordinates $g=ds^2+P^2du^2$ the orthonormal Hessian entries in the order $(\partial_s,P^{-1}\partial_u)$ are
$$
 f_{ss},\qquad f_{su}/P-P_s f_u/P^2,\qquad
 f_{uu}/P^2+(P_s/P)f_s .
$$
The scalar trial can thus be evaluated directly from the same frozen angular and radial coefficients. If a *new* rotational clock is sought in the material area coordinate $x$, write $g=dx^2/q+q\,du^2$ with $q=P^2>0$. Its curvature is $-q''/2$. Holding $q,q'$ and the scalar two-jet fixed at one station, the pointwise residual is $\det A+q''h^2/2$ at **all** angles. The only clock choice at that station is a shared scalar $q''$. A changed $q$ defines a new metric, whose two hard joins and spatial realization need their own checks.

This construction keeps the scale, material labels, radial clock and both hard registrations explicit. A smooth scalar solution with the correct receiving rotation supplies a whole isometric immersion. Embeddedness, the global diameter, the full two-sided normal tube, and the marked common-metric family still have to be demonstrated on that same physical position.

## One regular free pole removes the opposite frame condition

Suppose the unknown piece is a whole polar disk. Measure meridian arclength $s$ **outward from the pole**, with $0\le s\le L$, $P(s)>0$ for $s>0$. At the rim $s=L$ only, prescribe the true hard collar in its registered world pose. For smoothness at $s=0$ one can take $P=s c(s^2)$, $c(0)=1$, and a smooth scalar in Cartesian material coordinates $(s\cos u,s\sin u)$. For example a finite Fourier mode $m$ has radial coefficient $s^{|m|}a_m(s^2)$. No polar cap embedding, polar second form or particular Euclidean pose at the pole is fixed by the original material-sweep requirement.

Develop $Q^-$ from **one** world frame in the Cartesian pole chart. In a smooth bundle frame its value at $x$ is determined by the ODE along $t\mapsto tx$ with coefficient $x^i C_i(tx)$, $0\le t\le1$. Smooth dependence on $x$ gives a smooth pole gauge for a smooth trial, regardless of its curvature defect. Changing its initial world frame by any proper rotation left-multiplies $Q^-$ by that rotation across the entire disk. Develop $Q^+$ inward from the true fixed rim on $s>0$. Choose the pole frame to make $L(u_0)=I$ in (5) at one chosen material angle. This uses only the free global rotation about $O$, and does not change $f$. The pole height and its world position are now **outputs**. A specified second pose or a separate prescribed pole position would have to be checked in addition.

Put $M_0=\sup |E|R/h^3$ and $a(s)=\int_0^s P(t)\,dt$. The pole-side error bound starts at zero: in a regular frame $\vartheta_u=O(s)$ and the angular derivatives of a smooth gauge vanish at the Cartesian pole. Thus $I^-(s,u)\le M_0a(s)$. The bound on the relative angle becomes
$$
    \theta_*\le \pi M_0 a(L).
$$
Here the shorter material angle path from $u_0$ has length at most $\pi$. In particular $M_0 a(L)<1$ suffices for the principal logarithm on the entire circle. In (5) choose $\chi$ identically zero in a polar neighborhood and one on the true rim collar. With $R_{\max}=\sup R$ and $c_*$ as there, uniform estimates for the two normalized position derivatives are
$$
 \begin{split}
 d_s&\le R_{\max}|\chi'|\pi M_0 a(L),\\
 d_u&\le\frac{M_0}{P(s)}
     \left[\int_0^s(s-t)P(t)\,dt+
                 R_{\max}\chi(s)c_*a(L)\right].
 \end{split}
$$
At the pole the second bound is $O(M_0s^2)$ since $P(s)/s\to1$ and $\chi=0$. On every remaining compact annulus $P$ has a positive minimum. Formula (3) consequently controls the **whole disk**, with a literal open hard rim, by the uniform scalar residual and explicit constants of the chosen metric and scalar bounds. This supplies positions for a fixed-metric refinement if those residuals and bounds have actually been obtained. Outer-mirror registration, pole placement when constrained, curvature, diameter and the ordered normal balls of the resulting complete carrier remain independent checks. Allowing $P$ to vary to discover a disk does not make those trials a refinement of one fixed $g$.

## A Cartesian residual bound for the curvature and the full signed tube

The preceding free-pole construction also gives a sufficient test for global thickness using only local data on the developed disk and the retained pieces. This is useful when a different pair of material points can acquire the minimum normal-ball radius after each spatial step. The test below concerns the subclass whose normals have positive support about one fixed world point $O$.

Work on the closed smooth material disk $|x|\le L$ with $x=s(\cos u,\sin u)$ and the Euclidean norm for coordinate vectors. Use any smooth oriented orthonormal frame of $TM\oplus\mathbb R$. With the outer rim as above, suppose the exact hard scalar and metric have been retained on a whole collar. For this estimate the trial has enough smoothness that the residual below is $C^1$. Write $J_0=\sqrt{\det(g_{ij})}$ in the Cartesian coordinates, $R_0=\sup R$, and let $m,M$ bound the smallest and largest singular values of $\vartheta$ from the Euclidean coordinate frame to the bundle. For $ds^2+P^2du^2$ one may use the extrema of $1$ and $P(s)/s$, with the value at zero taken by continuity. Put
$$
 k=J_0 E/h^3,\qquad
 F_0=\sup |k|R,\qquad F_1=\sup\{R|dk|+M|k|\}.
$$
The norm of $dk$ here is Euclidean. In dimension two $F_{12}$ is, up to the fixed orientation sign, $k[W]_\times$. Indeed it annihilates $W$, and its tangent block has signed scalar $J_0(K-\det S)$ for the chosen orientation. Since $D_iW=\vartheta_i$, the two numbers bound respectively $\|F_{12}\|$ and $\|\partial_vF_{12}+[C_v,F_{12}]\|$ for $|v|=1$. In particular computing $F_1$ does not require differentiating the full moving world frame.

Let $Q$ first be the free polar development before the outer correction and define the spatial skew matrix
$$
 A_v=(\partial_vQ-QC_v)Q^t,\qquad
 \widetilde F_{vw}=QF_{vw}Q^t .
$$
In the smooth Cartesian gauge the radial equation is $A_x(x)=0$. Differentiating this identity and the frame equation along the ray $t x$ gives, for a constant vector $v$,
$$
 A_v(x)=-\int_0^1 t\,\widetilde F_{xv}(t x)\,dt .
 \tag{6}
$$
Here $x,v$ in the two curvature slots are the unscaled coordinate vectors throughout the integral. For example $t(\partial_v Q-Q C_v)(tx)$ satisfies the frame ODE on the right with inhomogeneous term $-t Q(tx)F_{xv}(tx)$ and vanishes at $t=0$. Moreover
$\partial_w\widetilde F_{12}=Q(\partial_w F_{12}+[C_w,F_{12}])Q^t+[A_w,\widetilde F_{12}]$.
The bounds $|v|,|w|\le1$ therefore give
$$
 \|A_v\|\le a=LF_0/2,\qquad
 \|\partial_w A_v\|\le a_1=F_0/2+LF_1/3+L^2F_0^2/4.
 \tag{7}
$$
The first term on the right of the derivative estimate differentiates the curvature slot $x$; the remaining two integrate $t^2$ and $t^3$. These are finite Cartesian estimates at the pole itself.

For explicit constants after the outer correction, write $V(u)=Q^+(L,u)Q(L,u)^t$, after the one initial pole rotation making $V(u_0)=I$. At the rim $\partial_u V=-V A_{\partial_u x}$, where $|\partial_u x|=|\partial_u^2x|=L$. Thus, putting $v_1=La$ and $v_2=v_1^2+L^2a_1+La$, one has $\|V_u\|\le v_1$, $\|V_{uu}\|\le v_2$, and $\|V-I\|\le\ell=\pi v_1$. A useful sufficient smallness condition is $\ell<1$. For $T=\log V$ the power series at $I$ yields the uniform bounds
$$
 t_0=-\log(1-\ell),\qquad t_1=v_1/(1-\ell),\qquad
 t_2=v_2/(1-\ell)+v_1^2/(1-\ell)^2
$$
for $T,T_u,T_{uu}$. Let $0\le\chi\le1$ be zero on $s\le s_0$ and one on a smaller true outer collar. Write $c_i=\sup|\chi^{(i)}|$ and
$$
 d_1=c_1 t_0+t_1/s_0,\qquad
 d_2=(c_2+c_1/s_0)t_0+2c_1t_1/s_0+(t_2+2t_1)/s_0^2 .
$$
These bound the first and second Euclidean derivatives of $\chi(s)T(u)$. For $U=\exp(\chi T)$, the integral of orthogonal conjugates for $(\partial U)U^t$ bounds this connection term by $d_1$, and its derivative by $d_2+d_1^2$. Indeed the commutator from differentiating a conjugate at exponential time $t$ costs at most $2t d_1^2$. The corrected frame $\bar Q=UQ$ agrees with the registered world frame on the literal hard collar, because $Q^+Q^t$ is radially constant. Its spatial connection errors are bounded by
$$
 \bar a=a+d_1,\qquad
 \bar a_1=a_1+2d_1a+d_2+d_1^2 .
 \tag{8}
$$
Actual coefficients can be used in place of the displayed sup bounds.

Now set $X=O+\bar QW$, let $\bar A$ denote the corrected skew matrices, let $n_0=(0,1)$ in the bundle, and use $\Gamma$ for the Christoffel symbols of $g$ in the Cartesian coordinates. Differentiation without a polar division gives
$$
 \begin{aligned}
 X_i&=\bar Q\vartheta_i+\bar A_i(X-O),\\
 X_{ij}-\Gamma_{ij}^kX_k
 &=-b_{ij}\bar Qn_0+\bar A_i\bar Q\vartheta_j+
        \bar A_j\bar Q\vartheta_i+
  (\partial_i\bar A_j-\Gamma_{ij}^k\bar A_k+\bar A_j\bar A_i)(X-O).
 \end{aligned} \tag{9}
$$
Denote by $\Gamma_0$ the supremum of the Euclidean length of $\Gamma(v,v)$ for Euclidean unit $v$. Introduce the dimensionless derivative error and the normalized second-derivative error
$$
 d=R_0\bar a/m,\qquad
 b_{\rm err}=\{2M\bar a+R_0(\bar a_1+\Gamma_0\bar a+\bar a^2)\}/m^2 .
$$
For $d<1$, the singular values of the real first derivative relative to $g$ are in $[1-d,1+d]$. In particular the operator relative Gram error is at most $2d+d^2$. The true unit normal $\widehat N$ satisfies $|\operatorname{proj}_{\bar Q TM}\widehat N|\le d$: dot $\widehat N$ with the first identity in (9) at a $g$-unit vector. Its component along $\bar Q n_0$ is positive by continuous orientation, since the straight-line perturbation of the two tangent columns keeps rank. It follows pointwise that
$$
 \begin{split}
 \widehat N\cdot(X-O)&\ \ge h\sqrt{1-d^2}-d|\nabla f|_g,\\
 |\kappa_i(X)|&\ \le
       {\,\|S\|_{\rm op}+b_{\rm err}\over(1-d)^2},\qquad
 |X-O|=\sqrt{2f}.
 \end{split} \tag{10}
$$
The second inequality follows by projecting (9) onto the true normal and dividing by the *real* first form on each direction. Direct evaluation of (9) can preserve cancellations lost in (7)–(10).

Reflect the registered disk and join it to the true retained shoulder and waist, with $O$ in the reflection plane. It suffices that the whole resulting compact immersed material sphere, including the hard pieces in their actual pose, obey
$$
 \widehat N\cdot(X-O)>r,\qquad |\kappa_i(X)|<1/r,\qquad
 |X-O|\le R_* .
$$
For each $|d'|\le r$, the radial projection of $X+d'\widehat N-O$ has positive Jacobian because $I+d'\,d\widehat N$ is nonsingular and the signed support remains positive. A local diffeomorphism of a compact sphere onto the sphere is a one-sheeted covering. For fixed unit ray $\omega$ the radius along this ray has derivative $1/(\widehat N\cdot\omega)>0$ with respect to $d'$. Thus the **joint** signed normal map is injective for every pair of different material points and offsets; the reach is at least $r$ and the diameter is at most $2R_*$. The argument for a genuine moving waist mark, with its own fixed material metric, is in the [closed wide sphere construction](R938-a-short-exact-wide-shoulder-and-a-positive-polar-cap-form-a-closed-thick-sphere-with-the-full-material-sweep.md). For example $r=.29$ and $R_*<1.44$ provide a uniform margin for that mark if the actual matching wide waist and shoulders are retained. The test also permits a sign change of $K$ in the free disk. A smooth compatible scalar, positive support and the quantitative bounds on the same fixed $g$ still have to be found. This radial certificate places no restriction on realizations that fail its sufficient support condition.
