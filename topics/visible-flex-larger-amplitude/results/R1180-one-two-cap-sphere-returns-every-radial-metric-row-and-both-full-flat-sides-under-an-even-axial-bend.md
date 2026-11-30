# R1180. One two-cap sphere returns every radial metric row and both full flat sides under an even axial bend

On the finite R1176 material sphere, let the upper cap undergo a horizontal and vertical translation with axes parallel to the lower cap. Both full caps can nevertheless vary *nonrigidly* through the same phase. The even angular clock below cancels a whole family of marked transverse returns, and two angle functions solve the remaining two Cartesian endpoint constraints simultaneously at every transverse label. These functions and the resulting positions have a strong $C^2$ limit at the origin of time. We obtain exact marked radial metric at every point, and all three metric entries on both complete caps and both complete cap-to-cap $X$-strips. The full physical field is embedded, keeps the open grip, gives terminal held distance greater than $.2D_0$, and has positive terminal distance modulo reflections and rigid motions. We prove the local principal-curvature budget on the paid strips and caps. A tenth-diameter normal tube on the *whole* new field is still open, as are the other angular and mixed metric equations.

## 1. The material labels and the closed-field carrier

Use the actual level (1) of R1176, $G(X)+J(Y)+M((|z|-2.90)_+)+p(z)=.98$, with the same fixed three-lobe function of maximum $.12015$, its full negative-curvature area above $1.83$, and the initial diameter bound $D_0<9.17$. There is no rescaling with phase. Set $H=3.94$ and $f(z)=.08+L^{-1}(.98-M-p)$ for $|z|\le H$. Write
$$
 s=Y/f(z),\qquad -1\le s\le1.
$$
This is a smooth real function of actual spatial labels on the full intermediate body. On the two true straight sides $|X|<1.04$ it equals $+1$ or $-1$ identically. Otherwise $G(X)=g(s,z)=.98-M-p-J(sf)$; differentiating at fixed $s$ gives
$$
 g_z=-(M+p)' -J'(sf)\,s f'.                                                   \tag{1}
$$
These formulas use $M=M((|z|-2.90)_+)$. In particular (1) remains regular when $G'=0$ at the ends of the straight arcs. Any material tangent with $ds=0$ has $dY=s f'\,dz$ and $G'(X)dX=g_z\,dz$. On the sides both horizontal-transverse and radial tangent directions satisfy $ds=0$. This describes a whole radial row without requiring angular coordinates singular at any of the four straight-sector edges.

Put $\tau=t^2$, $\Theta=.34\tau$. Define an even angular function $\phi$ equal to $\Theta$ on $|z|\le2.80$ and zero on $|z|\ge3.89$. From $2.80$ to $3.89$ decrease it by integrating the nonnegative product of the two end factors $Q((z-2.80)/.05)Q((3.89-z)/.05)$, divided by the mass $1.04$, and multiplying by $\Theta$. Thus $|\phi'|\le .34/1.04<.327$ and the mean of $\phi$ across either transition is $\Theta/2$. In the vertical plane set $U_\theta=(\sin\theta,\cos\theta)$ and $E_\theta=(\cos\theta,-\sin\theta)$. Continue $\gamma'=U_\phi$ from the lower straight axis $\gamma=ze_z$. For the rigid-cap carrier, start $W(-H)=f(H)e_y$ and use
$$
 W'=f'E_\phi,\qquad
 F^{(0)}(X,Y,z)=X e_x+\gamma(z)+s W(z)\qquad (|z|\le H).                    \tag{2}
$$
Here the superscript denotes zero cap amplitude, not time zero. Both $f'$ and $s f'$ at fixed $s$ are odd, and $E_\phi$ is even. Thus $W(H)=f(H)e_y$ and in each straight end $W=f e_y$. On the lower cap continue by the identity, on the upper cap by the translation
$$
 T(t)=\int_{-H}^H(U_\phi-e_z)\,dz .
$$
Both formulas agree on true open cap collars. At $t=0$ (2) is the initial inclusion. For $ds=0$ the image differential is $e_x\,dX+(U_\phi+s f'E_\phi)dz$. Its full squared length is $dX^2+(1+s^2f'^2)dz^2$, exactly the original one. In particular both flat sides are true planar-profile cylinders with unit material meridians, not a family of unrelated end positions.

## 2. Moving both complete caps and the two functions of the real transverse label

Now choose a sufficiently small constant $\eta>0$ independent of the waist, and set $\lambda=1+\eta\tau^4$. Use the horizontal functions $x_\lambda,y_\lambda$ of R1172, with positive derivatives satisfying
$$
 x_\lambda'^2=1+(1-\lambda^2)G'^2,\qquad
 y_\lambda'^2=1+(1-\lambda^{-2})J'^2 .
$$
The two desired full cap maps are
$$
 (x_\lambda(X),y_\lambda(Y),\sigma[4.385-\lambda G(X)-\lambda^{-1}J(Y)])
$$
plus zero on the lower end and plus $T(t)$ on the upper end. They have the original graph metric and jets on the whole disks. For a given $s$, at $z=\pm H$ the two cap marks have $Y=sf(H)$ and the same $X$ up to the choice of the horizontal branch. Their common unsigned end height before translation is
$$
 H_\lambda(s)=4.385-\lambda g(s,H)-\lambda^{-1}J(sf(H)).
$$
Their target vertical-plane separation is $2H_\lambda(s)e_z+T(t)$. Horizontal $x$ displacements vanish at corresponding ends. The pointwise fixed open grip is inside the lower true flat rectangle, and each full rim is nonplanar when $\lambda>1$ by its two actual opposite axial pairs.

Along $s$ fixed, use actual spatial $x$ coordinate $x_\lambda(X)$ and define two scalar speeds
$$
 b=y_\lambda'(sf)\,s f',\qquad
 c=\sqrt{1+(\lambda^2-1)g_z^2-(1-\lambda^{-2})(J'(sf)s f')^2}.              \tag{3}
$$
They are respectively odd and even in $z$; the radicand is positive uniformly for small $\eta$. Direct substitution gives, as an identity on tangents with $ds=0$,
$$
 dx_\lambda(X)^2+(b^2+c^2)\,dz^2=dX^2+(1+s^2f'^2)\,dz^2 .                  \tag{4}
$$
In this formula $dx_\lambda(X)^2$ denotes the squared differential. The cancellation $G'dX=g_z dz$ proves (4) even on the straight arcs. This specific square-root compensation is needed since in the curved sectors $X$ generally changes along a radial line.

Take nonnegative, even, nonzero $C^3$ test functions $h_1,h_2$, compactly supported respectively in $3.894<|z|<3.906$ and $|z|<1$. For example use a product of quintic end steps on a strictly shorter closed interval in either window, easing over one quarter of its width. The supports are disjoint from both cap overlaps. The first lies on the true zero angle plateau, the second on the full $\Theta$ plateau. Seek
$$
 \psi(s,z)=\phi(z)+a(s)h_1(z)+b_2(s)h_2(z).
$$
The complete meridian velocity, apart from its already specified $x$ component, is $cU_\psi+b E_\psi$. It has the prescribed squared speed (4). Since the second summand is odd, precisely two scalar equations remain for every actual $s$:
$$
 \int_{-H}^H c(s,z) U_{\psi(s,z)}\,dz
      = \int_{-H}^H U_\phi\,dz+2[H_\lambda(s)-H]e_z .                       \tag{5}
$$
The two coordinates of the right side are the actual plane separation between the marked cap points. No independent choice of the upper pose is made at different values of $s$.

Here is the uniform solution of (5) through time zero. Set $a=\eta\tau^3 A$, $b_2=\eta\tau^3 B$. Divide the $y$ component of (5), moved to one side, by $\eta\tau^3$, and its $z$ component by $\eta\tau^4$. Interpret quotients by their smooth extension wherever the denominators vanish. At the origin of the controls the residual before scaling is $O(\eta\tau^4)$ with all required label derivatives, by (3) and $H_\lambda-H=O(\eta\tau^4)$. In the first equation the linear columns at $\eta=0$ are $m_1,m_2\cos\Theta$, where $m_i=\int h_i>0$. In the second they are $0,-m_2\sin\Theta/\tau$. The latter ratio has strictly positive magnitude bounded away from zero even at $\tau=0$ because $\Theta=.34\tau$. All quadratic remainders in the second rescaled equation are $O(\eta\tau^2)$ on bounded $(A,B)$ sets. These facts follow by Taylor expansion with integral remainder in $\lambda$ and the two true controls; the coefficients are smooth in $\tau,\eta$ and at least $C^2$ in $s$. In particular the division in the second equation does not divide any uncontrolled $O(\eta\tau^3)$ axial term by $\tau$: its first derivative in the controls contains exactly the factor $\sin\phi$, zero on the first support and $\sin\Theta$ on the second. At $\eta=0$ the rescaled system is affine and has one bounded solution for every $(s,\tau)$, with uniformly invertible derivative. On the compact set $[-1,1]\times[0,1]$ the fixed-dimensional implicit function theorem in finitely many neighborhoods gives one consistent nearby solution for all sufficiently small $\eta$. Local uniqueness on a uniform neighborhood of this graph identifies the overlaps. The functions $a,b_2$ and their first two label derivatives are $O(\eta\tau^3)$. The functions depend continuously in strong $C^2$ on time, including zero. They control every material label, not a truncated angular projection.

Starting from the lower cap point at $z=-H$, write the full vertical-plane field as
$$
 P(s,z)=y_\lambda(sf(H))e_y-H_\lambda(s)e_z+
         \int_{-H}^z [c(s,v)U_{\psi(s,v)}+b(s,v)E_{\psi(s,v)}]\,dv .
$$
Take the physical map $F=x_\lambda(X)e_x+P(s,z)$ over the intermediate body. Equation (5) gives the exact upper position for every $s$. In the actual cap overlaps $3.91\le|z|\le H$, $\phi=h_i=0$. The given $b$ is the derivative of the cap horizontal $y$ coordinate and the derivative of the cap axial coordinate is
$$
 -\sigma[\lambda g_z+\lambda^{-1}J'(sf)sf'].
$$
This last expression is one at $\lambda=1$ and stays positive for small $\eta$. Its square is $c^2$ by the cap isometry or direct use of $g_z+J's f'=-\sigma$. Thus the meridian velocity is the actual cap derivative throughout each overlap. Positions agree identically in open charts there, so all first and second derivatives agree as well. The construction is a single smooth function of $(X,Y,z)$ on the intermediate material domain, with the original full closed angular period. It retains (4) on every radial direction and gives the full metric on both two-dimensional regions $s=\pm1$ where $|X|\le1.04$.

## 3. Whole-field embedding, displacement and the actual cap poses

We verify embedding for the zero-cap-amplitude carrier, then use uniform $C^2$ closeness. This verification includes different angular sections. On $|z|\le H$, extend (2) to the horizontal coordinate band $|Y|\le1.50$ as $X e_x+\gamma(z)+Y D(z)$, $D=W/f$. At the ends extend by the actual translations. The derivative $D'=(f'/f)(E_\phi-D)$ vanishes in each exterior rigid collar. The total variation of $f$ from the lower endpoint to any point of its half of the active interval is less than $.58$. Indeed the original shoulder increases from $f(H)>.08+\sqrt{.89}>1.02$ to $f_c<1.49$. The outer waist lobe contributes at most $2(.009)/1.31$, and the increasing half of the central level excursion at most $.12015/1.31$. Throughout $f>1.02$. By symmetry $W(z)=W(-z)$ and the same estimates hold on the upper half. In particular
$$
 W-fe_y=\int_{-H}^z f'(v)(E_{\phi(v)}-e_y)\,dv,\qquad |D_z^{\rm comp}|<.194,
$$
where the subscript in the bound means the world vertical *component* of $D$.

Here are more precise bounds needed for the planar determinant. On the lower half $\phi$ is nondecreasing. Hence $(E_{\phi(v)}-e_y)\cdot U_{\phi(z)}=\sin(\phi(z)-\phi(v))-\sin\phi(z)\le0$ for $v\le z\le0$. The total downward variation of $f$ there is less than $.099$ by the two lobe depths. This bounds the positive excess of $D\cdot U_\phi$ above $\sin\phi$ by $.099(2\sin(.17))/1.02<.033$. Its negative excess has magnitude at most $.58(2\sin(.17))/1.02<.193$. Thus $|D\cdot U_\phi|<.368$. Also $|(E_{\phi(v)}-e_y)\cdot E_{\phi(z)}|\le1-\cos(.34)$, giving $D\cdot E_\phi>.908$. For $|Y|\le1.50$ the determinant of the two columns $D$ and $U_\phi+YD'$ equals $D\cdot E_\phi-(Y/f)f'(D\cdot U_\phi)$. It stays positive as $|f'|<1.07$. The world vertical derivative at fixed $Y$ is bounded below by
$$
 \cos(.34)- (1.50/1.02)(1.07)(\sin(.34)+.194)>.10 .
$$
Extending to the two infinite straight axes, fixed $Y$ therefore gives every world height once, and the physical horizontal $y$ increases in $Y$ at fixed world height by the determinant divided by this positive vertical derivative. This proves global injectivity on the full band. It proves regularity and embedding on the sphere, including its upper and lower ends.

The finite functions in Section 2 give uniform $C^2$ closeness to this carrier as $\eta\downarrow0$, because the rescaled control solution is bounded with its first two $s$ derivatives and the two collars match identically. Local and nonlocal compactness estimates for $C^1$ perturbations of a compact embedded manifold now give embeddedness uniformly in time. All material charts are regular at the original straight-sector joins because $F$ is a function of the original ambient $X,Y,z$ on the belt and of the actual cap coordinates in the pole charts. The fixed marked open grip has diameter greater than two. The compact family has a positive lower bound for its reach: apply compact local inverse estimates on its signed normal product near zero, then keep distant material pairs separated by compactness. This argument does *not* specify a tenth-diameter radius.

We establish the prescribed held displacement for the actual whole field. Work first at $\eta=0$ and $t=1$. Set $a_*=12/13$, $b_*=5/13$, $v_*=-a_*e_y+b_*e_z$. An old mark on the $X=0$ negative side at $z=3.50$ has $f(3.50)\ge.08+\sqrt{1.96-.60^2}$ and
$$
 h_{\rm old}(v_*)\ \ge\ a_*f(3.50)+3.50 b_*>2.58 .
$$
The explicit box-plus-ball bound of R1172 bounds the initial whole support by $a_*.08+b_*2.90+1.50<2.690$. At any moving mark the carrier (2) equals the initial position plus $\gamma(z)-ze_z$ and $s[W-fe_y]$; the latter vanishes on the two end caps. On the lower half the last term has support error bounded by
$$
 .58\max_{0\le u\le.34}|a_*(1-\cos u)-b_*\sin u|<.045 ,
$$
and reflection gives the same estimate above. This bound uses the sign inside the scalar product: the magnitude is maximized at $.34$, because $b_*\cos u-a_*\sin u>0$ there. Let $J_y=\int_{-H}^z\sin\phi$ and $L_z=\int_{-H}^z(1-\cos\phi)$, truncated constantly past either end. The support correction from the axis is $-a_*J_y-b_*L_z$.

For $z\le-2.80$ the new support is at most $a_*1.49-b_*2.80+.045<.35$. On the central plateau one has $J_y\ge(.545+z+2.80)\sin(.34)$ by concavity of the sine and the mean angle on the completed lower transition; also $L_z\ge(z+2.80)(1-\cos(.34))$. Thus the support there is at most
$$
 a_*1.49+b_*z-a_*(.545+z+2.80)\sin(.34)
       -b_*(z+2.80)(1-\cos(.34))+.045<.52 .
$$
The expression is affine and the bound follows at its two endpoints. Finally at $z\ge2.80$ use the old whole support and the entire completed plateau:
$$
 h_{\rm new}\le 2.690-a_*(.545+5.60)\sin(.34)
       -b_*5.60(1-\cos(.34))+.045<.73 .
$$
The gap exceeds $1.85$ at $\eta=0$ (the sharper old mark bound is greater than $2.587$). For sufficiently small positive $\eta$ it therefore still exceeds $1.84>.2D_0$, using the true perturbed terminal image and $D_0<9.17$. This is a distance to the entire image, not the translation length of an individual rim.

For the quotient by all ambient Euclidean motions, classify only the open planar pieces of the initial sphere. The two horizontal flat cap rectangles have side lengths $2.08,.16$ and area $.3328$. Where the horizontal primitive is strictly active in both coordinates, the horizontal section has positive curvature and is not contained in a plane segment. On such a sector no planar surface patch is possible: a nonhorizontal planar patch would cut each horizontal slice in a straight segment, and a horizontal patch would lie in a single slice. On a straight sector the side is the cylinder on one of the two planar profiles obtained by inverting $G$ or $J$. In an open curved end shoulder this profile has strictly nonzero curvature by the convexity of the active horizontal primitive and $M''>0$. In a waist lobe it is not affine on any open interval: within a cell $p$ is piecewise polynomial, and in the active horizontal coordinate $L^{-1}(l)=.005+\sqrt{2l-e^2/28}$ at all the relevant levels. On a constant-acceleration cell a hypothetical affine profile would give $p''=-f'^2$ while $|f'|<.103$ and $|p''|=.15$. On an easing interval $p''$ is a nonconstant quintic and cannot be constant as an affine profile would require. The finite seam sets have empty interior. Outside the lobes the only extra planar components are the four coordinate side strips over $2.80<|z|<2.90$, each of width at most $2.08$ and height $.10$, with area at most $.208$. On the affine-height graph caps the only planar open component is the flat rectangle, because a varying active primitive has nonzero second derivative. Thus the only two initial maximal open planar components with area at least $.3328$ are the horizontal rectangles. The new caps still contain those same full-sized rectangles. Their centers now differ by a vector with nonzero horizontal component $T_y=\int\sin\phi>0$ at the terminal time. If an isometry between the compact images existed, the preimages of their relative interiors would have to exhaust the two initial large rectangles (also by their side lengths and equal area). The vector between the two initial centers is normal to the common plane direction, and this property is invariant under all orthogonal matrices. This contradiction proves noncongruence even with reflections; bounded translations and compactness of the orthogonal group give strictly positive quotient Hausdorff distance.

## 4. Thickness of the paid sections and the outstanding whole-shell test

At $\eta=0$ on $s=\nu=\pm1$, $|X|\le1.04$, the true tangent angle of the meridian is $\phi+\arctan(\nu f')$ and its speed is $\sqrt{1+f'^2}$. The transverse generator is exactly $e_x$. Hence its nonzero principal curvature in absolute value is at most
$$
 |\phi'|/\sqrt{1+f'^2}+|f''|/(1+f'^2)^{3/2}.                               \tag{6}
$$
In the finite waist $|f''|\le .15/1.31+.1335^2/1.31^3<.124$, and $\phi'=0$ there. Wherever $\phi'$ can vary off the waist, $s_0=(|z|-2.90)_+<.99$. The reference convex surface there has ambient defining Hessian at most one and gradient at least $\sqrt{1.96-3(.01)^2}>1.399$. Its planar $\nu$-meridian curvature is at most $1/1.399$. Thus (6) is less than $1.043$ on the active transition, and outside this region the bound from the actual original end is $1/.995$. The lower and upper cap immersions are a uniform $C^2$ perturbation of those original cap patches in their rigid frames. The controlled side maps are a uniform $C^2$ perturbation of (2), *including through the small control supports*. After fixing $\eta>0$ sufficiently small one obtains $|\kappa_i|<1.055$ for both whole sides and both full caps at every phase. In particular their local focal radii exceed $.947> .1D_0$; the large $>10$ curvature of the R1176 narrow lateral shot is absent on both of these physical sectors. This principal bound does not settle two-point contacts or radii elsewhere on the surface. Uniform $C^2$ continuity from the R1176 initial immersion does give an actual whole-shell reach above $.93$ on a fixed initial time interval, by the strict initial normal tube of R1176. Its duration has not been shown to include the terminal phase.

One can locate a surviving mixed strain on the *same* returned field. At $z=0$ on the active outer $X$ sector with $Y=0$ both $f'$ and the radial derivative of $X$ at fixed $Y$ vanish. In $(Y,z)$ coordinates the initial frame is orthonormal. In (2) the mixed entry there is $D(0)\cdot U_{\Theta}$. The loss from $\sin\Theta$ on the lower half, before reflection, is at most $.58(2\sin(.17))/f(0)<.142$, using $f(0)>1.39$. Consequently this actual mixed entry exceeds $.19$ at $t=1$. It remains above $.18$ for the finite nonrigid cap amplitude if $\eta$ is chosen sufficiently small. In general on the carrier the two exact radial directions on the two sides do not force $g_{sz}$ elsewhere: in the coordinates $(X,s,z)$ the cross entry before restriction contains $W\cdot(U_\phi+s f'E_\phi)$ while the original contains $sf f'$. The angular coefficient also compares $|W|^2$ with $f^2$. Formula (5) restores a *full function* of material endpoint discrepancies while keeping all meridian speeds. It leaves these two actual angular equations and the complete tenth-diameter normal-product bound to be solved on this fixed closed sphere.
