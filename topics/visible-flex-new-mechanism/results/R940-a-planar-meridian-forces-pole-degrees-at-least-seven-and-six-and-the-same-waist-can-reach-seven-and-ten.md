# A planar meridian forces pole degrees at least seven and six and the same waist can reach seven and ten

**Proved.** For the mirror and pole data of the [longer positive-cap motion](R940-a-jacobi-bound-from-the-inward-center-length-and-a-longer-four-mirror-closure-passing-it.md), the boundary degree $3$ of the tangent-plane translation is insufficient for any positive radial completion retaining these mirrors. On the strong planar meridian that field must change sign. In fact the two winding numbers of any such radial cap satisfy
$$
 \deg G\ge7,\qquad \deg F\ge6 .
$$
This result is independent of the cap meridian length. It uses one endpoint tangent and the derivative of the intrinsic orbit radius.

The same true closed construction admits the two degrees $(7,10)$ by using two separated collisions of characteristics. More generally one can realize $(4d-1,4d+2)$ for each positive integer $d$ on actual positive rings with the same other guarantees. This supplies higher admissible degrees on the physical construction. It still leaves the positive cap equation on the open sectors.

## The projective coordinate of a planar geodesic

Keep the clock, rotation and projection conventions of the [two-characteristic construction](R940-two-characteristics-change-the-pole-degrees-of-the-same-thick-four-mirror-waist-to-three-and-six.md). We use the hypotheses of the [two-degree theorem](R940-a-common-pole-of-a-supported-positive-radial-disk-obeys-two-projection-degrees-and-an-upper-bound-on-its-meridian-length.md), in particular the positive supported disk, positive interior curvature, the regularity of the rotation there, and the same north pole $P$ with normal $e_3$. The projection condition follows from the rim as in that theorem. The bending field $B$ is the intrinsic angular Killing field of period $2\pi$. Now write its length as $\eta$ in the outward pole distance $s$, so $\eta(0)=0$, $\eta'(0)=1$ and $\eta''=-K\eta$.

On an outward planar mirror ray choose the horizontal unit $e_\rho$ facing its endpoint and put $e_\theta=e_3\times e_\rho$. Use **downward** vertical distance $z$ from the pole in this proof. The position relative to $P$, unit velocity and normal are
$$
 X-P=x e_\rho-z e_3,\qquad
 X_s=\cos\alpha\, e_\rho-\sin\alpha\,e_3,\qquad
 N=\sin\alpha\, e_\rho+\cos\alpha\,e_3 .
$$
We have $x>0$ off the pole, $0<\alpha<\pi$ and $n=\alpha'>0$ on the open arc. Let $k$ denote transverse curvature. A reflection makes the mixed entry zero and $K=kn$. Write
$$
 t=x\cos\alpha+z\sin\alpha,\qquad h=x\sin\alpha-z\cos\alpha .
$$
Thus $h$ is support above $P$ in the direction $N$, strictly positive off the pole. Alternatively $h'=nt$, and the positivity follows directly from the angle comparison with all preceding tangents on this arc. At each mirror $B=\eta e_\theta$. Its rotation has components
$$
 \omega_\rho=-\eta k\cos\alpha+\eta'\sin\alpha,\qquad
 \omega_z=\eta k\sin\alpha+\eta'\cos\alpha .
$$
Since $t^P=B-\omega\times (X-P)$ is parallel to $e_\theta$,
$$
 G=g e_\theta,\qquad g=\eta-\eta't-\eta k h,\qquad
 F=(\omega_z-1,0).
$$

Set $q=z/x$ and regard $\Phi=\eta/x$ as a function of $q$. This is well defined since $q'=h/x^2>0$. It extends continuously to $q=0$ with value $1$. The following identities are exact.
$$
 \begin{aligned}
 \Phi_q&=\frac{\eta'x-\eta\cos\alpha}{h},\\
 \Phi_{qq}&=\frac{nx^3}{h^3}\,g,\\
 A:=\Phi-q\Phi_q&=\frac{\eta\sin\alpha-\eta'z}{h}
             =\omega_z+\frac{\sin\alpha}{h}g .
 \end{aligned}
 \tag{1}
$$
For the second identity, differentiate the first with respect to $s$ using $h'=nt$ and $\eta''=-nk\eta$. The combination of terms with $\eta$ uses $h\sin\alpha+t\cos\alpha=x$. At the pole $A\to1$ since $x=s+O(s^3)$, $z=O(s^2)$, $\eta=s+O(s^3)$ and $h$ has positive quadratic leading coefficient for a regular strictly positive pole.

In particular if $g\le0$ on the whole ray, $\Phi$ is concave, so its endpoint tangent intercept is at least $1$. Equivalently, at the outer endpoint with angle $\beta$,
$$
 (\eta-x)\sin\beta+(\cos\beta-\eta')z\ \ge\ 0.
 \tag{2}
$$
If the left side is negative instead, $A$ drops below one as $q$ increases. Since $A_q=-q\Phi_{qq}$ there is a point with $A<1$ and $g>0$. At that point $\omega_z-1<0$ as well.

## Strong mirror data and degree count

The strong mirror of the actual construction has at the positive join
$$
 \begin{gathered}
 1.39355<x<1.39382,\qquad .9844<z<.9848,\qquad 1.6593<\beta<1.6597,\\
 1.051<\eta<1.053,\qquad -.294<\eta'<-.292 .
 \end{gathered}
$$
Here $z$ is $1.3162$ minus the endpoint height. The bounds for $\eta,\eta'$ follow by dividing the angular Jacobi data by $\sigma$ in the center-length proof. The left side of (2) is below $-.13$. In fact to make (2) hold with the same $x,\beta,\eta,\eta'$ would require downward separation $>1.64$ and thus pole height $>1.97$. This is outside the diameter window for reflected caps.

At the two strong mirror endpoints the sign of $g$ is negative and that of $\omega_z-1$ positive. At the two weak mirror endpoints the signs are opposite. These are the strict endpoint tests in the two-characteristic construction. On each strong ray (1) forces $g>0$ somewhere in the interior. Since $G$ is entirely transverse on each such ray, it has a zero there besides the pole. The positive-disk degree theorem gives strictly positive local degrees at all zeros off the pole and at least three at the pole. Hence $\deg G>3$. Moreover on the quarter from the weak to the strong ray the endpoint directions in the plane are positive horizontal and negative vertical, respectively. Each reflected traversal has the same increment in argument. Consequently $\deg G\equiv-1\pmod4$, which proves $\deg G\ge7$. For $F$ the same reasoning gives an interior zero on each strong ray since $\omega_z-1$ must be negative somewhere. With local pole degree at least two and quarter endpoints of opposite horizontal signs, $\deg F>2$ and $\deg F\equiv2\pmod4$. This proves $\deg F\ge6$.

For the chosen nonumbilic poles one can see the counts on the mirrors alone. Near the pole the signs agree with the corresponding rim signs. Thus there are at least two interior zeros on **each** strong ray for each projection. The first sign change must be followed by a return.

## More than one collision on a single supported ring

Choose any finite $d\ge1$ and distinct $\xi_i\in(2.130,2.131)$, using the auxiliary characteristic coordinates of the two-characteristic proof. Its constant $d=.93$ in the curvature formulas stays fixed, unrelated to this integer. Put $\zeta_i^0=\xi_i+2y_*$. Use the sum of the $d$ pairs of smooth subtractions there, the $i$-th pair being
$$
 p((x-\xi_i)/\epsilon)+q_0((2Q-x-\zeta_i)/\epsilon),
$$
where $p,q_0$ are the two functions of height $1.65$ in that proof. As before reflect the data evenly and make a single small correction of the initial plateau value for exact turn. Use disjoint small closed intervals around the $\zeta_i^0$ for the parameters $\zeta_i$.

There are three disjoint groups of visits on the limiting quarter ring. Their auxiliary $x$-coordinates are
$$
 \xi_i-y_*,\qquad 2Q-\xi_i-3y_*,\qquad \xi_i+y_* .
$$
Within each group these coordinates are distinct. All are in the strong rotation sector. For sufficiently small parameter intervals and then sufficiently small $\epsilon$, the only overlaps of the two kinds on the ring are the intended paired visits. To meet them exactly require $W_\epsilon(\xi_i,\zeta_i)=\sinh(.93L_*)$ in characteristic coordinates, with $L_*=.332$. The uniform convergence of $W_\epsilon$ proved for a single pair uses only the total width in any slice, now $O(d\epsilon)$. Thus each residual has the strict opposite signs on the two faces of its own interval for all other parameters. This continuous system has a joint zero by the box intermediate value theorem. Equivalently subtract the vector of residuals from the parameter and clamp to the box. Brouwer gives a fixed point which the strict signs force to be interior. All chosen $\zeta_i$ tend to $\zeta_i^0$ as $\epsilon\to0$.

At most one alteration of either characteristic input is present on each side at a point, even in the interior below the rim. Hence the whole rectangle of shape controls and all strict regularity bounds of the earlier construction still apply. On the rim each collision has the same order of the four changes from the derivative $d\zeta/d\xi$, with the other two visits retraced. For every $\xi_i$ in this interval the limiting angular ranges for the three visits remain $(.72,.75)$, $(.49,.53)$ and $(.108,.115)$, respectively, using $.344<y_*<.347$. Thus the same interval cross-product tests apply to every visit. The support argument near a coalescing pair of test points uses just one limiting frame and the uniform rectangle inequality there. The finite set of separated visits therefore changes neither that argument nor the strict off-diagonal comparison.

Both quarter argument increments increase by $2\pi d$ relative to the unaltered waist. The ring degrees are consequently $(4d-1,4d+2)$. In particular $d=2$ gives $(7,10)$. Fix a sufficiently small but positive width for the chosen integer before analytic approximation. The short positive extension, the longer support closure, the nonumbilic pole replacement and the small genuine variation all go through with strict margins as in the cited constructions. These choices give the higher degrees on a genuine band and closed physical motion. They do not produce the additional interior zeros of a full radial field, since the actual intermediate sectors have yet to satisfy the common radial metric.
