# Convex horizontal sections turn the inward curvature bound into global rolling balls and give focal reach on a common axis

**已证明。** Let $\Sigma$ bound a compact body $\Omega$. Assume each horizontal plane between the bottom and top heights cuts $\Omega$ in one strictly convex planar disk. The boundary circles are regular and parametrized by their horizontal outward normal angle. The two extreme sections each consist of one smooth pole where the limiting normal is vertical. Then the single upper bound $\kappa_{\max}\le1/r$ for $S=dN$ guarantees the interior rolling-ball condition of radius $r$ on the whole body.

If in addition a fixed vertical line passes through the interior of every intermediate section, the two poles are nondegenerate, and both principal curvatures are bounded in absolute value by $1/r$, then $\operatorname{reach}(\Sigma)\ge r$. Under these hypotheses the reach equals $1/\max_{\Sigma,i}|\kappa_i|$. The line may approach the sectional boundary arbitrarily closely near either pole. For sections with shifting centers and without this line assumption, the scalar upper bound in (4) below is a separate sufficient condition for all exterior balls.

We use $C^2$ physical surfaces and a $C^2$ support $h(z,\phi)$ with $\rho=h+h_{\phi\phi}>0$ on the regular open cylinder. Limits of the normals at both poles are uniform in $\phi$. These hypotheses hold on the true analytic spindle caps and are explicit requirements on any attached annuli. A family with the same uniform curvature bound at every time inherits the same rolling radius at every time.

## Interior balls

Write $n=(\cos\phi,\sin\phi)$, $e=\partial_\phi n$, $p=h_z$, $a=(1+p^2)^{1/2}$, $q=p/a$, and $b=h_{z\phi}$. At a regular height the boundary and outward normal are
$$
 X=(h n+h_\phi e,z),\qquad N=(n,-p)/a .
$$
In the orthonormal frame $(e,0),(pn,1)/a$, the shape operator is
$$
 S=\frac{(1,-b/a)^{\mathsf T}(1,-b/a)}{a\rho}
       -q_z e_2e_2^{\mathsf T},\qquad q_z=h_{zz}/a^3.                     \tag{1}
$$
Indeed $X_\phi=\rho(e,0)$ and $X_z=b(e,0)+(pn,1)$. Differentiating $N$ along the resulting two unit tangents gives (1).

Fix $0<s<r$. From $I-sS>0$, its lower diagonal entry and determinant give
$$
 1+s q_z>0,\qquad
 (1+s q_z)(\rho-s/a)-s b^2/a^3>0.                                      \tag{2}
$$
For every $\phi$ the height $\zeta=z+s q$ of $X-sN$ increases strictly with $z$. The limiting $q$ equals $+1$ at the bottom and $-1$ at the top. Thus $\zeta$ runs over the same full interval $(z_{\min}+s,z_{\max}-s)$ for every $\phi$. At a fixed such $\zeta$, set $H^-(\zeta,\phi)=h(z,\phi)-s/a$. Implicit differentiation gives
$$
 z_\phi=-\frac{s b}{a^3(1+s q_z)},\qquad
 H^-_\phi=h_\phi,\qquad
 H^-+H^-_{\phi\phi}=\rho-\frac{s}{a}-\frac{s b^2}{a^3(1+s q_z)}>0.       \tag{3}
$$
The entire inner-center curve at this height is therefore $H^- n+H^-_\phi e$, with strictly positive radius of curvature and horizontal normal winding once. It bounds a strictly convex disk of support $H^-$. In particular, each of its points $C_h$ satisfies $C_h\cdot n_\phi\le H^-(\zeta,\phi)$ for **every** $\phi$. One may verify this directly by differentiating the projection of the center curve onto a fixed $n_\phi$, whose derivative is its positive radius times $\sin(\phi-\theta)$.

For that $\phi$, let $z_0$ be the unique solution of $\zeta=z_0+s q(z_0,\phi)$. The upper semicircle in the horizontal support coordinate has graph
$$
 f(y)=H^-(\zeta,\phi)+\sqrt{s^2-(y-\zeta)^2},\quad |y-\zeta|<s .
$$
It touches $h(\,\cdot\,,\phi)$ at $z_0$. Its normalized slope $f'/\sqrt{1+f'^2}$ is $q(z_0,\phi)-(y-z_0)/s$. By (2) the normalized slope of $h$ decreases more slowly than this affine slope. Comparing the two ordinary slopes on each side of $z_0$ and integrating shows $f(y)\le h(y,\phi)$ throughout the semicircle. The whole height interval of the semicircle lies between the two poles because $\zeta\in[z_{\min}+s,z_{\max}-s]$. Consequently, for every $Y$ in the ball with center $(C_h,\zeta)$ and radius $s$,
$$
 Y_h\cdot n_\phi \le C_h\cdot n_\phi+\sqrt{s^2-(Y_z-\zeta)^2}
 \le h(Y_z,\phi).
$$
Taking all $\phi$ puts the complete ball inside $\Omega$. Continuity includes the polar centers. Letting $s$ increase to $r$ includes the endpoint radius. Conversely, an interior tangent ball of radius $r$ at each point implies $S\le I/r$ by local second-order contact. Thus in this sectional class the single principal-curvature inequality is also necessary for the interior balls.

## Exterior balls and the common-axis consequence

For the version with moving sectional centers assume
$$
                         q_z\le 1/r.                                      \tag{4}
$$
At a source $(z_0,\phi_0)$ the exterior center $X+sN$ projects in the vertical plane with horizontal coordinate $Y_h\cdot n_{\phi_0}$ to $(h(z_0,\phi_0)+s/a,\,z_0-sq)$. Its lower semicircle touches $h(\,\cdot\,,\phi_0)$ at $z_0$ and has normalized slope $q(z_0,\phi_0)+(y-z_0)/s$. By (4), the graph of $h$ stays on or below this semicircle. Every point of every true section satisfies $Y_h\cdot n_{\phi_0}\le h(Y_z,\phi_0)$, so the open exterior ball contains no point of the closed body. The comparison only uses heights at which the body exists. Closing the cap and radius limits gives the assertions at the poles and at $s=r$.

For the common-axis assertion put the axis at the horizontal origin. Then $h>0$ on every intermediate section. Apply the exterior half of the previously proved global normal-coordinate argument. For $0\le d<r$, the map $X+dN$ is an immersion with its original normal. Its height has just the original two polar critical points. Each noncritical level is one circle on the material sphere by continuation from a pole. At every point of that level,
$$
 (X+dN)_h\cdot N_h=(h+d/a)/a>0.
$$
Hence the physical bearing increases strictly around each level. Its degree is one near each pole and stays one on regular levels. At a fixed physical height and bearing the horizontal radius of the offset has derivative $1/(e_{\rm rad}\cdot N_h)>0$ with respect to $d$. The allowed values of $d$ are an interval because the extremal heights are $z_{\min}-d,z_{\max}+d$. Distinct positive offsets are nested, and the exterior normal ray up to distance $r$ has its original point as unique nearest point. For instance if a nearer boundary point existed for some exterior ray point, its shortest normal segment would also come from the exterior side and would meet an earlier offset, contrary to nesting. Limits give the exterior open balls. [Earlier two-pole height and degree argument](R939-five-moving-analytic-waists-admit-a-closed-family-with-two-constant-height-convex-rims-and-certified-horizontal-support-through-the-whole-bridge.md)

The interior and exterior ball inequalities together are $2r|N(X)\cdot(Y-X)|\le |Y-X|^2$ for all ordered boundary points. A point within distance $r$ with a nearest boundary point $X$ lies on its normal. For $Y\ne X$ the preceding inequalities make $Y$ strictly farther away, proving the reach bound. The local contact bound $\operatorname{reach}(\Sigma)\le1/\max|\kappa_i|$ follows by taking $Y$ to $X$ in a principal direction in the rolling-ball inequalities for any smaller reach radius.

For a centered, strictly convex sectional construction this reduces certification of every spatial point pair to proving the sectional hypotheses and the two local spectral bounds over the whole surface and time interval. It supplies a test of shape and thickness. The uniform common material metric, the diameter used to set the required radius, and both motion amplitudes must still be established on the same moving surfaces. The seventeen new direct outer bridges have a measured terminal peak of $6.5463$ and explicit signed penetrations. [Actual two-point and spectral measurements](R939-seventeen-direct-physical-outer-bridges-at-the-raised-initial-and-lowered-final-poles-preserve-convex-sections-and-exhibit-a-terminal-two-point-obstruction.md)

## Two affine matrices certify both physical curvature signs at finite amplitude

Suppose the unknown is a new support $h$ on physical height and angle. At every regular point take the parameter columns in order $(\phi,z)$ and put
$$
 J=\begin{pmatrix}\rho& b\\0&p\\0&1\end{pmatrix},\qquad
 D=\operatorname{diag}(\rho,-h_{zz}),\qquad w(p)=(1+p^2)^{-1/2}.
$$
In the ambient basis $(e,n,e_z)$ these are the true tangent matrix and $a$ times the true second fundamental form with the $dN$ convention. In particular the mixed entry of $D$ vanishes even for $b\ne0$. Thus the exact two-sided physical curvature constraint is $BaJ^{\mathsf T}J\pm D\succeq0$ for both signs. Here $B>0$ is the target curvature, and $\rho>0$ is imposed separately.

Fix any anchor data $p_0,J_0$ and let $C=a_0J_0$, $U=C^{\mathsf T}C$, $\delta=p-p_0$. Define the affine two-by-two form
$$
 L=C^{\mathsf T}J+J^{\mathsf T}C-U\big(w(p_0)+w'(p_0)\delta\big).
$$
A finite sufficient condition consists of the two affine matrix inequalities
$$
 \begin{pmatrix}
 BL\pm D& \sqrt{B/8}\,\delta\, U^{1/2}\\
 \sqrt{B/8}\,\delta\, U^{1/2}&I_2
 \end{pmatrix}\succeq0.                                                    \tag{5}
$$
Both inequalities are valid for any finite support change, including one that sends a signed slope through zero. The square root is a constant positive semidefinite two-by-two matrix.

To verify (5), complete the matrix square
$$
 aJ^{\mathsf T}J-(C^{\mathsf T}J+J^{\mathsf T}C-w(p)U)
 =a(J-w(p)C)^{\mathsf T}(J-w(p)C)\succeq0 .
$$
The global maximum of $w''(p)=(2p^2-1)/(1+p^2)^{5/2}$ occurs at $p^2=3/2$ and is less than $1/4$. Taylor's bound gives $w(p)\le w(p_0)+w'(p_0)\delta+\delta^2/8$. Therefore $aJ^{\mathsf T}J\succeq L-\delta^2U/8$. The Schur complements of (5) force $BaJ^{\mathsf T}J\pm D\succeq0$. Both the completed square and the Taylor remainder vanish to second order at the anchor, so this finite sufficient form retains the exact values and first variations there.

If the new physical support traces $(\rho,b,p,h_{zz})$ are polynomials on a common cell, fix $C,p_0$ throughout that cell and express the two full matrices in a common Bernstein basis. Positive semidefiniteness of every coefficient matrix and positivity of every $\rho$ coefficient suffice on the entire cell by convexity. Equivalent interval enclosures can include analytic donor tails and time dependence. The same criterion at a finite set of stations only tests those stations. On a common-axis sphere, a complete cover including the two hard caps and both true joins certifies reach $1/B$ or greater through the preceding result.
