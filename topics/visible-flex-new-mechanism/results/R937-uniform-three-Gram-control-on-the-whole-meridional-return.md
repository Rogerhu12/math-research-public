# R937. A uniform three-Gram bound on the complete R937 meridional return

Use the original eight-angle tensor, the default two unequal signed folds, and the entire zero-control physical meridian $4/5\le t\le 41/50$. The change of coordinates in the terminal collar and the full physical taper outside that collar are those in R937. The rigid rotation through each phase and translation of the material angle leave the target invariant. Throughout this section the relative operator error of the complete spatial Gram matrix is strictly below $0.00752$ for every material angle and every phase.

Write $u=\rho_t$, $v=H_t$, where $\rho$ is the horizontal offset radius and $H$ is the actual prescribed height, with its terminal clipped-septic transition. On the whole return the unoffset radius is nonincreasing with $t$. Indeed $r=.82-.02 f^3 z$, with $f=1-w^3(2-w)$ and $z=1-w(2-w)^{1/3}$ both nonnegative and nonincreasing in $w=(.82-t)/.02$. The derivative of $w(2-w)^{1/3}$ is positive on $[0,1]$. Thus the vertical component of the outward parallel offset is nonnegative, and the height stays at least $1.06$. The terminal modification is a convex combination with $1.175$. The whole return is in the region where the ambient fold is fully active.

In this region its exact physical map is
$$
 X(t,\phi)=(f_0(\rho\cos\phi),\ \rho\sin\phi,\ H+g_0(\rho\cos\phi)).
$$
The two original fold primitives satisfy $f_0'^2+g_0'^2=1$ and $|g_0'|\le b=1/400$, including the side of smaller amplitude $1/640$. Here and below the primitives are the actual integrals of cosine and sine. The finite polynomial evaluators have their usual Taylor and coefficient error and must be distinguished from these exact identities.

Put $a(\phi)=g_0'(\rho\cos\phi)\cos\phi$ and $d(\phi)=g_0'(\rho\cos\phi)\sin\phi$. Direct differentiation gives the three physical entries
$$
 E=u^2+v^2+2uv\,a,\qquad F=-v\rho\,d,\qquad G=\rho^2 .
$$
The fixed eight-angle average of $F$ is exactly zero by reflection $\phi\mapsto-\phi$. Denote the eight-angle average of $a$ by $\bar a$. The R937 target modifies that exact average only by its stated blend with the unbent meridian. Consequently its three entries everywhere on the return are
$$
 E_* = u^2+v^2+2uv\,\chi\bar a,\qquad F_*=0,\qquad G_*=\rho^2,
$$
where $\chi$ lies in $[0,1]$, is zero for $w\le 2/1024$, and is one for $w\ge3/1024$. In particular $E_*\ge(1-b)(u^2+v^2)>0$; meridian regularity here is the R937 return regularity. Write $A=g_*^{-1/2}(g_X-g_*)g_*^{-1/2}$ in these coordinates. Then
$$
 |A_{11}|\le\frac{2b}{1-b},\qquad |A_{12}|\le\frac b{\sqrt{1-b}},\qquad A_{22}=0 .
$$
The symmetric operator norm is at most its maximum absolute row sum, hence is bounded by $3b/(1-b)=3/399<0.00752$. This compares against the actual fixed tensor, not the induced tensor at another sampled phase. Both proper rotations and the prescribed reflection preserve the calculation. The same result holds for any Cartesian candidate which equals this meridian on the return.

The bound supplies a genuinely controlled full section when correcting the rest of the bridge. It exceeds the required $10^{-6}$ accuracy. After a bridge-only solve, spatial columns on the return can be released while preserving the same fixed target and the two original open hard collars. Rolling-ball inequalities and the rigid-motion quotient for the whole moving shell remain separate requirements.

## Correcting the radial derivative on the complete intermediate circle

At the bridge–return interface $t=4/5$ one has $\rho=.925$, $\rho_t=0$ and $H_t=1$. Indeed $f$ and $z$ both vanish linearly at $w=1$, so the raw radius correction proportional to $f^3 z$ vanishes through the third derivative there. The parallel offset has zero radial first derivative and its vertical component has zero first derivative there. The height derivative comes from $.01 f_t=1$. Thus the fixed metric has the three entries $1,0,\rho^2$ on this circle, while the original physical radial tangent is $e_z$. At $\phi=\pi/4$ the positive fold is on its plateau ($.925/\sqrt{2}>.53$). The absolute normalized cross entry of the uncorrected surface is $\sin(1/400)/\sqrt{2}>.0017$. A pair of shape bases clamped independently to both sides of this one interior circle cannot remove that fixed defect.

Write $T=X_\phi/\rho$ for its actual unit angular tangent and $\nu=e_z\cdot T$. Replace the radial tangent by
$$
 V=(e_z-\nu T)/\sqrt{1-\nu^2}.
$$
The denominator is positive since $|\nu|\le 1/400$. This makes all three entries exactly equal to the fixed tensor on the entire intermediate circle. To realize the prescribed first derivative in space, add
$$
 (t-t_0)\left(1-[(t-t_0)/h_\pm]^2\right)_+^3(V(\phi)-e_z),\qquad t_0=4/5 ,
$$
with independent left and right widths strictly inside the free material. Here the power is used for $|t-t_0|<h_\pm$, and the added vector is zero outside. It gives a $C^2$ field, including the $t_0$ interface where the two second radial derivatives vanish, the two outer support edges, and every angular fold transition. The circle's position, angular tangent and angular second derivative are unchanged. The mixed derivative is the derivative of $V$ and the pure second radial derivative is unchanged. This is an actual change of the embedded map, not a rotation of a recorded tangent row. It leaves both open hard collars intact. It does not assert the Gram bound of the unmodified return on the part where the new field has support. A chart with support crossing the intermediate circle allows subsequent full physical steps to change its traces and test them again.
