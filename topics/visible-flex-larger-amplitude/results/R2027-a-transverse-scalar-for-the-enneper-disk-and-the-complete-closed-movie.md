# R2027. A transverse scalar on the whole Enneper crown, both parallel disks, and its closed continuation

**Status.** Proved. The following fixed nonlinear projection covers the radius-$6/5$ Enneper disk in one chart, as well as each parallel disk at signed distance up to $.48$. The bare Euclidean vertical projection is singular inside this disk. A spatial potential agreeing with the explicit quadratic one near the hard patch can be chosen transverse on the whole closed movie of R2011. On any propagated strip where transversality holds, a single scalar Gauss defect suffices for exact metric development. No root of the global complementary-region equation is asserted.

### One chart for both offset signs

Write $P(p+ib)=(x,y,z)$ as in [R1999](R1999-opposite-tangent-balls-on-the-entire-moving-enneper-disk.md), $S=p^2+b^2$, and orient by $N=(2p,2b,S-1)/(1+S)$. Set
$$
 \Phi_0=(x^2-y^2-z)/2,\quad X=\nabla\Phi_0=(x,-y,-1/2),\quad
 (U,V)=(x e^{2z},-y e^{-2z}).
$$
The function pair $(U,V)$ is constant along $X$ and $(U,V,z)$ are global smooth Euclidean-space coordinates. For $|\ell|\le .48$, write $P_\ell=P+\ell N$. At the hard point with polar angle $q$, $N\cdot X(P)=[2S(1-(S/3)\cos4q)+(1-S)/2]/(1+S)$, and the offset adds $\ell(N_x^2-N_y^2)$. Therefore
$$
 N\cdot X(P_\ell)\ \ge\
 \frac{1/2+.08S+(5/6)S^2-(2/3)S^3}{(1+S)^2}>.039 .
$$
Indeed $S\le1.44$, so the numerator is at least $1/2-(2(1.44)/3-5/6)1.44^2>.237$. These parallel immersions remain regular because $|\ell|\max_i|k_i|\le.96$. The projection to $(U,V)$ is therefore a local diffeomorphism on each disk.

On its boundary set $s=p^2$, $t=b^2$, $S=s+t=1.44$ and $j=2\ell/(1+S)$. With $A=1-s/3+t+j$, $B=1+s-t/3-j$, the projected point is $(pAe^{2z_\ell},bBe^{-2z_\ell})$. Both $A,B$ are positive. Differentiation around the rim gives
$$
 \det((U,V),(U,V)_q)=SAB+8st\,[2AB-(A+B)/3].
$$
Here $A+B=2.96$ and $AB=1.48^2-[2(s-t)/3-j]^2$. When $|s-t|\le1.3$, $AB>.59$ and both terms are nonnegative, the first strictly positive. Otherwise $AB>.35$ and $st<.096$, so the expression exceeds $1.44(.35)-8(.096)(2.96/3-.70)>0$. Each quadrant maps to itself. The boundary polar angle consequently winds strictly once and the rim is a simple Jordan curve. Degree on its inside and outside and the constant local orientation imply exactly one preimage inside and none outside. No interior point can map to the rim, by openness. All offset disks are single-valued smooth graphs. Along any connected range of offsets on which the same projected point stays in their interiors, their heights satisfy
$$
 \frac{\partial z_\ell}{\partial\ell}=-\frac{1}{2N\cdot X(P_\ell)}<0 .
$$
This follows by dotting the physical fixed-projection derivative, which is $-2X\,\partial_\ell z_\ell$, with $N$. All inequalities persist for sufficiently small enlargements and spatial $C^2$ perturbations. In particular they hold for the small true nonanalytic crown from R1995 in the pose with original spatial disk $P(D)$.

There is also an exact one-dimensional obstacle test in these coordinates. On a fixed fiber $h(z)=(Ue^{-2z},-Ve^{2z},z)$ and a radius-$r$ ball with center $C$, $d^2=|h(z)-C|^2$ satisfies $(d^2)''=2+16|h_{\mathrm{horizontal}}|^2-8 h_{\mathrm{horizontal}}\cdot C_{\mathrm{horizontal}}$. Between any two ball points the three coordinates are monotone, so $d^2\le2r^2$ by bounding each squared coordinate difference by the sum at the two endpoints. Thus $(d^2)''\ge2-4r^2>0$ there for $r<1/\sqrt2$. The intersection of each individual hard ball with a fiber is an interval. Ordering intervals from different balls is a separate global requirement.

### Exact development for a prescribed potential

Let a fixed $C^3$ spatial potential $\Phi$ have gradient $X$, and prescribe $\phi$ on a material chart with smooth first form $g$. Coordinates of a lifted frame consist of $F$, two independent spatial vectors $E_i$ with $E_i\cdot E_j=g_{ij}$ and the chosen unit normal $N$. Constrain $\Phi(F)=\phi$, $X(F)\cdot E_i=\partial_i\phi$ and require $p=X(F)\cdot N\ne0$. The value constraint and the two differential constraints have independent vertical differentials: translations change the value and the differential of the two directional constraints with respect to infinitesimal rotations has rank two. Define
$$
 b_{ij}=\big[(\operatorname{Hess}_g\phi)_{ij}
       -(\operatorname{Hess}_{\mathbb R^3}\Phi)_F(E_i,E_j)\big]/p.
$$
Define the two horizontal lifts by the usual Gauss--Weingarten equations with $\partial_i F=E_i$ and $\partial_iE_j=\Gamma^k_{ij}E_k+b_{ij}N$. The normal derivative is determined by orthogonality. These lifts preserve all the constraints by direct differentiation. Their vertical commutator has zero position component by zero torsion. At a fixed position the remaining vertical motion is a frame rotation with angular velocity $\Omega$. Preservation of the two differential constraints forces $X\cdot(\Omega\times E_i)=0$. Thus $X\times\Omega$ is normal and is perpendicular to $X$. Since $p\ne0$ it vanishes. The normal component of $\Omega$ is, up to orientation, $\sqrt{\det g}\,(K_g-\det(g^{-1}b))$ by the tangential Gauss identity. In particular the full curvature vector has magnitude $\sqrt{\det g}\,|K_g-\det(g^{-1}b)|\,|X|/|p|$.

Start with a genuinely compatible initial curve and frame and integrate the first lift along one family of material coordinate lines. If the scalar Gauss defect vanishes along the resulting states, the discrepancy between the actual transverse derivative and the second lift obeys a homogeneous linear variational ODE with zero initial value. It vanishes throughout. This proves all three metric equations, the position and frame equations, and Codazzi compatibility on the strip. Closed noncontractible paths and interfaces between developments still require matching. In particular pointwise vanishing on unrelated local solutions does not supply global returns.

### A fixed extension of the potential to the closed geometry

The quadratic gradient itself has zero divergence, so its positive transversality cannot persist over a complete closed surface. Use the smooth unmarked reference surface from [R2011](R2011-a-closed-separator-for-the-moving-enneper-crown-and-all-its-hard-balls.md). Its outward normal agrees with $N$ on the prescribed disk: the inner centers are $P-.48N$. On a slightly larger genuine patch $\nabla\Phi_0\cdot N$ stays positive. In a tube of the whole smooth reference take the outward signed distance $d$ and a cutoff $\eta$ supported over that larger open patch and equal to one over the tested hard disk and small collar. Pull $\eta$ back by nearest projection, making its normal derivative zero on the reference. The smooth fixed potential $\Phi=\eta\Phi_0+(1-\eta)d$ then has positive normal derivative on the whole reference, with a uniform margin. It can be smoothly extended away from a smaller tube. The stationary marks and the positive-amplitude perturbations in R2011 and R2015 may be taken arbitrarily small in $C^1$; material re-registration does not change transversality. This same potential covers all their actual phases. Integral curves of its gradient intersect any one such closed surface at most once, since every intersection is a transverse outward crossing of its bounded side. The open problem is to produce on the free complementary region a compatible choice of scalar and material metric with the required closing frame and quantitative reach.

### A material-dependent transverse direction for computation

There is a version requiring neither an ambient signed distance nor a nearest-point inversion. Prescribe a reference map $Y(x)$, a smooth spatial unit vector field $W(x)$ on the **material** surface and one scalar $h=W\cdot(F-Y)$. In the following identity semicolons mean covariant differentiation for the target $g$, componentwise on the three ambient coordinates. On the lift with $p=W\cdot N\ne0$ use
$$
 b_{ij}=\frac{h_{;ij}-W_{;ij}\cdot(F-Y)
   -W_i\cdot(E_j-Y_j)-W_j\cdot(E_i-Y_i)+W\cdot Y_{;ij}}{p}.
$$
Indeed twice differentiating the defining scalar and substituting $F_{;ij}=b_{ij}N$ gives this formula. The formal lifts preserve the value and both first-derivative constraints. Their commutator has zero position component and no base displacement; thus $W_i$, $Y_i$ and their products with $F-Y$ make no contribution to its action on the two first-derivative constraints. As above, its frame angular velocity is parallel to $W$, with normal component given by the scalar Gauss defect. This proves the same exact development criterion for material-dependent directions.

At a given smooth reference immersion choose $W$ uniformly close to the reference unit normal. Then $p$ has a uniform positive lower bound near that reference, regardless of vertical tangencies or overlapping projected images. The field $W$ need not itself be the normal of a surface. For the classical lifted-bracket argument use smooth reference data. Smooth approximation in $C^2$ permits choosing smooth auxiliary $Y$ even near a merely $C^2$ target; no convergence theorem for roots of the scalar equation follows from this approximation. The algebraic expression for $b$ uses only second derivatives of the supplied data.

For a strip developed in direction one, write $D=\partial_2F-E_2$. The transverse error has three independent fiber components: $W\cdot D=0$, and the two differentiated constraints determine the two rotation components perpendicular to $W$ from $D$ when $p\ne0$. Its remaining rotation component is about $W$. The variational equation of the first lift is a linear forced system for this error with zero compatible initial value. Its forcing is the bracket just computed. In particular the actual Gram discrepancies are exactly $0$, $E_1\cdot D$ and $2E_2\cdot D+|D|^2$ in the $11,12,22$ entries. A quantitative error claim needs bounds on the actual variational propagation as well as the scalar defect.

On the constrained bundle the denominator may be checked from positions before recovering an angle. For unit $W$, set $c_i=h_i+W\cdot Y_i-W_i\cdot(F-Y)$. Then $p^2=1-g^{ij}c_i c_j$. If $W$ is the reference normal, $\|dh\|_g+\|dW\|_g|F-Y|<1$ gives a directly computable lower bound for $|p|$, with its sign fixed by continuity.

For direct error integration in a Fermi chart $g=ds^2+H^2dq^2$, write $E_s=T,E_q=HB$, $a=b_{ss},m=b_{sq}/H,c=b_{qq}/H^2$. Define the spatial rotation discrepancy by $\partial_q e=(\omega_q+\Omega)\times e$ for each member of $(T,B,N)$, where $\omega_q=HcT-HmB+H_sN$. With $D=F_q-HB$ the exact forced system is
$$
 D_s=\Omega\times T,\qquad
 \Omega_s=(\delta b_{sq}/H)T-\delta b_{ss}B+
 H(K_g-ac+m^2)W/p,
$$
$$
 \delta b_{ij}
 =-\big[W_{;ij}\cdot D+W_i\cdot(\Omega\times E_j)
 +W_j\cdot(\Omega\times E_i)+ b_{ij}W\cdot(\Omega\times N)\big]/p .
$$
The second identity differentiates the algebraic expression for $b$ in the fiber. In the compatibility of $\omega_s=mT-aB$ with $\omega_q+\Omega$, the frame variation $\Omega\times\omega_s$ cancels $\omega_s\times\Omega$. The normal component of the remaining source is $-H(ac-m^2)-H_{ss}$; the bracket argument gives its full direction. Thus a computed fundamental matrix for this explicit linear system gives the actual projected Gram error without numerically differentiating $F$ transversely.

For a disk complement with a free opposite pole no separately prescribed pole pose is needed. Suppose the true periodic starting frame is on the boundary rim, the smooth material data extend in Cartesian coordinates across the missing pole with $g$ positive definite there, the integrated values stay bounded, $p$ is bounded away from zero and the scalar defect vanishes throughout the punctured disk. Transverse compatibility gives an isometric map there. In the regular coordinate chart $dF$ is bounded by $g$, hence $F$ has a unique continuous extension. The algebraic formula bounds $b_{ij}$ in those coordinates, and Gauss--Weingarten then bounds $F_{ij}$. Each first derivative has a unique Lipschitz extension to the pole: paths avoiding the puncture can approximate the straight segment in length. Its rank is two by $g$. Consequently the expression for $b$ is continuous there, as are all $F_{ij}$, and $F$ extends $C^2$. The argument leaves its spatial pole position free; quantitative embedding and reach still need verification on the developed image.
