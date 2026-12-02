# R938. An area-preserving anisotropic flare with a global normal tube

**Proved.** A closed $C^2$ family starting at the exact [released-cap initial embedding](R938-released-three-dimensional-caps-with-the-original-pole-to-seam-distance-and-area-form.md) retains its material area form, the entire belt metric, both endpoint amplitude inequalities, and reach at least $.235$ at all times. In the terminal upper cap the actual axial point is less than $.888$ above its marked belt seam. Its central transverse section goes beyond the belt half-width by at least $.265$ and returns. The terminal long-axis support of the flare at its far end is exactly that of the original terminal oval. The original pole can mark the actual axial point throughout. At the terminal shape the marked axial point reaches a minor-axis seam point in less than $1.461$, below the original $J>1.60$. The terminal cap inradius as a maximum over other points and the common metric remain unresolved.

Write $R=.235,\ r=.24,\ \alpha=r-R=.005,\ d=.0005,\ t_0=.0005,\ h=.01,\ m=1-R=.765,\ b_e=.035$. Use the ovals $K_s$, the core footprints $P_s=K_s\ominus RB_2$, the same regularization $f$, and the same cap area $A$ excluding the common straight length $d$ as in the linked construction. In particular $6.90<A<7.00$, and the initial diameter satisfies $D<2.28$.

## The transverse footprint and an actual smooth height profile

Let $c=2\pi(1-r)/|\partial E|$ be the source's ellipse coefficient. We use $1.188<c<1.195$. For the stronger lower bound, split the first-quadrant perimeter integral at $\theta=b_e$. On the first part its integrand is at most $\sin\theta+b_e$. On the second part it is at most $\sin\theta+b_e^2/(2\sin\theta)$. The quarter perimeter is therefore at most $1+b_e^2(1+\tfrac12\log\cot(b_e/2))<1.0038$.

The normal-angle supports of the terminal auxiliary core's starting and widened equators are
$$
h_0(\phi)=\alpha+h_E(\phi),\qquad
h_E=c\sqrt{\cos^2\phi+b_e^2\sin^2\phi},\qquad
v=c b_e+.265,
$$
$$
h_1(\phi)=\alpha+\big[h_E(\phi)^{1024}+(v\sin\phi)^{1024}\big]^{1/1024}.
$$
The homogeneous extension of the second term is sublinear by the triangle inequality in $\ell^{1024}$ applied to two nonnegative seminorms. It is smooth away from the origin. Its angular curvature radius is nonnegative, and adding $\alpha$ makes the full radius strictly positive. Put $\Delta=h_1-h_0$. The $\ell^{1024}$ norm lies between the maximum and $2^{1/1024}$ times the maximum. Since $h_E\ge cb_e|\sin\phi|$, this gives $0\le\Delta<.266$. At the minor normal $\Delta\ge .265$. At the long-axis normal $\Delta=0$.

We specify the profile so the angular interpolation has a verified two-sided normal tube. Let $\psi(x)=e^{-1/x}$ for $x>0$ and zero otherwise, and $\sigma(x)=\psi(x)/(\psi(x)+\psi(1-x))$. Set
$$
u(z)=\sigma(z/.0005)[1-\sigma((z-.479)/.001)],\qquad
P(z)=\tan\big(2\int_0^z u(w)\,dw\big),
$$
$$
p(z)=P(z)[1-\sigma((z-.480)/.001)],\qquad L=.481,\qquad
B_*=\int_0^L p(z)\,dz,\qquad U(z)=B_*^{-1}\int_0^z p(w)\,dw.
$$
Extend the primitives by constant values where the integrands vanish. Then $p\ge0$, $p<\tan(.96)<1.45$, and $p'\le2(1+p^2)$ during growth. It decreases only after $P$ has stopped growing. The lower bound
$$
B_*\ge\int_{.0005}^{.479}\tan(2(z-.0005))\,dz
=-\tfrac12\log\cos(.957)>.27
$$
gives $\Delta/B_*<1$. For $0\le\mu\le1$ use the auxiliary ring support at height $z$ given by
$$
H(\phi,z)=h_0(\phi)+\mu\Delta(\phi)U(z),\qquad 0\le z\le L .
$$
Each horizontal section is strictly convex, as its support is a convex combination of $h_0,h_1$. The two end slopes and all higher transverse derivatives vanish. Its upper footprint has support $h_\mu=h_0+\mu\Delta$.

## Physical surface and all signed offsets

For $n=(\cos\phi,\sin\phi)$ the auxiliary surface is $(Hn+H_\phi n',z)$. Its unit outward normal is $(n,-H_z)q$ with $q=(1+H_z^2)^{-1/2}$. The actual ring is its outward $R$-parallel. A signed offset of the physical ring at distance $a\in(-R,R)$ is the auxiliary parallel at $T=R+a\in(0,2R)$. Its height is $Z=z-T H_zq$, and let $C=Z_z=1-T H_{zz}q^3$. Writing $\lambda=\mu\Delta/B_*$, the meridian quantity is
$$
H_{zz}q^3=\frac{\lambda p'}{(1+\lambda^2p^2)^{3/2}}\le2 .
$$
Indeed for $p\le1/\sqrt 2$ the maximum of $\lambda(1+p^2)/(1+\lambda^2p^2)^{3/2}$ on $[0,1]$ occurs at $1$ and is at most one. Above that threshold it is $2(p+1/p)/(3\sqrt3)\le1$ for $p\le1.45$. Negative $p'$ already meets the required one-sided bound. Therefore $C\ge1-4R=.06>0$. The map $z\mapsto Z$ takes the full slab onto itself.

At fixed $Z$ the horizontal support is $\bar H=H+Tq$. Differentiation at fixed $Z$ gives
$$
\bar H_\phi=H_\phi,\qquad
\bar H+\bar H_{\phi\phi}=\rho+Tq+\frac{Tq^3 H_{z\phi}^2}{C}>0,\qquad
\partial_T\bar H\big|_Z=1/q>0,\qquad \rho=H+H_{\phi\phi}.
$$
For the first identity use $z_\phi=Tq^3H_{z\phi}/C$. The horizontal position of the true spatial parallel is precisely $\bar Hn+\bar H_\phi n'$. Thus each such signed parallel is embedded and different $T$ give strictly nested sections at every fixed height.

At the upper end attach the upper half of the deep core formed with footprint $h_\mu$ and height $t_0$, translated to the far equator, followed by the same outward $R$-parallel as on the ring. Its signed offsets are the upper halves of the corresponding convex parallels at $T$. The straight collar below the flare has support $h_0+T$. All adjoining parts have the same signed equator and matching two-jets, using flatness of the prescribed level function at zero. Reflection supplies the lower cap. The distinct slabs and their shared end sections exclude all other intersections, exactly as in the released-cap normal-footpoint proof. The closed physical surface has reach at least $R$. At $\mu=1$ its actual equatorial transverse support first reaches $h_1(\pi/2)+R$ on proceeding from the axial point to the belt and then falls to $h_0(\pi/2)+R$. This is a reverse transverse variation of at least $.265$ on a real section of the surface. The long-axis supports agree.

## Exact ring area and numerical margins

For any such support with both end slopes zero, the area of the auxiliary $T$-parallel ring is
$$
\mathcal A_{\rm ring}(T)=\int_0^L\int_0^{2\pi}
\left[\rho\sqrt{1+H_z^2}+T(1+H_z\arctan H_z)\right]\,d\phi\,dz .
$$
Indeed the area at a fixed-height slice is $(\bar H+\bar H_{\phi\phi})\sqrt{1+\bar H_Z^2}\,d\phi\,dZ$, with $\bar H_Z=H_z$. Change $dZ=C\,dz$. The quadratic term integrates to zero since $H_{zz}q^3=\partial_z(H_zq)$. For the linear term, integrate $-\rho\,\partial_z\arctan H_z$ by parts in $z$ and use $\rho_z=(1+\partial_\phi^2)H_z$. Periodic integration by parts cancels the term $q^2 H_{z\phi}^2$.

Write $P^{\rm wide}$ for the $h_1$ body and $P^{\rm base}=P_1$ for the $h_0$ body, using $\operatorname{per}$ for perimeter. For the planar diamond $G$ with half-axes $c,v$ one has
$$
\alpha B_2+G\subset P^{\rm wide}\subset\alpha B_2+kG,\qquad
k=2^{1/1024}\sqrt{1+(cb_e/v)^2}<1.011 .
$$
For the left inclusion use the two long tips of the ellipse and the two transverse tips. For the right inclusion the ellipse of semiaxes $c,cb_e$ is inside $\sqrt{1+(cb_e/v)^2}G$ by Cauchy--Schwarz for the diamond gauge $|x|/c+|y|/v$; then apply the upper bound for the maximum of the two supports. From $|G|=2cv$, $\operatorname{per}G=4\sqrt{c^2+v^2}$, planar parallel formulas and the above bounds on $c$, we obtain
$$
.75<|P^{\rm wide}|<.777,\quad
4.93<\operatorname{per}P^{\rm wide}<5.024,\quad
|P^{\rm base}|>.178,\quad \operatorname{per}P^{\rm base}=2\pi m .
$$
In the last area bound use $|P^{\rm base}|=\pi c^2b_e+\alpha c|\partial E|+\pi\alpha^2$.

Every intermediate footprint lies between these two. Since $H_z\ge0$, bound $\sqrt{1+H_z^2}\le1+H_z$ and $\arctan H_z\le\pi/2$. The planar area formula $\partial_z|P_z|=\int\rho H_z\,d\phi$ and $\operatorname{per}P_z=\int H\,d\phi$ yield
$$
2\pi L\le\mathcal A_{\rm ring}(R)
\le L(5.024+2\pi R)+(.777-.178)+(\pi R/2)(5.024-2\pi m)<3.82 .
$$
For a footprint $P$ the deep cap of vanishing core height has area $S(P,0)=|P|+(\pi R/2)\operatorname{per}P+2\pi R^2$. The core at positive height $t_0$ contains its equatorial disk and lies inside the vertical cylinder $P\times[-t_0,t_0]$. Monotonicity of convex surface area after taking the parallel gives $S(P,0)\le S(P,t_0)\le S(P,0)+t_0(\operatorname{per}P+2\pi R)$. Therefore $S(P_\mu,t_0)<2.986$ for all $\mu$ and $S(P^{\rm wide},t_0)>2.91$.

Insert the additional actual straight length
$$
E_\mu=\big[A-S(P_\mu,t_0)-\mathcal A_{\rm ring}(R)\big]/(2\pi)>0
$$
between the common straight collar and the ring. The upper-cap total area now equals its original total exactly. The terminal axial point has height above the belt seam bounded by
$$
d+E_1+L+t_0+R\le .236+(7.00-2.91)/(2\pi)<.888 .
$$

## Connecting to the original surface with its original material area form

1. Keep the circular belt and initial deep cap. Damp the original ring offset $b_l$ to $\tau b_l$, with $\tau$ decreasing from one to zero, and include an additional straight length $[I(l)-I_\tau(l)]/(2\pi)$, where $I_\tau(l)=2\pi\int_0^l(1+\tau b_l)\sqrt{1+\tau^2 b_l'^2}\,dz$. This length is nonnegative. The original signed-parallel proof applies since the bound on $|b_l''|$ only decreases. This stage begins with the exact original embedding and ends with a straight bridge.
2. Move the belt through the source's ovals, retain the shallow rounded deep cores of footprints $P_s$ and heights $t_0$, and give the straight bridge length $[A-S(P_s,t_0)]/(2\pi)$ in addition to $d$. These lengths are positive by the rounded-cylinder upper bound, $\operatorname{per}P_s=2\pi m$ and $|P_s|\le\pi m^2$. The start agrees with the preceding straight bridge. The convex cap parallels and straight slabs give the same global tube.
3. At the terminal oval use the physical ring above for $\mu$ from zero to one, with the straight extension $E_\mu$. At $\mu=0$ the ring is an ordinary straight slab of length $L$, so the two descriptions give exactly the same shape. The bound $3.82+2.986<6.81<A$ holds along the whole stage. Both caps are reflected copies, and the marked belt is untouched.

Fixed material charts can be chosen smoothly on each stage. For instance retain a fixed open part of the positive common collar and absorb any extension in the rest of that collar, using its positive physical width. At a straight-bridge transition, changing the latitude labels within the straight interval is an increasing interval diffeomorphism fixing the endpoints; choose compatible labels or interpolate them within the same straight bridge. A smooth increasing reparametrization stationary at the stage joins yields a $C^2$-continuous closed family. The surface densities agree near each belt seam, and each cap has its prescribed total area. Apply the relative area-form transport of the released-cap result to match the original material area form everywhere. A smooth interior Hamiltonian adjustment fixing the belt collar can carry the original pole label through the actual axial points. The marking is initially the identity and changes no physical image.

The original diameter and the unaltered belt witnesses give $\delta_{\rm mat}\ge1-r-.035c>.718>.3D$ and $\delta_{\rm E}\ge r+c-D/2>0$. Also $.235>.1D$. These estimates use fixed material belt labels, include both rigid-alignment components and refer to the diameter of the full initial surface. The large reverse transverse travel and the low axial height remove the former monotone-slice estimate as an argument for this new cap. No equality of its terminal polar distances or full cap tensors has been proved.


## A measured deficit of the actual axial polar path

**Proved.** The terminal axial point reaches a particular minor-axis belt point at cost less than $1.461$. In the central minor-axis plane the generating flare meridian has slope $\lambda p$, $\lambda=\Delta(\pi/2)/B_*\le1$. The physical parallel meridian has the same arc length as the auxiliary meridian. Its radius-$R$ planar normal offset is regular by the bound on $C$ above, and its change in length is $R$ times the total signed change of tangent angle, which is zero because both ends are vertical. Consequently its length is bounded by
$$
L+\tfrac12\int_0^L p^2 dz
\le .481+\tfrac12[\tfrac12\tan(.96)-.480+.001(1.45)^2]<.606 .
$$
The central minor-plane deep section is the planar $R$-parallel of the symmetric core section, by reflection, orthogonal projection and commutation of the projection with ball sum. Its central-to-equator quadrant length is at most $h_1(\pi/2)+t_0+\pi R/2<.683$, using monotonicity of both coordinates on the core quadrant and the parallel-curve formula. Finally $E_1\le(7-2.91)/(2\pi)-.481<.171$. Concatenating this genuine deep meridian, flare meridian and the straight portion gives total length less than $.683+.606+.171+d<1.461$. The initial rotational pole is exactly distance $J>1.60$ from every seam point. This deficit belongs to the actual marked axial point and the displayed path. It makes no assertion that every point of the new cap has inradius less than $J$.
