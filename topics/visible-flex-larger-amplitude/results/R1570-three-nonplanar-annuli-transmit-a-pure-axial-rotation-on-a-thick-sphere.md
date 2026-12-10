# R1570. Three nonplanar annuli transmit a pure axial rotation to a marked disk on a thick closed sphere

**Status: proved for the whole initial metric and its infinitesimal motion.** The initial surface is a single closed embedded sphere. Its two hard disks have horizontal circular rims of radius one. The zero-strain first field fixes one disk and rotates the other rigidly about the common vertical axis through its center. A prescribed finite rotation of that disk pays the macroscopic material and hard-piece normal inequalities. At an explicit interior flat point this particular first field fails the next necessary Gauss condition. A finite fixed-metric path with the prescribed disk poses would need different leading behavior.

## One annulus that transmits a rigid rotation

Use the Cartesian horizontal coordinates $x=r\cos q$, $y=r\sin q$. Take two radii $0<r_-<r_+$, $r_m=\sqrt{r_-r_+}$, $u=\log(r/r_m)$ and $a=\frac12\log(r_+/r_-)$. Subscripts $u$ denote differentiation in this logarithmic variable. On $[-a,a]$ set
$$
 W(u)=\int_0^u(a^2-v^2)^2\,dv,\qquad
 w(u)=\frac{1}{W_u(u)}\exp\left(-24\int_0^u\frac{W(v)}{W_u(v)}\,dv\right).
\tag{1}
$$
Scaling $W$ by a positive constant only scales $w$ by a constant. The formula also works with any smooth odd $W$ increasing strictly in the interior whose positive derivative has a quadratic zero at either endpoint. There $W$ has opposite nonzero limits. Thus the exponential in (1) decays as $\exp(-c/\operatorname{dist})$ times a power of distance times a smooth bounded positive factor. The repeated derivative estimates from (1) give the zero extension of $w$ smooth and flat at both endpoints. Set
$$
 t(r)=k'(r)=-\frac{r^{-13}w(\log(r/r_m))}
 {\int_{r_-}^{r_+}v^{-13}w(\log(v/r_m))\,dv},\qquad
 k(r)=\int_{r_+}^{r}t(v)\,dv .
$$
Extend $k$ by one on the inner collar and zero on the outer collar. Define
$$
 h=rk(r)\cos q,\quad f=F_0(r)+F(r)\cos2q,\quad
 F=r^4 W,\quad F_0'=-r^3 W_u/2.
\tag{2}
$$
The arbitrary additive constant of $F_0$ is fixed once. Both $F$ and $F_0$ extend smoothly beyond the displayed radii. In either open collar, the extension can be cut off away from the rim so $f$ vanishes outside a slightly wider annulus. Only $h$ is required affine there.

In the orthonormal polar frame the Hessian of $h$ has entries $(2t+rt')\cos q,-t\sin q,t\cos q$. For the mode $F\cos2q$ of $f$ they are $F''\cos2q,-2(F'/r-F/r^2)\sin2q,(F'/r-4F/r^2)\cos2q$. Put $D=F'/r-4F/r^2$, $B=F'/r-F/r^2$. The mixed determinant $\operatorname{cof}(D^2 h):D^2 f$ vanishes exactly when
$$
 tF''+(2t+rt')D+4tB=0,\qquad
 tF_0''+(2t+rt')F_0'/r=4tB .
\tag{3}
$$
Indeed these are the $\cos3q$ and $\cos q$ equations after eliminating the first from the second. Substitution of $F=r^4 W$ in the first gives $(wW_u)_u+24wW=0$, precisely (1). For the second, multiply by $r^2$ to obtain $(r^2tF_0')'=4t(rF'-F)$. The identity $(e^{-8u}wW_u)_u=-8e^{-8u}w(3W+W_u)$ gives (2), including the harmless constant $r_m$ powers. In the two complementary collars $D^2 h=0$, so the mixed determinant remains zero for the entire extension.

At the two boundary circles
$$
 D^2 f(e_q,e_q)=r^2W_u(\cos2q-\tfrac12)=0,\qquad
 D^2 f(e_r,e_q)=-2r^2(3W+W_u)\sin2q .
$$
Here the second entry is nonzero away from four angles. Thus the actual graph has a whole asymptotic circle on each side, with nonzero mixed curvature on open arcs. In the interior $W_u>0$ and the graph is nonplanar on the same annulus where the normal motion changes.

Fix any nonzero $\lambda$ and take the real world $X=(x,y,\lambda f)$. There is a global periodic first field $V=(\lambda P,\lambda Q,h)$ normalized by $P=Q=0$ on the outer collar. To see every period explicitly, first solve
$$
 \nabla\sigma=D^2 f\,(h_y,-h_x)^T .
$$
The obstruction to closedness of the right hand one-form is the mixed determinant in (3), up to sign. The right hand side vanishes on the outer collar, which contains a generator of the annulus. Thus a single-valued primitive $\sigma$ exists there and throughout the annulus, normalized by zero on the outer collar. The two rows in
$$
 d(P,Q)^T=-\nabla f\,dh
 +\sigma\begin{pmatrix}0&1\\-1&0\end{pmatrix}d(x,y)^T
\tag{4}
$$
are closed by the defining equation for $\sigma$. They likewise have zero periods by restriction to the outer collar. Their integrals are single-valued and give exactly $\operatorname{sym}(dX^T dV)=0$. On the inner collar $h=x$; (4) gives $\sigma=-f_y+C$ and $(P,Q)=(-f+Cy+b_1,-Cx+b_2)$. Reflection across $y=0$ fixes $f,h$ and sends the normalized horizontal vector field to itself by uniqueness. Hence $C=b_2=0$. In coordinates with shelf center at height $z_i$ the inner field is the single rigid motion
$$
 -e_y\times(X-z_i e_z)+\lambda b_1 e_x .
\tag{5}
$$
Rotation of the whole local model through a right angle about $e_z$ changes its angular vector to $e_x$ and its constant horizontal offset to the $y$ direction. A subsequent rotation about $e_y$ through a small angle changes that angular vector to $n=(\cos\gamma,0,\sin\gamma)$ (choose the sign of the rotation accordingly). The offset stays along $e_y$. The rotation can be about the shelf center on the $z$ axis.

## A closed surface with three independent rigid motions

Use the quarter-turn integrals $A,Q,C,S$ in [R1565](R1565-a-folded-thick-sphere-and-the-tangent-angle-obstruction-at-two-exact-disks.md), now on a new physical profile. Choose disk radius $R=1.2$, half-height $H=1.7$, round radius $\rho=.50$, neck radius $b=.52$, smoothing constant $\eta=.0005$. The top profile starts at $(R,H)$, turns through two rounded quarters to $(R,H-2A)$, runs horizontally inward to $b+A$, turns once more to $(b,H-3A)$, and descends the vertical neck to zero height. Reflect this baseline and add the two complete disks. The shelf has width $R-b-A>.178$ and the neck half-height exceeds $.194$ because $.5<A<.502$. The proof by ordered normal offsets in R1565 applies verbatim with these actual constants: $b>.499$, $\rho>.499$, $2A>2(.499)$, and $H-3A>.194>0$. The heights of the two inner turns end on the corresponding signed neck endpoints. Thus the baseline has reach at least $.499$. Comparison with the radius-$R$ cylinder of heights $\pm(H-\rho)$ gives
$$
 D\le 2\sqrt{R^2+(H-\rho)^2}+2\rho+2\sqrt2\pi\eta<4.40 .
$$

Place a copy of (1)-(5) inside each of the two shelves, on the same radii, for example $1.045<r<1.175$ with a slightly wider support strictly inside $(b+A,R)$. Rotate each basic graph through the same right angle about the vertical axis. Use the same graph height $\lambda f$ on both shelves, added in the same vertical direction, so their offsets in (5) are identical relative to their own centers. Put a third, separately supported copy in the top disk on radii $1.045<r<1.175$. Rigidly tilt only its active annulus and its adjacent open collars by $\gamma$ as just described. A smooth ambient cutoff of the small rigid displacement can equal that same tilt on a neighborhood of the whole third graph and equal the identity near the unit inner disk and off the original radius-$1.2$ top disk. Such cutoffs also implement each graph displacement, supported in the three disjoint neighborhoods. For sufficiently small fixed nonzero $\gamma,\lambda$ these are embeddings close in $C^2$ to the baseline. The intervening material has its actual displaced position, which can be arbitrary on the rigid sides of each transition.

Each of the three infinitesimal solutions extends over the closed surface: extend its outer rigid field to the entire component on that side and its inner rigid field to the other component. The other two annuli in each such extension move rigidly throughout. An overall change of gauge and sign makes that field zero on the bottom disk; each transition then induces on the top disk its rigid field, up to a sign that can be absorbed in its coefficient. In twist coordinates $(\omega_x,\omega_z,b_y)$ relative to the same fixed spatial origin, the two untilted contributions span $(1,0,c_+)$ and $(1,0,c_-)$ with $|c_+-c_-|=2(H-2A)>1.392$. This follows from (5) and the common offset within the identical graphs. The third contributes $(\cos\gamma,\sin\gamma,c_3)$. Hence these three twists span the whole displayed three-dimensional space. Their linear combination with coordinates $(0,1,0)$ is an exact, single-valued, spatial $C^2$ zero-strain field on the same closed initial material, stationary on the lower hard disk and equal to $e_z\times X$ on the entire upper hard disk. The combination coefficients may grow as $1/|\sin\gamma|$.

One small marker ensures that the closed metric has no nonconstant continuous group of intrinsic isometries. Inside the upper unit disk, at its center, replace its height in a small Cartesian neighborhood by $H+\mu(1-x^2/d_1^2-y^2/d_2^2)^4$ with $0<d_1<d_2<1/4$ and small positive $\mu$. Smoothly cut it off outside a still interior ellipse. Near the center its Gaussian curvature has a strict nondegenerate maximum. Its Hessian eigenvalues there are unequal: putting $A=d_1^{-2},B=d_2^{-2}$, the height Hessian has on the axes the expansions $-8\mu A+72\mu A^2x^2+24\mu AB y^2$ and $-8\mu B+24\mu ABx^2+72\mu B^2y^2$, and the graph curvature denominator adds strictly negative corrections proportional to $\mu^2 A^2$ and $\mu^2 B^2$, respectively. The first fundamental form at the origin is Euclidean. Every intrinsic isometry sufficiently uniformly close to the identity fixes the unique local curvature maximum in a small neighborhood of the center. It is smooth there, preserves the two distinct Hessian eigendirections, and fixes their signs when sufficiently close to the identity, as seen by following one short geodesic on each axis. It therefore fixes a neighborhood. The induced metric is $C^{1,1}$ across the piecewise smooth joins, so geodesics are unique locally; an isometry fixing an open set continues as the identity along overlapping normal neighborhoods. Thus the identity is isolated in the intrinsic isometry group. The group is compact by Arzela--Ascoli on the compact surface, hence finite. The graph modifications are performed on the actual initial body; the first fields are rigid on the marked patch.

By compactness the two-sided normal map on the baseline compact interval $|d|\le .49$ is an embedding and nonsingular. The normal map of a $C^2$-nearby surface is $C^1$-close. Stability of embeddings on a compact domain, and existence of a normal at any nearest point, prove reach at least $.49$ for all sufficiently small fixed perturbations just used. Its actual initial diameter $D_0<4.42$. These strict estimates concern the same complete initial surface with the three nonplanar rings, marker and first field.

## The prescribed large motion of the two hard disks

For $0\le t\le 2$ rotate the upper hard disk about the vertical axis through angle $t$ and hold the lower hard disk fixed. Their metrics are exact throughout and every point on the upper disk has precisely the initial velocity just constructed. Both rims are still horizontal circles of radius one centered at $(0,0,\pm H)$. For the four equally spaced rim marks on each disk, undoing the common axial rotation by $t/2$ exhibits opposite angles $\pm t/2$. The eight marks have centroid zero, and their initial-to-current covariance is diagonal with entries $\cos(t/2)/2,\cos(t/2)/2,H^2$. All are positive. For any orthogonal matrix the trace against this covariance is at most its trace, since every diagonal entry of an orthogonal matrix is at most one. Centering is optimal for the mean squared residual over translations. Thus its least RMS over full $E(3)$ is $2\sin(t/4)$; the identity in the balanced gauge attains the same residual at every mark. The least sup residual on these eight marks is exactly that number. At $t=2$ it exceeds $.958$, greater than $.2D_0$.

The two hard disks stay in the original thin horizontal slabs and remain separated by more than $3.3$. Within each disk the continuously prescribed motion is rigid. Every pair drawn from different disks therefore gives ordered normal-chord ratio at least $3.3/2$. For two points of a single hard disk, the same ratio retains the complete initial lower bound $.49$. An exact closed movie with these disk restrictions would have genuine image change. If every image were congruent to the initial one, each world map would be an ambient rigid motion composed with the initial map and one of its finitely many intrinsic isometries. Its full material distance modulo ambient rigid motions could take only finitely many values. That distance is continuous in time, starts at zero and is positive at the terminal marks, a contradiction.

Only the first derivative on the whole surface is solved. Finite motion on the two hard disks does not prove finite motion of the three intervening graph annuli or of their connecting material. Genuine continuation at one fixed metric, the whole-time normal geometry, and the same-input numerical refinements remain open.

## A flat point excludes integration of the displayed first field

Throughout one active annulus write $S=W_u+3W$. At the left endpoint this is strictly negative, and at $u=0$ it is positive. Take any interior upward zero with $S_u\ge0$ (for example the first arrival at zero starting from a negative value). At an angle with $\cos2q=1/2$ the three Hessian entries of $f$ there are
$$
 f_{;qq}=0,\qquad f_{;rq}=-2r^2S\sin2q=0,\qquad
 f_{;rr}=2r^2S=0 .
$$
The first entry uses the orthonormal polar frame. The last follows by differentiating (2), which gives $F_0''=-r^2(3W_u+W_{uu})/2$ and $F''=r^2(12W+7W_u+W_{uu})$. Thus the real graph $X$ has zero second fundamental form at that material point. In horizontal Cartesian coordinates the Christoffel symbols of its metric vanish there, because they are multiples of the Cartesian Hessian entries of $\lambda f$.

At the same point the ordinary Cartesian Hessian determinant of the vertical velocity is nonzero. The polar entries above and $\cos^2q=3/4$ give
$$
 \det D^2h=\tfrac14t^2(5+3rt'/t).
$$
The interior value of $t$ is nonzero, and at this root the logarithmic derivative of (1) gives
$$
 rt'/t=-13-(W_{uu}+24W)/W_u=-5-W_{uu}/W_u,\qquad
 \det D^2h=-\tfrac14t^2(1+3S_u/W_u)<0.
$$
The same argument applies to the stated family of odd profiles with positive derivative. A rigid ambient change of the coordinates preserves the argument, using the vertical of that graph's own frame.

For every isometric $C^2$ realization of the original metric and every fixed ambient unit vector $e$, the intrinsic Hessian of its height satisfies $\nabla_g^2(e\cdot F)=(e\cdot N_F)\,II_F$. At this point $K_g=0$, so the determinant of this height Hessian is zero at every such realization. Initially the entire Hessian is zero. A differentiable curve into spatial $C^2$ with velocity $V$ would therefore have a singular first height Hessian there: divide the Hessian by the time increment, take its determinant, and pass to the limit. The displayed negative determinant contradicts that condition. More generally, even a sequence of exact embeddings whose normalized spatial $C^2$ difference tends to $V$ is excluded.

On the combined closed sphere the tilted annulus has nonzero coefficient $1/\sin\gamma$ in the pure axial field. The other two fields act there by rigid ambient first motions. The Hessian of any of their scalar height components vanishes at this flat point because the initial $II$ vanishes and those components are affine functions of the initial world position. The determinant test therefore excludes the actual combined axial first field, including addition of an overall rigid infinitesimal motion. It excludes neither a different zero-strain extension with the same boundary velocities nor a merely time-continuous path with no such normalized tangent. The original finite-angle calculations remain applicable only to their specified graph inputs and starts.
