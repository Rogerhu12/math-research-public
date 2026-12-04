# A fourfold space waist has an exact flat material strip, inclined mirror ends and a genuine moving helical mark

A horizontal marking cylinder fixes both exit heights and both meridian directions. The following closed waist frees them and retains a genuine rigid-action region for a finite material sweep. Its own normal tube is explicit. A connecting annulus to either previously constructed polar disk still requires a separate proof.

## The space curve and its normal offsets

Fix $0<|c|\le .5$, $g=\sqrt{1-2c^2}$, $\mu=\sqrt{1-c^2}$, $b=(-c,c,g)$, and $\Omega>0$. Put $\gamma=\arccos[-c^2/(1-c^2)]$ and $l_0=\gamma/\Omega$. On the first quadrant let the unit tangent be $T(l)=\operatorname{Rot}_b(\Omega l)e_y$, for $0\le l\le l_0$. Its endpoint is $-e_x$. The open arc is a circular helix with curvature $\Omega\mu$, torsion $\Omega c$, principal normal $N=(b\times T)/\mu$ and binormal $B=(b-cT)/\mu$. Direct integration gives
$$
 A=(g+c^2\gamma)/\Omega,\qquad z_*={c(2-g\gamma)\over2\Omega},\qquad
 \Gamma(0)=(A,0,z_*),\quad \Gamma(l_0)=(0,A,-z_*).
$$
Extend by $S(x,y,z)=(-y,x,-z)$ with $\Gamma(l+l_0)=S\Gamma(l)$. The four arcs form a $C^2$ closed curve: both $T$ and $T'=\Omega b\times T$ have the prescribed values at the two ends. The reflection across the $xz$ plane acts by $l\mapsto-l$. To see this, $G(x,y,z)=(y,x,-z)$ reverses $b$, giving $-GT(l)=T(l_0-l)$; compare positions at the ends and apply $S^{-1}$. The other vertical reflection follows by conjugation. On the first arc the binormals at the two ends respectively have $(R,z)$ components $(-c,g)/\mu$ and $(c,g)/\mu$. A bridge arriving at this waist from the upper disk has the opposite transverse tangents. Changing the sign of $c$ interchanges which mirror approaches the waist from below its mean height.

Choose any fixed $r_1<\mu/\Omega$. For the signed displacement $\Gamma_v=\Gamma+vN$, $|v|\le r_1$, write $m=1-v\Omega/\mu>0$. Then
$$
 T_v=\Gamma_v'=cb+m(T-cb),\qquad
 T_y-T_x=2c^2+g^2\cos(\Omega l)+g\sin(\Omega l)\ge1 .
$$
The last expression is symmetric about the midpoint of its interval and has its minimum at the endpoints. Thus $T_v\cdot(-1,1,0)>0$. On each open quadrant the planar determinant of the horizontal components is
$$
 [T_{v,h},T'_{v,h}]
   =m\Omega\{g[c^2+m(1-c^2)]-cT_z\}>0 .
$$
Here $cT_z=c^2[g(1-\cos(\Omega l))-\sin(\Omega l)]\le0$, since $\tan(\gamma/2)=1/g$. The projected endpoints have positive axis radius $(mg+c^2\gamma)/\Omega$. Its initial $y$ velocity is positive and its final $x$ velocity negative. The velocity angle lies in an open half-circle and increases. Consequently the minimum of each coordinate on the arc is achieved at an endpoint, both coordinates are positive in its interior, and its strict diagonal progression makes the projected arc simple. Its reflected copies are disjoint away from their common endpoints. The projected closed offset curve is therefore simple. The determinant controlling variation of $v$ is
$$
 [T_{v,h},N_h]=B_z-v\Omega g\ge {g\over\mu}-r_1\Omega g>0.
$$

Let $\tilde\Gamma$ be the periodic convolution of $\Gamma$ with a nonnegative, even, smooth kernel supported in $[-d,d]$, followed by reparametrization by arclength $\alpha$. Take $d>0$ sufficiently small. This preserves both reflections and the $S$ action. For each signed offset the derivative of the smoothed principal normal is affine in $\tilde\Gamma'''$ with coefficients smooth in the first two derivatives, on the compact set of nonzero speed and curvature. The raw third derivative is bounded, with one-sided limits. Thus, uniformly for all $|v|\le r_1$, the horizontal offset velocity is within $o(1)$ of the local kernel average of the original one-sided velocities. The strict diagonal progression and the transversality at the axes persist. Away from each axis positivity of the two projected coordinates follows by compactness; near the axis it follows from transversality. The smoothed offset projection is simple in each quadrant and as a closed curve. The determinant $[T_{v,h},\tilde N_h]$ remains uniformly positive by the same estimate. The projected simple curves for different $v$ are strictly nested: each has a strictly directed transverse deformation, hence its sufficiently nearby successors lie on a fixed single side. A finite subdivision in $v$ and transitivity of containment separate any two levels. Consequently the central three-dimensional normal lines $\tilde\Gamma(\alpha)+v\tilde N(\alpha)$ are globally injective over the full closed signed interval.

## A true strip in registered arclength

Use Frenet quantities of the smoothed curve and write $\beta=\tau/\kappa$. Let $P$ be its total arclength divided by $2\pi$. For a true transverse distance $s$, solve $Pu=\alpha+s\beta(\alpha)$ on the circle. At a sufficiently small fixed positive width this is a smooth degree-one diffeomorphism. Set
$$
 X(s,u)=\tilde\Gamma(\alpha)+s[B(\alpha)+\beta(\alpha)T(\alpha)] .
$$
Since $(B+\beta T)'=\beta' T$, its exact derivatives are $X_s=B$ and $X_u=PT$. Thus its full first form is $ds^2+P^2du^2$. Its full second position derivatives are
$$
 X_{ss}={\beta\tau\over1+s\beta'}N,\qquad
 X_{su}={-P\tau\over1+s\beta'}N,\qquad
 X_{uu}={P^2\kappa\over1+s\beta'}N.
$$
The normal $-N$ points horizontally outward at the $x$ and $y$ marks. Since $S$ reverses space orientation, it reverses the transported binormal and the sign of torsion. The actual strip satisfies $X(-s,u+\pi/2)=SX(s,u)$. Reflection symmetry makes the torsion zero exactly on the mirror axes, giving straight transverse rulings there.

This strip admits the entire signed $r_1$ tube after a possible decrease of $d$ and of its half-width. Indeed the unsmoothed arcs have $\kappa(1+\beta^2)=\Omega/\mu$. Under smoothing, $\kappa$ and the Frenet frame converge uniformly while the determinant expression for torsion is linear in the bounded third derivative up to coefficients converging uniformly. In particular $\sup\kappa(1+\beta^2)\le\Omega/\mu+o(1)$, including the switches of the torsion sign. In the $(\alpha,s,v)$ chart, the signed Jacobian at $s=0$ has absolute value $1-v\kappa(1+\beta^2)>0$. The central normal lines are globally injective by the projected nesting above. Compactness and the inverse function theorem give injectivity also for all $|s|\le s_0$ with one $s_0>0$: a sequence of collisions with both transverse coordinates tending to zero would have coincident limiting center-line normal labels and then violate local injectivity. Choose an intermediate $r_1$ strictly beyond the desired tube radius if a strict buffer is required. This calculation concerns the waist strip and its normals, including those between different quadrants.

## Actual change of image after rigid normalization

On $d<l<l_0-d$ convolution changes the circular component of the helix by the constant factor $\int\omega_d(a)\cos(\Omega a)\,da$, and leaves its linear axial component unchanged. There is a true open helical arc of constant speed. The ruled strip over a smaller such arc is an open circular cylinder with a nonzero-pitch screw motion acting as a material angular translation: $B+\beta T$ is a constant multiple of its screw axis and $\beta$ is constant. For any fixed $\sigma<\pi/2$, take the smoothing width and the transverse half-width sufficiently small to leave room for $\sigma$ plus the support of one fixed mark. A small smooth inward dent of positive removed volume can move rigidly throughout this arc. The two-jet and metric gluing along the patch boundary are literal, as in the [circular belt construction](R938-a-rounded-square-cylindrical-belt-supplies-a-real-moving-window-for-the-moderate-smyth-poles.md). The existence of a complete carrier with room for the dent, an adequate diameter, and a common refined rotational metric on its free part remains a separate condition.

Let the unmarked solid have volume $V$ and centroid $o$, and let the dent have constant removed volume $v$. Its centroid follows the same screw motion. The squared distance of this moving centroid from $o$ is of the form
$$
 A_0+A_1\cos(kt)+A_2\sin(kt)+(a_0+a_1t)^2,\qquad a_1\ne0 .
$$
It cannot be constant on any nonempty time interval. The central second volume moment of the dented solid contains this quantity with coefficient $-Vv/(V-v)$, all other terms fixed. Thus at least two actual boundary images are noncongruent, independently of the position of the unmarked centroid. Taking the endpoint interval if needed gives a positive image displacement. At the fixed sweep $\sigma=1.55$ the already certified polar-material separation is $>.88586464$; if it is essential to compare exactly the two physical *end* images, choose the initial position of the small mark within its open margin to avoid a zero of the endpoint difference. In an open family of initial screw positions that difference is a nonconstant affine term plus periodic terms, with nonzero affine slope. A sufficiently small fixed inward dent keeps the entire uniform reach and diameter margins of any completed carrier which supplies them.
