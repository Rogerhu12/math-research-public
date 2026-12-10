# A scalar return problem and an offset test on the complete R1645 plate

The [four complete saddle strips](R1645-four-whole-longitudinal-saddle-strips-on-the-thick-plate.md) specify the two long boundaries of each remaining return. The two rigid ends specify its short boundaries. We give a reduction that allows a changing transverse profile and passes through tangency to the lateral projection. The normal-offset test below applies to the actual nonconvex centre line and signed collars. Solving the remaining scalar system with these physical edge data is open.

## Reconstruction across both projection signs

Use fixed coordinates on one remaining rectangle $-L\le u\le L$, $0\le v\le V$, increasing from top to bottom, with the physical hard data on short adjoining collars included. One may choose a uniform transverse clock by the reference side arc, since all central transverse sections of the auxiliary body agree. At the rigid edges $u=\pm L$ take the unmodified straight end neighbourhood. Reflect the completed positive side to get the opposite side. Write a proposed fixed metric as $E\,du^2+2F\,du\,dv+G\,dv^2$ extending the hard metrics. At each time seek the $y$ coordinate $Y(u,v)$ and a signed component $B$, with
$$
 P=\sqrt{E-Y_u^2}>0,\qquad A=(F-Y_uY_v)/P,\qquad
 A^2+B^2+Y_v^2=G .
 \tag{1}
$$
Use complex coordinates $Z=x+iz$. Let $\phi(u,0)$ be the angle of the known horizontal derivative $Z_u$ there. Propagate this real angle by
$$
 \phi_v-(A/P)\phi_u=B_u/P .
 \tag{2}
$$
Assume $Y$ of class $C^2$, the derived coefficients and $B$ of class $C^1$, and that the transported angle is $C^1$. It is computed by the ordinary characteristics $du/dv=-A/P$, which stay in the rectangle as $A=0$ at the rigid ends. The remaining differential equation is
$$
 P_v-A_u+B\phi_u=0 .
 \tag{3}
$$
Use the prescribed $Y$, $B$ and $\phi$ traces on all the given collars. Their signed definitions are $Z_u=P e^{i\phi}$ and $Z_v=(A+iB)e^{i\phi}$ there. In particular the terminal angle trace on the lower strip must be attained by (2), modulo a full turn. There is no division by $B$ even when it vanishes on an entire boundary.

Equations (2),(3) give $\partial_v(Pe^{i\phi})=\partial_u((A+iB)e^{i\phi})$. Integrating from the given upper left corner gives one $C^2$ position $Z$. The entire prescribed collar is connected around the rectangle, so matching its derivatives gives every position and both jets there. Equation (1) gives the actual full metric. Conversely a true realization with nonzero projected longitudinal speed supplies these equations by choosing its lifted angle. The criterion $P>0$ holds on the R1645 hard data for the chosen widths by uniform $C^2$ closeness to the unperturbed plate, where $P=1$ on the faces and the meridian labels have horizontal longitudinal derivative of length one. Continuous input paths in the stated norms produce strong spatial-$C^2$ continuity.

For an error version keep (1) and the prescribed collars exact. Let $R=\partial_v(Pe^{i\phi})-\partial_u((A+iB)e^{i\phi})$, with $|R|\le\epsilon$. First integrate the $u$ derivative from the prescribed left end. Then the transverse derivative error is at most $2L\epsilon$. The position error $W(v)$ on the right has $W(0)=0$, $|W'|\le2L\epsilon$ and $|W|\le2LV\epsilon$. Subtract $b(u)W(v)$ from the complex position for a smooth nondecreasing cutoff $b$ equal to zero near the left and one near the right. In the end neighbourhoods exact longitudinal matching makes this correction exact. Near the top and bottom $W$ already vanishes by integration of the exact prescribed data. For this error construction assume the integrated position has two continuous derivatives, for example by using smooth trial fields in the interior with the exact hard maps in their collars. The errors of the two columns are bounded by $2LV\|b'\|_\infty\epsilon$ and $4L\epsilon$. If the least eigenvalue of the material matrix is at least $\lambda>0$, put
$$
 d=\frac{\epsilon}{\sqrt{\lambda}}
 \sqrt{(2LV\|b'\|_\infty)^2+(4L)^2}.
$$
The relative spectral Gram error is at most $2d+d^2$ by applying the column bounds to each material unit vector. This alone does not control the curvature or global injectivity of the corrected map.

## A pointwise criterion for the entire signed normal cylinder

Use the original rigid transverse ends and the full central cylinder, including the plates and both side rectangles. At one time write $X=\gamma_x(L)$ and $H(\gamma_x(s))=\gamma_z(s)$ on $[-X,X]$ for the reference centre-line graph. Extend $H$ constantly beyond those ends. Choose the normal $n$ to agree with the prescribed outward end normals. Assume that the closed realization is a regular $C^2$ immersion, agrees on the end neighbourhoods, and has absolute principal curvatures strictly below $1/\rho$ for some $0<\rho<1$. Write a central point as $(x,y,z)$. The single test
$$
 n_y (y+\sigma n_y)+n_z(z+\sigma n_z-H(x+\sigma n_x))>0
 \quad\text{for every }|\sigma|\le\rho
 \tag{4}
$$
suffices for embedding and reach at least $\rho$, over the entire closed plate.

Indeed each normal layer is regular, and (4) forces $(n_y,n_z)\ne0$. The $x$ coordinate on that layer has no critical points in the central cylinder. Its boundary values are exactly $\pm X$ since $n_x=0$ at the two seams. The whole interior therefore lies strictly between these values. At a central point of the offset layer record its $x$ coordinate and its polar angle about $(y,z)=(0,H(x))$ in that plane. This gives a local diffeomorphism onto the product of the longitudinal interval and a circle since the transverse level tangent is orthogonal to $(n_y,n_z)$, and (4) gives nonzero angular derivative. At the boundaries the same holds in one-sided charts. The map is a proper local homeomorphism and hence a covering. Its degree in absolute value is one since the end section at $X$ is the original convex section at offset distance $\sigma$ surrounding its centre, with each angle covered exactly once. Thus every layer has a unique positive radial value at each fixed pair of coordinates.

For fixed $x$ and polar angle write that radius as $R(\sigma)$ and the unit radial vector in the transverse plane as $e$. The parameter-dependent local inverse is $C^1$. Differentiating the physical layer point at those fixed coordinates and pairing with $n$ gives $R'(\sigma)(e\cdot n)=1$ since parameter derivatives at fixed $\sigma$ are tangent. By (4), $R$ increases strictly. Consequently all the central signed layers are jointly injective. On each rigid end the old signed tube proof applies and all points there lie outside the open central slab. In detail the end is a unit offset of the convex end core and at any signed distance in this range it is still a positive offset along the same outward normal. Its longitudinal normal component points outward or is zero. The only points on the shared boundary plane are the given seam. Hence the entire normal map is injective and regular. Nearest points on the compact closed surface give the asserted reach.

For the unperturbed broad plate let $m=(m_y,m_z)$ be the outward unit normal of its convex transverse section. Write its meridian position as $(Y,Z_0)$. The spatial outward normal is $m_y e_y+m_z N(s)$. The meridian is the unit offset of a section symmetric in both coordinate axes, so $m_yY\ge m_y^2$ and $m_z Z_0\ge m_z^2$. At signed offset $\sigma$ its projected point in the $xz$ plane is $\gamma(s)+(Z_0+\sigma m_z)N(s)$. The graph has normal reach at least $1/.49$ since every offset with absolute parameter strictly less than $1/.49$ has its specified foot by R1638. Since $|Z_0|<1.013$, the signed vertical difference from the graph has the sign of $Z_0+\sigma m_z$ and magnitude at least its absolute value. Also $\cos\alpha>.48$. Thus the left side of (4) is at least
$$
 (1-\rho)(m_y^2+.48m_z^2)\ge .48(1-\rho).
$$
For any fixed $\rho<1$ these inequalities and the strict curvature margin persist under sufficiently small spatial $C^2$ changes, uniformly through the compact movie. This verifies that (4) applies on the complete hard assembly for sufficiently small fixed parameters in R1645, while giving an independent test for a changed physical return.

## The lateral height cannot be frozen

On a connected closed material surface any continuous isometric $C^2$ movie with one fixed Cartesian height $Y$ is a rigid motion. This includes faces with open intervals where the horizontal projection has rank one. To prove it write $Z_t=x_t+iz_t$. The common horizontal Gram tensor is $g-dY^2$, of rank at least one. At each point the maps $dZ_0,dZ_t$ differ by a unique proper plane rotation $Q$. At rank two it is proper by time continuity, and at rank one its proper extension from the image line is unique. The rotation field is $C^1$ in space by choosing any local material vector whose projected image stays nonzero.

For fixed time take a local angle $a$ for $Q$. Differentiating $dZ_t=Q\,dZ_0$ gives $da\wedge dZ_0=0$. Thus $dQ=0$ on the rank-two set. On the rank-one set $V=\nabla_gY$ has length one and spans the kernel of $dZ_0$, so $dQ(V)=0$ there as well. It follows that $Q$ is constant on trajectories of the complete $C^1$ vector field $V$. Every trajectory visits the open rank-two set in finite forward time, since otherwise $Y$ would increase forever at rate one on the compact surface. A finite-time flow map is a local diffeomorphism, so the local constancy on the open rank-two set transports back to every starting point. Connectedness gives one rotation. Integrating gives a single ambient rigid motion.

In fact on an open connected region of strictly negative curvature, fixing $Y$ already gives one rigid motion there. The rank-two set is dense, since an open rank-one set has constant ambient tangent direction $e_y$ and hence zero determinant of the shape operator. Continuity of $dQ$ suffices in this case. Thus every active negative collar whose seam changes its curvature already has genuine lateral motion. The conclusion on closed surfaces excludes a globally frozen height. It leaves open which portions of a further return can use a fixed height.
