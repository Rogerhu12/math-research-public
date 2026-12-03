# A finite convex metric step for both material coordinates of one registered sphere

**已证明。** The two complete material coordinates and the Cartesian map can change in the same finite step while keeping a single prescribed rotational metric on the target sphere. The direction tests below suffice for that metric, are convex for affine changes of the unknowns, and differ from the actual norm tests by at most second order near the current state. They can be evaluated at original spatial labels even when the new material latitudes cut across the old rings. This gives a two-coordinate extension of the fixed-angle moving-tangent test.

## Registration and the fixed metric

On the target annulus fix meridian arclength $s$ and $g=ds^2+p(s)^2d\theta^2$, where $p>0$ is a single fixed $C^2$ function. The two closed polar pieces and their material charts are part of this same target. Work on a compact annulus away from the polar charts. Write its spatial labels as $x=(t,u)$, the original regular immersion as $X_0$, and its orientation-preserving $C^2$ registration as $\Psi_0=(s_0,\theta_0)$. Use a degree-one angular lift. For scalar $C^2$ fields $v,w$ periodic in $u$ and an $\mathbb R^3$-valued $C^2$ field $Y$, put
$$
 X=X_0+Y,\qquad \Psi=(s_0+v,\theta_0+w),\qquad F=X\circ\Psi^{-1}.
$$
Clamp $Y,v,w$ to zero on both marked open collars when their positions and registration must be kept. On those collars $\Psi$ equals the prescribed registration, which already includes any chosen arclength conversion. Impose the original equivariance on $X,\Psi$, for instance an even meridian displacement and an odd angular displacement under a meridian reflection. The metric on $(s,\theta)$ then stays fixed while its pullback $\Psi^*g$ on $(t,u)$ changes.

Here is one convex sufficient orientation test. In a common coordinate chart require $\operatorname{sym}(D\Psi\,D\Psi_0^{-1})\succeq\delta I$ for some $\delta>0$. This matrix is affine in $dv,dw$. It is invertible, with positive determinant by the homotopy from the identity. The new first coordinate cannot attain a maximum or minimum in the interior because that would annihilate $d(s_0+v)$. Consequently interiors map to interiors. The fixed boundary maps, the degree-one lift and compactness give a diffeomorphism of the annuli. Equivalently the proper interior local diffeomorphism is a finite covering, whose degree is one from either fixed boundary collar. Extend by the original registration across the two polar pieces. The test uses regular coordinates only where they change.

## The directional inequalities

At each source point write $A=dX$, $A_0=dX_0$ and the two rows of the old coframe as $B_0=(ds_0,\ p_0d\theta_0)$ with $p_0=p(s_0)$. The true new coframe is $B=(ds_0+dv,\ p(s_0+v)(d\theta_0+dw))$. Form its affine approximation
$$
 \widetilde B=(ds_0+dv,\ p_0(d\theta_0+dw)+p'_0\,v\,d\theta_0).
$$
Choose an interval containing $s_0$ and all prospective $s_0+v$ at this point. Let $M_1,M_2$ bound $|p'|,|p''|$ there. For each nonzero material tangent $z$, put $h=|B_0z|>0$. For any fixed $\eta>0$ define the convex quadratic
$$
 R(z)=\frac{M_2}{2}v^2|d\theta_0z|
       +\frac{M_1}{2}\left(\eta v^2 h+\frac{|dw\,z|^2}{\eta h}\right).
$$
Taylor's formula, the mean value bound and Young's inequality give $|(B-\widetilde B)z|\le R(z)$. The two omitted terms are exactly $[p(s_0+v)-p_0-p'_0v]d\theta_0z$ and $[p(s_0+v)-p_0]dw\,z$ in the angular row. Each term in $R$ is homogeneous of degree one in $z$. When $w$ is fixed at zero its mixed term vanishes and the entire $M_1$ charge can be removed. A direction-independent normalized budget is obtained by replacing $|d\theta_0z|$ by $h/p_0$ and $|dw\,z|$ by $h\|dw B_0^{-1}\|$.

For $0\le\varepsilon<1$, set $a=\sqrt{1-\varepsilon}$ and $b=\sqrt{1+\varepsilon}$. Hats denote unit vectors. For all $z\ne0$ impose
$$
 \begin{split}
 |Az|+bR(z)&\le b\,\widehat{B_0z}\cdot\widetilde Bz,\\
 a\bigl(|\widetilde Bz|+R(z)\bigr)&\le\widehat{A_0z}\cdot Az .
 \end{split} \tag{1}
$$
These are convex constraints in the field coefficients, representable by second-order cones for a fixed direction. The upper test gives $|Az|\le b\,\widehat{B_0z}\cdot Bz\le b|Bz|$. The lower test gives $a|Bz|\le\widehat{A_0z}\cdot Az\le |Az|$. Squaring the two inequalities and changing variables by the single diffeomorphism proves
$$
              (1-\varepsilon)g\preceq F^*e_{\rm Eucl}
                               \preceq(1+\varepsilon)g
$$
on every region where the tests hold for all directions. The prescribed collars and the two polar pieces use their own metric checks. Positive definiteness and regularity in the active region follow also from $a>0$ and $\det D\Psi>0$.

The tests equal the true two directional tests at $v=w=Y=0$. On a compact regular annulus the excess in each inequality is uniformly $O((\|dY\|+\|v\|_{C^1}+\|w\|_{C^1})^2)h$. Indeed the excess over $|Az|-b|Bz|$ in the upper line is bounded by $b(2R+|Bz|-\widehat{B_0z}\cdot Bz)$, and over $a|Bz|-|Az|$ in the lower line by $2aR+|Az|-\widehat{A_0z}\cdot Az$. For any $y_0\ne0$ and $|y-y_0|<|y_0|$, the support loss is at most $|y-y_0|^2/[2(|y_0|-|y-y_0|)]$, by splitting $y$ into its parallel and orthogonal parts. Compactness supplies positive old singular values relative to $B_0$. This proves first-order agreement ray by ray even at coincident principal stretches. It gives no general equality of feasible sets at an active boundary.

## Positions, phases and verification

For target rotations $R_\alpha(s,\theta)=(s,\theta+\alpha)$ take the registered family $F_\alpha=F\circ R_\alpha$. Its common metric bound follows for every phase from rotation invariance of the very same $g$. In spatial coordinates the true correspondence is $\Psi^{-1}R_\alpha\Psi$. The shape, curvature, diameter and reach of $F$ are those of $X$, so in a pure coordinate step they are identical to the old geometry. In a simultaneous Cartesian step these geometric requirements must hold for its new $X$. Marked patch and material-displacement arguments transfer when the registrations and the required translated markings on the protected collars agree with their original ones. Family requirements involving more than this static phase action still require their own construction.

A finite return can report the actual generalized spectrum of $(A^TA,B^TB)$ at each old spatial label, together with its new $(s,\theta)$. An all-angle ordered comparison for an individual new latitude must compare inverse images **at that same new $s$**. Unequal new latitudes of an old ring cannot be paired for that purpose. A continuously certified whole metric bound would apply to all phases directly and imply ordered distortion at most $(1+\varepsilon)/(1-\varepsilon)$. Finite rows, sampled positivity, or favorable paired sites alone establish only their reported discrete measurements. A refinement on this fixed target must retain $p$, its definitions on the caps, and the hard material collars through the refinement.
