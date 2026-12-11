# Nonplanar material latitudes, a horizontal tube criterion, and elimination of both common scales

**Proved.** The longitude formula for [moving material rings](./R940-eliminate-the-longitude-by-a-single-primitive-for-the-entire-nonradial-material-metric.md) admits a direct physical implementation with two unconstrained spatial fields per time and a full normal tube test. A material latitude may rise and fall in height as its longitude varies. The normal curvature in the **horizontal** tangent direction must then be taken on a different family of curves.

## Physical coordinates and the tube

Let $n=(\cos a,\sin a,0)$ and $e=n_a$. On a quadrant-reflected cap use
$$
 X(v,a)=h(v,a)n+h_a(v,a)e+z(v,a)e_3,\qquad \rho=h+h_{aa}.
$$
Here $a$ is the exterior normal angle of the **planar projection of the material latitude**. Both $h,z$ can depend on $a$. They are even about both mirrors. Use the moving oval at $v=0$ with $h_v=0$, $h_{vv}=-K_0D^2\rho$, $z=0$, $z_v=D$, $z_{vv}=0$. At the upper pole, $y=1-v$, assume
$$
 h=\kappa y+O(y^3),\qquad z=H-H\pi^2 y^2/8+O(y^3)
$$
for fixed $\kappa=P\pi/2$ and $D=H\pi/2$. Use the corresponding differentiated estimates for the derivatives below. The actual quintic fields are smooth in angle and piecewise analytic in $v$, with four matching radial derivatives. Reflect the other half in $z=0$.

In the orthonormal basis $(n,e,e_3)$,
$$
 X_v=(h_v,h_{va},z_v),\qquad X_a=(0,\rho,z_a),\qquad
 X_a\times X_v=(p,q,-\rho h_v)
$$
where $p=\rho z_v-z_a h_{va}$ and $q=z_a h_v$. Suppose $\rho>0,z_v>0,p>0$ before the pole. Use $N=(X_a\times X_v)/|X_a\times X_v|$, the outward normal. Write $g_{ij}=X_i\cdot X_j$, $b_{ij}=-N\cdot X_{ij}$ and $K=\det b/\det g$ in order $v,a$. Define
$$
 c=\frac{z_a^2 b_{vv}-2z_a z_v b_{va}+z_v^2 b_{aa}}{p^2+q^2}.
$$
If $c>0$, the full operator norm of the physical shape is at most $1/R$, and $|K/c|\le1/R$ on the upper cap, then this doubled sphere is embedded with reach at least $R$.

To prove this, fix actual height. Its horizontal tangent in the direction of increasing $a$ is
$$
 X_a-(z_a/z_v) X_v=(-q,p,0)/z_v .
$$
The coefficient along $e$ is positive, so the turning number is one. The exterior planar normal is $(p,q,0)/\sqrt{p^2+q^2}$. Its dot product with $N$ is positive, and the normal curvature in the horizontal unit tangent direction is precisely $c$. Thus the planar signed curvature is positive. The section is a strictly convex oval. Indeed its tangent angle increases through one turn, so each directional height has a unique maximum and the corresponding line supports the entire curve. Distinct heights are disjoint. The fixed jets give two regular poles and a regular doubled waist.

Reparametrize by actual height and the exterior planar normal angle of that section. In these coordinates the [horizontal support criterion](./R940-horizontal-support-and-one-extra-shape-bound-suffice-for-the-full-closed-normal-tube.md) applies. The first diagonal entry in its orthonormal shape matrix is $c$. The matrix has the form
$$
 \begin{pmatrix} c&-c\beta\\ -c\beta&\tau+c\beta^2\end{pmatrix}
$$
up to changing the sign of the second frame vector. Its determinant gives $\tau=K/c$. This proves the assertion without differentiating a numerical inversion of the horizontal sections. The test passes to the poles by the smooth limits in the physical charts. The extra bound $|K/c|$ cannot be based on the tangent of the material latitude unless the latter is horizontal.

## Global registration and one fixed metric

Set $\lambda=|X_a|$, $U=|X_a\times X_v|/\lambda$ and $V=X_v\cdot X_a/\lambda$. Use the angular mean notation $\langle\,\rangle$, and for any quadrant-even $F$ write $\mathcal I F(a)=\int_0^a(F-\langle F\rangle)\,d\xi$. Set
$$
 f=\langle\lambda\rangle,\quad \alpha=a+\mathcal I\lambda/f,\quad
 S=V-\mathcal I\lambda_v+\frac{f'}f\mathcal I\lambda .
$$
The primitive gives $S=V-f\alpha_v$ identically. Since $\alpha_a=\lambda/f>0$, the material longitude $\phi=\alpha-\pi t/2$ is global on each open latitude. In the variables $(v,\phi)$ the physical metric is
$$
 U^2\,dv^2+(f\,d\phi+S\,dv)^2 .
$$
Fix a finite list of comparison clocks once the physical controls are chosen. Define $\log L(v)$ by averaging $\log U$ over these clocks and uniformly in the original $a$. Define $\log J(v)$ by averaging $\log f$ over these clocks. The single comparison $L^2dv^2+J^2d\phi^2$ applies also at every other clock. These averages are the unique minimizers of the respective squared log deviations at each $v$. The differential in its orthonormal frame has triangular matrix with entries $A=U/L$, $B=S/L$, $C=f/J$, in the order
$$
 T=\begin{pmatrix} A&0\\B&C\end{pmatrix}.
$$
Writing $E=A^2+B^2,\ G=C^2$, the full spectral error is
$$
 \left|(E+G)/2-1\right|+\sqrt{((E-G)/2)^2+(BC)^2}.
$$
Thus elimination of both scales in a least-squares objective is compatible with measuring the full final spectrum. The shear term $S/U$ can be priced independently of both scales.

At the waist $\lambda_v=0$, $U=D$, $U_v=0$, $J=C_{\rm waist}$, and $S=0$. These follow from the prescribed jets and $X_v=D e_3$. The latitude and its integral longitude therefore extend through the reflected waist with matching second derivatives. At a pole $\lambda=\kappa y+O(y^3)$, $U=\kappa+O(y^2)$, $\alpha=a+O(y^2)$. In Cartesian material coordinates of radius $y$, the horizontal map is the leading rotation and scaling plus an order-three remainder whose first two derivatives have orders two and one. The height has a common radial quadratic term. Also $J=\kappa y+O(y^3)$ and $L=\kappa+O(y^2)$, with one-sided analytic expansions for the fields here. The Cartesian metric has a direction-independent constant term, quadratic terms from $y^2$ times the identity and the radial projection, and a remainder of order three with two differentiated estimates. This proves regularity and, for continuous coefficients with the stated uniformly regular bounds, continuity in $C^2$.

## Physical normal equations after scale elimination

On each radial sample, subtraction of the mean of a block of $m$ logarithmic values is the orthogonal projection $P=I-{\bf1}{\bf1}^T/m$. For the uncentered residual vector $b$ and derivative $D$, write their row means as $\bar b,\bar D$. The exact normal contribution becomes
$$
 D^TPD=D^TD-m\bar D^T\bar D,\qquad D^TPb=D^Tb-m\bar D^T\bar b.
$$
This allows local physical derivatives before coupling all clocks by just two rows per radial site. The [solver](../scripts/r940_solve_physical_latitudes_with_variable_heights_and_eliminate_every_longitude_and_both_common_scales.py) uses the even trigonometric interpolant in angle and integrates its nonconstant modes. It prices this eliminated metric together with the shape inequalities, including the actual horizontal normal curvature. Its discrete primitive and quadrature require their own accuracy checks. This result is a criterion and an elimination formula, without an assertion that a particular return value satisfies all tests.
