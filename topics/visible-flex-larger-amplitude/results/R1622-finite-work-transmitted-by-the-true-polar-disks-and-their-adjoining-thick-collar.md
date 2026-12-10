# R1622. Finite work transmitted by the true polar disks and their adjoining thick collar

Status: proved for the frozen R1600 metric and the polar disk at $x=4$. The numerical Cartesian annulus comparisons in the [computational record](../notes/2026-12-10-r1622-finite-polar-work-and-inner-latitude-tests.md) are separate.

For each two points $s_i=(a_i,b_i)$ in the R1610 disk $|s_i|\le .332$, take its two actual convex heights $w_i=-F_{i,z}$ on the same upper material cap. The finite difference of their boundary angles and conormals has a strictly positive work $W$ whenever $s_0\ne s_1$. On the entire parameter disk,

$$
 .0047\,|s_1-s_0|^2<W<1.51\,|s_1-s_0|^2.
$$

The work is specified below exclusively by boundary heights, their tangential derivatives and the two outward normal traces. It can be evaluated at a proposed Cartesian annulus interface without differentiating either normal trace. For the original cap, the horizontal interface and the opposite cosine poses, the explicit trace enclosures give much narrower intervals. A thick isometric extension of either cap must remain on the same positive projection branch on every full latitude $3.375\le x\le4$. The work of two such true extensions is nondecreasing towards the waist on that collar. This is a compatibility condition at *finite* differences of the actual surfaces.

## Divergence identity at a finite height

All norms, Hessians, divergences and measures use the fixed original metric $g$. Put $p=dw$, $Z=\sqrt{1-|p|_g^2}$, $A=\nabla^2w$ and

$$
  \Phi(w)=Z^{-3}\det_g A - K Z^{-1}.
$$

For a unit vertical direction and a height graph with $Z>0$, $\Phi(w)=0$ is the classical Darboux equation. The relation between the intrinsic Hessian and the positively oriented shape is $\nabla^2w=Z\,{\rm II}$ with our convex height convention. Background on the graph equation is given in [Khuri's article](https://www.math.stonybrook.edu/~khuri/Khuri_AIMS_Darboux.pdf).

For an arbitrary smooth height with $Z>0$ on a surface,

$$
 D\Phi(w)v=\operatorname{div}_g\!\left(Z^{-3}\operatorname{cof}_g A\,\nabla v\right).
 \tag{1}
$$

Indeed, $\operatorname{cof}_g A=(\operatorname{tr}_g A)g^{-1}-A^{\sharp\sharp}$ and the Ricci commutation formula gives $\operatorname{div}_g\operatorname{cof}_g A=-K\nabla w$. The derivative of $Z^{-3}$ contributes $3Z^{-5}(\det_g A)\nabla w$ since $(\operatorname{cof} A)A=(\det A)I$. These give exactly the first derivative terms in $D\Phi$. The calculation has no convexity requirement. Formula (1) also holds in distributions for $C^2$ heights, by smoothing on relatively compact smooth charts and using local convergence of the continuous coefficients and of the nonlinear right hand side. For integral identities reaching a smooth boundary one may use smooth extensions to an exterior chart, approximate in $C^2$ up to the boundary and pass through the classical boundary integral; the strict gradient margin persists. The metric in the regular charts of this particular cap has the regularity required by the commutation formula. At the pole the same weak identity follows by excising a regular circle, whose flux tends to zero by boundedness.

Let $U=w_1-w_0$, $h_t=w_0+tU$, $Z_t=\sqrt{1-|dh_t|_g^2}$, and write

$$
  \mathcal A=\int_0^1 Z_t^{-3}\operatorname{cof}_g\nabla^2 h_t\,dt .
$$

Convexity of the unit cotangent ball gives $Z_t>0$ whenever both endpoint gradients have norm $<1$. Integrating (1) on this straight *height* segment gives $\operatorname{div}_g(\mathcal A\nabla U)=\Phi(w_1)-\Phi(w_0)$. In particular the difference of the two actual finite heights solves a divergence equation with zero right hand side.

## Boundary formula without a derivative of the normal data

Let $s$ now denote boundary arclength, $T$ its positively oriented tangent and $\nu$ the outward unit conormal. Write $f_i=w_i|_{\partial M}$, $p_i=f_{i,s}$ and $N_i=dw_i(\nu)$. The analogous symbols with subscript $t$ interpolate linearly. Use $\nabla_TT=-\kappa\nu$ and define

$$
 \Theta_i=\frac{\kappa+N_i\,p_{i,s}/(1-p_i^2)}
                  {\sqrt{1-p_i^2-N_i^2}},
 \qquad
 m(p,N)=\frac{N}{(1-p^2)\sqrt{1-p^2-N^2}} .
$$

For an actual Cartesian realization $\Theta_i$ is the turning rate, per unit *surface* arclength, of its horizontal boundary projection in the convex-height orientation. This follows by resolving the acceleration along the surface conormal and the unit normal. Equivalently, if the horizontal speed is $\sqrt{1-p_i^2}$, the surface boundary curvature and the vertical acceleration $p_{i,s}$ determine its horizontal oriented turning by the displayed expression. The sign can also be fixed at a horizontal disk boundary where $\Theta=\kappa/Z$.

At any latitude bounding the inner polar disk define

$$
 I=\oint U(\Theta_1-\Theta_0)\,ds+
    \oint (p_1-p_0)^2\int_0^1 m(p_t,N_t)\,dt\,ds.                 \tag{2}
$$

In the orthonormal frame $(T,\nu)$ the conormal flux integrand before averaging in $t$ is

$$
 Z_t^{-3}\{(p_{t,s}+\kappa N_t)\partial_t N_t
             -(N_{t,s}-\kappa p_t)\partial_t p_t\}.
$$

Here $\partial_Nm=Z^{-3}$. Therefore the flux is exactly
$\partial_t(\kappa/Z_t+m(p_t,N_t)p_{t,s})
-\partial_s(m(p_t,N_t)\partial_t p_t)$.
Multiply by $U$, integrate around the entire closed boundary and use $U_s=p_1-p_0$. This proves (2) equals the integrated flux $\oint U\,\mathcal A(\nabla U,\nu)$. No normal derivative in $s$ remains in the evaluation formula. Each actual regular closed convex projection has total turning $2\pi$, so a different constant vertical origin at either endpoint leaves (2) unchanged. For inexact candidates the same origin convention must be retained on all the latitudes.

On the cap, $\Phi(w_i)=0$ and hence $W=I(4)=\int\mathcal A[dU,dU]\,dA$. On the annulus $x_0\le x\le4$ choose $\nu$ at **both** circles pointing towards decreasing $x$. For any two heights on one positive chart, without imposing the Darboux equation, the exact formula is

$$
 I(x_0)-I(4)=
 \int_{[x_0,4]}\mathcal A[dU,dU]\,dA+
 \int_{[x_0,4]} U\{\Phi(w_1)-\Phi(w_0)\}\,dA.                 \tag{3}
$$

Thus a small integral in the last term alone gives no pointwise solution bound.

## Explicit coercivity throughout the full terminal disk

R1618 gives $Z>.72$ and $\operatorname{tr}{\rm II}<2.867$ for every actual admissible cap on $x\ge4$. The positive shape has determinant $K$, so its smaller eigenvalue is at least $K/2.867$. For both endpoints, $\nabla^2w_i$ is bounded below by $.72K/2.867$ and above by $2.867$ as a form relative to $g$. The same inequalities hold for the convex linear interpolation of the two Hessians, and $Z_t>.72$. Eigenvalues of a positive two-dimensional cofactor exchange the two principal values. It follows that
$\mathcal A$ is bounded below by $.72K/2.867$ and above by $2.867/.72^3$ as a conductivity relative to $g$.

Use the regular Euclidean material disk coordinate $y=r(x)(\cos q,\sin q)$ and write
$\chi=\sqrt{\lambda_{\min}(g_y)/\lambda_{\max}(g_y)}$. The eigenvalues of $\sqrt{\det g_y}\,g_y^{-1}$ are $\chi$ and $\chi^{-1}$. The [directed bounds](../notes/2026-12-10-r1622-finite-polar-work-and-inner-latitude-tests.md) give $\chi>.65$ and $K\chi>.155$ on the complete cap including the pole. Accordingly

$$
 \frac{.72\, .155}{2.867}\int |\nabla V|_{\rm eucl}^2\,dy
 \ \le\ \int\mathcal A[dV,dV]\,dA
 \ \le\ \frac{2.867}{.65\, .72^3}\int |\nabla V|_{\rm eucl}^2\,dy .
$$

The solution $U$ minimizes the middle Dirichlet energy with its boundary trace, since the difference from any other extension has zero trace and its cross term vanishes. Up to a constant, that trace is $-b_R(\Delta a\cos2q+\Delta b\sin2q)$ with $.14<|b_R|<.142$ from R1610. The Euclidean minimizer is its degree-two harmonic extension; its exact energy is $2\pi b_R^2|\Delta(a,b)|^2$. The lower estimate applied to $U$ and the upper estimate applied to this harmonic competitor prove the claimed strict bounds, using $3.14<\pi<22/7$.

## A positive graph collar for every candidate meeting the full reach requirement

The following conclusion assumes a genuine isometric extension attached with its normal and having reach at least $.1D_0$. The original sphere is centrally symmetric, so each physically evaluated $|F_e(x,q)|$ supplies the true diameter lower bound $2|F_e(x,q)|$. The directed calculation covers the same R1600 material profile and gives $D_0>3.22287$ from attainable antipodal points. Consequently each extended shape has $|{\rm II}|_{\rm op}<1/.322287$. Its continuous unit normal can rotate through at most arclength divided by $.322287$ along any meridian. At $x=4$, $Z\ge\sqrt{1-.477697}$ for every R1610 cap parameter.

For every $q$, integrating $\sqrt{g_{xx}}$ bounds the physical arclength from the edge. The directed calculation used a more precise lower enclosure for $.1D_0$ than the displayed decimal. It used $4096$ cells on $[3,4]\times[0,\pi/4]$ and the exact dihedral symmetry of $g$. These are uniform bounds on closed subcollars.

| Inner cut | Meridian length to $x=4$ at most | Signed vertical normal component exceeds | $K$ exceeds | $\chi$ exceeds |
|---:|---:|---:|---:|---:|
| $3.9375$ | $.025452$ | $.6659$ | $.5534$ | $.7610$ |
| $3.75$ | $.101890$ | $.4720$ | $.5534$ | $.7019$ |
| $3.5$ | $.202787$ | $.17755$ | $.5534$ | $.5921$ |
| $3.375$ | $.252359$ | $.02468$ | $.5534$ | $.5213$ |

In fact, for meridian length bounded by $d$ and $\gamma=d/(.1D_0)$ the lower bound is $Z_4\cos\gamma-\sqrt{1-Z_4^2}\sin\gamma$ while $\arccos Z_4+\gamma<\pi$. The cut at $3.3125$ gives no positive lower bound by this estimate. At $3.375$ the entire claimed collar has positive normal component, so its vertical height solves the same scalar equation throughout. This does not require the whole planar projection to be one-to-one. Since $K>0$ everywhere on the collar and the Hessian is positive on the outer cap, its signature stays positive on the connected collar.

For two genuine extensions the forcing term in (3) is zero. The remaining integrand is nonnegative because the interpolated Hessians are positive. More quantitatively on any tabulated subcollar with simultaneous bounds $Z>z$, $K>k$, $\chi>c$, that integrand dominates $z\,k\,(.1D_0)c\,|\nabla U|_{\rm eucl}^2\,dy$. Indeed, the smaller positive shape eigenvalue is at least $K(.1D_0)$ and multiplying by $Z$ bounds the smaller Hessian eigenvalue. Thus every candidate reaching the target thickness must transmit at least the whole cap work, and the additional positive energy of its spatially varying height difference, to the inner cut. Neither the identity nor the inequalities construct the unknown equatorial isometry.
