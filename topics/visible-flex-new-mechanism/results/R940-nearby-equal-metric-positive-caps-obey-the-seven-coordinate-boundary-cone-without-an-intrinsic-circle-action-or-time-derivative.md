# The same cone for an arbitrary common positive cap metric, without differentiating time

**Proved.** Let $X_0,X_1$ be two oriented $C^2$ immersions of the same closed material disk (including its rim), with identical induced metric $g$ smooth on the open disk. Suppose both second forms are positive definite inside. Let $R$ be the rotation between the two ordered spatial frames corresponding to any common positive material frame. If $R$ never has angle $\pi$, put
$$
 B=(X_0+X_1)/2,\quad W=(X_1-X_0)/h,\quad
 [Y]_\times=\frac{2}{h}(R-I)(R+I)^{-1},\quad
 C=W-Y\times B,\quad H=Y\cdot W
 \tag{7}
$$
for any $h\ne0$. The tuple $(Y,C,H)$ obeys the full [seven-coordinate boundary convex hull principle](R940-a-single-boundary-mixture-must-reproduce-all-seven-infinitesimal-motions-of-every-interior-cap-point.md), including relative interior on every compact subdisk. In addition any scalar combination maximized on the rim has nonpositive inward derivative there. The data and the derivative in this assertion refer to (7), **not** to either separate rotation generator on the original surfaces. They are computable from just the two boundary position jets through order two.

For a continuous family in spatial $C^2$ the rotation hypothesis is automatic for sufficiently close times. One may apply a separate direct Euclidean motion to either immersion first, provided the hypothesis is respected in the chosen placement. No symmetry of $g$, infinitesimal time velocity or continuous family connecting the pair is needed. The [index test](R940-every-nonvanishing-shifted-curvature-pair-on-a-radial-positive-cap-winds-at-most-minus-two.md) also works directly on $S_1-S_0$ for any two such isometries, even without the restriction on $R$, since both tensors satisfy the same Codazzi equations and Gauss determinant.

## Why the midpoint remains elliptic

The map $D=(I+R)/2$ is invertible of positive determinant and $dB=D\,dX_0$. The compatible unnormalized normal $\nu=D^{-T}N_0$ satisfies
$$
 \nu\cdot N_0=\nu\cdot N_1=1 .
$$
Indeed $D^{-1}=I-(R-I)(R+I)^{-1}$ differs from the identity by a skew map, and $\nu\cdot (N_0+N_1)=2$. Because both original Christoffel symbols coincide, differentiating the midpoint yields the second form $(S_0+S_1)/(2|\nu|)$ as bilinear form, positive definite inside. It is the midpoint's own metric that is now used. Interior smoothness of the original immersions follows locally as in the index argument.

Equation (7) gives $dW=Y\times dB$ exactly, so $B+\tau W$ is isometric to first order. Its first metric variation vanishes identically; therefore the connection and intrinsic Gauss curvature have zero first variation. Its second form variation $D_S$ is consequently Codazzi with $(\operatorname{cof}S_B):D_S=0$. The same skew differentiation gives $dY=R_{90}D_S^\sharp$ in the midpoint frame, where $R_{90}v=N_B\times v$. All terms in the elliptic inequality for the seven coordinates apply unchanged: the only uses of an intrinsic Killing field there were the linearized Gauss and Codazzi equations, and skewness of the **ambient differential** of $W$ on tangents. Both hold here even when $W$ is not tangent (in differentiating the tangential projection of $a+b\times B+\lambda W$ the usual normal-component correction is still required). Since $R$ is $C^1$ through the boundary, the inward test follows by ordinary differentiation.

## A moving belt with unrestricted interior material chart

Suppose, after placing the two surfaces, the entire rim positions, first frames and curvatures are supplied by a single oriented belt at arclength angles $\phi$ and $\phi+h$, with fixed belt radius factor $L$, inward coordinate $z$ and constant rim Gauss curvature. The common chart is required only **on the rim**; its vectors there are $T=L^{-1}\partial_\phi$ and $V=\partial_z$ in material notation. Take a sequence $h\to0$ with relative rotations avoiding angle $\pi$ throughout the disk. Suppose $k,m,n$ on the rim are $C^1$. Then (7) on the rim tends uniformly to (2) of the preceding convex hull proof. Moreover its two directional derivatives there tend uniformly to
$$
 U_\phi=L E(-m_\phi T+k_\phi V),\qquad U_z=E(-n_\phi T+m_\phi V)
$$
as in the [inward-cone calculation](R940-the-boundary-cone-of-a-positive-radial-disk-must-include-one-prescribed-direction-even-with-only-C2-gluing.md).

For the derivative assertion, differentiate $R\,dX_0(e)=dX_1(e)$ and $RN_0=N_1$ along a direction $v$. In the two matching orthonormal frames the skew map $dR(v)R^{-1}$ sends a tangent vector $e$ in frame 1 to $-(S_1-S_0)(v,e)N_1$, and sends $N_1$ to the tangent dual of $(S_1-S_0)(v,\cdot)$ there. The common connection terms cancel. Dividing by $h$ therefore has the stated limit in axial-vector form since the second forms along the rim are shifts. Differentiation of the Cayley expression in (7) gives
$$
 d[Y]_\times=4(I+R)^{-1}(dR/h)(I+R)^{-1}
$$
with the same limit because $R\to I$ on the rim. Apply $dC=-dY\times B$ and $dH=dY\cdot W$. This also derives the limit without any third jet of either cap.

Now a fixed exposing functional satisfying (3)–(4) in that calculation, with $\Delta>0$, is impossible. Indeed choose maxima of the corresponding finite-pair rim functional; these converge to the unique exposed point by uniform convergence. Their nonpositive inward derivatives tend to the strictly positive $\mu\Delta$ from the cone proof, a contradiction. The same argument needs only a unique global supporting maximum and differentiability of the limiting rim there, not a quantitative quadratic gap. Thus abandoning the interior circle action alone cannot repair a strict failure for this port. Exact common metrics on the pairs are essential. The argument gives no lower bound on the tolerance of an inexact metric.

### Closed arcs and fixed test directions

There is a practical, derivative-local version which does **not** require locating the contact or bounding the curvature of the scalar maximum. For one fixed $(a,b,\lambda)$ let $f$ denote the limiting rim height of the seven entries and let
$$
 j=(a+b\times X+\lambda W)\cdot(-n_\phi T+m_\phi V).
$$
If a finite union of open arcs $I$ and one point $\phi_*$ in it have
$$
 f(\phi_*)>\max_{\phi\notin I} f(\phi),\qquad \min_{\overline I} j>0 ,
$$
the same near-pair exclusion follows. All sufficiently small finite-pair maxima must lie in $I$ and the derivative there has a uniform wrong sign. Here convergence of the values on the whole rim and convergence of the derivatives on $\overline I$ suffice. For a **given finite pair** one can use the corresponding height and its actual derivative in (7); the argument then needs only continuous position two-jets and no rim curvature derivatives anywhere. For example if $F_i=(T_i,V_i,N_i)$,
$$
 \partial_V R=F_1
 \begin{pmatrix}
 0&0&m_1-m_0\\
 0&0&n_1-n_0\\
 -(m_1-m_0)&-(n_1-n_0)&0
 \end{pmatrix}
 F_0^T .
$$
Use this in the displayed Cayley derivative, take its axial vector, and dot with $a+b\times B+\lambda W$. No numerical differentiation of the unknown cap is involved.
