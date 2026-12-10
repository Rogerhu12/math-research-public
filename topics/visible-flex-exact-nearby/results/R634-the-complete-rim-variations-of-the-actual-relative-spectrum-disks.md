# Complete rim variations of the actual relative-spectrum disks

Take either of the two genuine receiving disks of the [relative spectrum theorem](R634-the-full-relative-spectrum-and-all-axial-tensors-on-both-real-wings.md). Use its entire positive metric up to the chosen strict cut. At the selected solution vary freely the full symmetric log-spectrum on the rim and allow arbitrary infinitesimal changes of the radial log-metric compactly supported in **any one open radial interval within its small analytic polar chart**, keeping the conformal coordinate. All changes below are differentials of actual regular-disk solutions. In the space of smooth threefold even/odd rim pairs $(\delta C,\delta B)$ the closure of the resulting linear range is exactly
$$
 \int_{\partial D} ((a\cdot U)\,\delta C-(a\cdot V)\,\delta B)\,d\ell=0.
 \tag{1}
$$
Here $A,B,C$ denote radial, mixed and angular curvatures in the outward polar frame $U,V$, and $a$ is the disk's unit spatial rotation axis. In particular at **fixed** full input spectrum the radial controls have dense range in the allowed phase variations subject to (1). Density is in the smooth topology, with no tame or size estimate asserted for a control. This statement uses the two actual nonrotational receivers, independently of their sizes or their closeness to the incident body.

For the unrestricted variation, (1) is necessary by the [exact sector trace differential](R634-the-spatial-period-removes-one-real-row-at-each-receiver.md). It is a nonzero functional by that result. The tensor calculation below proves sufficiency for the closure without requiring any common support center for a whole large receiving disk.

## Curvature divergence and the dual field

Write $S$ for the shape and $T=\operatorname{cof}_g S=(\operatorname{tr}_g S)g-S$ as covariant tensors. In two dimensions $\operatorname{div}_g T=0$ is Codazzi and $\det_g T=K$. At fixed metric the tangent constraints are
$$
 \operatorname{div} D=0,\qquad S:D=0,\qquad D=\delta T .
$$
The traction $D n$ at the rim in the outward frame is $(\delta C,-\delta B)$, identifying covectors and vectors by the metric. Every symmetric threefold homogeneous solution occurs by varying the log-spectrum, by the linear isomorphism of the relative spectrum theorem. In the same symmetry class the map $D\mapsto\operatorname{div}D$ on $S:D=0$ admits a continuous smooth right inverse by using zero spectrum differential in that isomorphism. The factors passing between regular complex traceless variables and $S:D=0$ are smooth invertible real maps since the curvature is positive. For a finite set of smooth compact radial metric directions the same implicit function theorem allows their small finite parameters, since the elliptic system is a smooth function of such parameters and is unchanged near the rim.

Suppose $\ell$ is a continuous real functional of the smooth symmetric tractions annihilating all the variations under consideration. Thus for every smooth $D$ with $S:D=0$, using the right inverse and factoring through the divergence, one has
$$
                  \ell(Dn)=\mathcal V(\operatorname{div}D).
 \tag{2}
$$
The distribution $\mathcal V$ on the closed disk is taken symmetric by averaging, with the volume pairing on its interior. For compactly supported $D$ the left side is zero. Hence its interior vector field $Z$ satisfies $\operatorname{sym}\nabla Z=\lambda S$ distributionally for a scalar distribution $\lambda$. This is an elliptic first-order system on eliminating $\lambda$. Indeed $\operatorname{sym}(\xi\otimes Z)$ has determinant $\le0$ for real vectors and cannot equal a nonzero multiple of the positive $S$. It vanishes for $\xi\ne0$ only if $Z=0$. Interior elliptic regularity gives smooth $Z,\lambda$ and analytic regularity in the analytic polar chart. The tensor and immersion there are analytic by the local elliptic regularity used in [R526](R526-radial-metric-controls-detect-the-complete-even-polar-adjoint-modulo-axial-translation.md). Equivalently $J=dX(Z)+\lambda N$ is a genuine infinitesimal bending on the open disk, with normal convention $II=S$.

For any admissible compact metric variation $g'$ denote the derivatives at fixed covariant $T$ by
$$
 f=(\operatorname{div}_g)'T,\qquad b=(\det_g)'T-K'_g .
$$
The actual lifted variation $\dot T$ satisfies $\operatorname{div}\dot T=-f$, $S:\dot T=-b$. Subtract a compactly supported tensor $D_0$ with $S:D_0=-b$, for example $-bS/|S|^2$. Equation (2), annihilation, and interior integration by parts give
$$
                    \int_D (Z\cdot f+\lambda b)\,dA=0 .
 \tag{3}
$$
In fact $0=\mathcal V(-f-\operatorname{div}D_0)$ and $\int Z\cdot\operatorname{div}D_0=\int\lambda b$. The same integral in (3) is obtained if we add **any** compactly supported change $D_1$ of $T$ inside the variation defining $(f,b)$, by the identical integration by parts.

## Why the true polar controls suffice

Choose an origin $O$ on the rotation axis close enough to the pole and off the surface normal level there so that $\sigma=(X-O)\cdot N<0$ on a small polar disk. For an arbitrary interval strictly inside the analytic pole chart, it suffices to show that (3) for radial tests there implies (3) near the pole. Indeed radial integration by parts in (3) at fixed $T$ leaves an analytic scalar function of the radius on the connected punctured chart. Vanishing on the test interval makes it identically zero there. Thus the following local computation only needs a small support disk about the pole.

Put $v=|X-O|^2/2$ and, off solution with $v$ fixed, define
$$
 W=2v-|\nabla v|^2,\quad \sigma=-\sqrt W,\quad
 S=(\nabla^2v-g)/\sigma,\quad T=\operatorname{cof} S,\quad
 D_*=\det S-K,\qquad N_*=(\det(\nabla^2 v-g)-KW)/W^{3/2}.
$$
Determinants use the current metric. We have
$$
 \nabla\sigma=-S\nabla v,\qquad
 \operatorname{div}(\sigma T)=-K\nabla v,\qquad
 \operatorname{div}T=D_*\nabla v/\sigma,\qquad D_*=\sqrt W\,N_* .
$$
The second formula follows by commuting the Hessian derivatives, and the third uses $TS=(\det S)I$. Use this local prescription to vary $T$ in (3). Its contribution is compactly supported. Since $D_*=0$ at the solution, the left side becomes
$$
                  -\int_D \zeta\,\delta_g N_*\,dA,\qquad
             \zeta=\nabla v\cdot Z+\lambda\sigma=(X-O)\cdot J .
$$
With an arbitrary compactly supported scalar variation instead, the same integration by parts gives $\int\zeta\,\delta_v N_*\,dA=0$. Thus $\zeta$ is a regular even homogeneous Jacobi adjoint in the polar disk with all radial metric measurements zero.

The first nonconstant term needed for the pole argument in R526 is nonzero here for a geometric reason. The regular complex relative coefficient has a simple zero at the pole. Its linear part is a nonzero real multiple of $z$ by the threefold character and reflection, while the rotational traceless tensor has zero linear part there. At the pole the conformal factor, the invariant scalar $\sigma$ and the height $v$ all have zero first derivative. Thus the traceless Hessian of the cubic term of $v$ is nonzero, using $\nabla^2v-g=\sigma S$ and the radial metric. This cubic is a nonzero multiple of $\Re z^3$. R526's homogeneous Taylor argument now applies verbatim: after axial subtraction a first harmonic $\Re z^{3j}$ produces its first nonzero angular mean at degree $4j$ by $j$ repetitions of the degree-one traceless principal coefficient. The radial metric test at that order is nonzero. It follows that $\zeta$ is a constant multiple of the axial height $(X-O)\cdot a$.

After subtracting the corresponding vertical translation, $(X-O)\cdot J=0$ on that disk. The map $n_*=(X-O)/|X-O|$ is a local diffeomorphism there since $\sigma\ne0$. Its infinitesimal variation preserves its round pullback metric $(g-dr^2)/r^2$, $r=|X-O|$, since both $g$ and $r$ have zero first variation. The resulting local spherical Killing field is the restriction of a rotation (its value and skew derivative at a point determine it by the Killing equation on geodesics). Thus the remaining $J$ is an ambient rotation about $O$. Equivariance under the rotation and a mirror leaves no such nonzero field. By unique continuation for the elliptic system, the original $Z$ is the tangential part of an axial translation on the full disk. For this last continuation one can work in isothermal coordinates for the first-order system: the two real principal matrices have no singular real pencil, so after inverting one, the other has nonreal conjugate eigenvalues. A smooth real change of the unknown converts it locally into a scalar complex Beltrami equation with bounded real-linear zeroth-order terms. The same similarity principle as in R371 gives unique continuation.

## No boundary distribution and fixed spectrum

For the vertical field just obtained, ordinary integration by parts represents (2) by precisely the boundary functional in (1) times the constant of translation. Subtract that functional and the corresponding volume distribution. Then $\mathcal V$ is supported on the boundary and annihilates $\operatorname{div}D$ for every $D$ vanishing on the boundary with $S:D=0$. It is zero. Indeed the map from this two-component tensor bundle to the normal column $Dn$ is invertible, by positivity of $S$ (in this frame the missing entry is solved by division by the positive tangential entry of $S$). Prescribe $D=0$ at the edge and solve recursively there for all normal derivatives through order $m+1$ to make $\operatorname{div}D$ have any desired boundary jet through order $m$. The leading matrix is this same isomorphism. Extend the finite jets by the Taylor polynomial in a collar and a cutoff, then average by the symmetries. A distribution on the boundary of order at most $m$ depends only on these jets, by a shrinking cutoff and Taylor's formula. This proves the claim. Equation (2) now gives zero for the remaining boundary functional because $Dn$ itself can be prescribed freely for tensors in $S:D=0$, without imposing the divergence. Duality proves the range assertion.

Finally fix the input log-spectrum. Its differential on rim tangents is a smooth multiplication map $\pi$. If $R$ denotes the lift of spectrum variations at the fixed metric, $\pi R=I$. The projection $I-R\pi$ is continuous in the smooth topology. It takes the dense unrestricted range to the range of just the radial controls with spectrum fixed. It preserves the hyperplane (1), since (1) kills all columns of $R$. The image of that hyperplane is exactly its intersection with $\ker\pi$. On the chosen nonzero relative profile $\ker\pi$ is naturally the space of odd phase variations, by pointwise differentiation of its complex polar coordinates and the positive determinant relation. This proves the final assertion even if (1) were to vanish identically on that subspace.

In particular, any finite list of real phase observations independent on this intersection is locally prescribed by finitely many compact radial controls, by finite-dimensional duality and the inverse function theorem. This varies the metric in the indicated polar intervals and leaves every negative-band equation and the two rims unchanged as material metrics. It gives no lower bound on the allowed target radius, and does not put an arbitrary infinite mismatch in the actual range.
