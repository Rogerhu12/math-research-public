# A widening spindle disk reaches a horizontal joining circle before its conical tips

**Status.** The hard-cap construction and the estimates below are proved. They give a different initial disk from the earlier $h=.45$ construction. They retain a fixed polar height and leave a nonempty genuine image change after a compact initial enclosure is imposed. The free joining surface, its common metric and its reach must be verified together.

Take $S=1.10$, $H=1.30$, material polar radius $q=.83$, and $.69\le h\le1$. The undeformed material disk is round of radius $S$. Write the physical spindle, up to a fixed horizontal quarter rotation, as
$$
 X=(E_S(v),\;Sh\cos v\sin w,\;H-Sh+Sh\cos v\cos w),\qquad
 E_S(v)=S\int_0^v d(t)\,dt,\quad d(v)=\sqrt{1-h^2\sin^2v}.
$$
Changing from unit spherical latitude and longitude $(v,\ell)$ by $w=\ell/h$ is isometric for this material metric. This is the same analytic spindle donor used in [the fixed-pole width construction](R939-two-fixed-poles-and-a-spindle-opening-from-a-narrow-section-to-a-spherical-disk-pay-a-registration-independent-image-displacement.md).

Put $\gamma=q/h+.008$ and $\bar\gamma=q/h+.040$. Extend the true disk to the loop $\cos v\cos w=\cos\gamma$ and retain the larger open neighbourhood $\cos v\cos w>\cos\bar\gamma$. The original disk has $\cos v\cos\ell\ge\cos q$. The map $(v,\ell)\mapsto(v,\ell/h)$ on the unit sphere increases the length of any curve by at most $1/h$. Consequently the entire original disk is inside the smaller loop, with a positive margin. Both cut angles are below $\pi/2$. Thus this construction never crosses either conical tip. The joining loop is horizontal at $z_h=H-Sh+Sh\cos\gamma$. At level $z=H-Sh+Sh\cos\eta$, $0<\eta\le\bar\gamma$, the complete section is
$$
 (E_S(v),\; Sh\sin\eta\sin b),\qquad \sin v=\sin\eta\cos b,\quad 0\le b\le2\pi .
$$
It is strictly convex. For instance the section is the regular intersection of the horizontal plane with the strictly locally convex surface of revolution, and the displayed parametrization shows that it is a simple closed curve. The outward unit normal is $(h\sin v,d(v)\sin w,d(v)\cos w)$, with positive vertical component throughout the open neighbourhood.

## All ordered pairs of hard normals

The two principal radii are $R_1=Sh\cos v/d(v)$ and $R_2=S d(v)/(h\cos v)$. The first increases with $h$ at fixed $v$ and decreases with $|v|$. Since $\bar\gamma$ decreases with $h$, its minimum comes from $h=.69$, $v=.83/.69+.040$. It exceeds $.31$; for example $\cos\bar\gamma>.321$ and $d(\bar\gamma)<.761$ there. The second radius is at least $S$. The entire truncated spindle, including its true material subdisk, has separated signed normal offsets through radius $.30$. To see the global assertion let $r=.30$, and use the contracted meridian
$$
 Y_c=E_S(v)-rh\sin v,\qquad R_c=Sh\cos v-rd(v).
$$
Here $Y'_c>0$, $R_c>0$ and $dR_c/dY_c=-h\sin v/d(v)$ strictly decreases. On the interval $|v|\le\bar\gamma$ the solid of revolution of this positive concave profile, closed with planar end disks, is convex. Its contracted lateral surface carries the original normals. At each true point $X$, the radius-$r$ ball centered at $X-rN$ in the parallel convex body has $X$ as a contact point, and the outward tangent plane supports all the other true points. Equivalently both open radius-$r$ tangent balls avoid every other point of the original hard cap. For $|s|<r$ the nearest point of the contracted convex body to $X+sN$ is uniquely $X-rN$, which also proves injectivity of the signed normal map. Reflection supplies the lower cap. The hard caps stay far from the protected shoulder for all $h$. The drop of their lower permitted boundary is at most $Sh(1-\cos\bar\gamma)\le S h\bar\gamma^2/2\le S(.83+.040)^2/(2\cdot.69)<.604$. Even after an offset of $.30$ the upper cap lies above $.396$. A shoulder through physical $s\le .14$ starting at $z=.01$ and $T=e_z$, $N$ horizontal has $z\le .15$ and $|N_z|\le\sin(2000s/601)$ by the protected curvature bound; its whole $.30$ strip has $|z|<.286$.

## Initial width, enclosing radius and the terminal disk

For $h=.69$ all the extended sections satisfy $|y|\le Sh\sin\bar\gamma<.720$. At each height the largest horizontal radius is $E_S(\eta)$. Indeed the horizontal radius squared at latitude $v\ge0$ equals $E_S(v)^2+(Sh)^2(\cos^2v-\cos^2\eta)$, and $E_S(v)d(v)\ge S\sin v\cos v$. The world norm therefore has its maximum at $w=0$, $v=\bar\gamma$. The same maximum location works for the inward rolling centers. At fixed $v$ this follows from $H-Sh\ge0$, $R_c>0$. The sign of the radial derivative at $w=0$ is the sign of
$$
 E_S(v)d(v)-h\sin v\,(H-Sh+Sh\cos v),
$$
as the two terms containing $r$ cancel. For the initial $h$, this is nonnegative since $E_S(v)\ge S\sin v$ and $d(v)-h^2\cos v$ increases from $1-h^2$, giving the lower bound $(S-hH)\sin v$. Thus two scalar endpoints control the complete initial cap and its entire collection of inward balls. Writing $G=.83/.69+.040$ and $E=E_S(G)$, the bounds are exactly
$$
 \sqrt{E^2+(H-Sh+Sh\cos G)^2},\qquad
 r+\sqrt{(E-rh\sin G)^2+(H-Sh+Sh\cos G-rd(G))^2}.
$$
Both are below $1.4985$. One direct upper estimate uses $E\le S[G-h^2(G/4-\sin(2G)/8)]$ from $\sqrt{1-x}\le1-x/2$. The maximum short-direction extent of the inward rolling balls is $\max_{0\le v\le G}R_c(v)\sqrt{1-\cos^2G/\cos^2v}+r$. Both positive factors decrease with $v$, so the maximum is $(Sh-r)\sin G+r<.737$.

At $h=1$ the two original material rims are circles of radius $S\sin q>.8116$, at heights $\pm[H-S(1-\cos q)]$ whose absolute value exceeds $.94$. Their convex hull contains the centered radius-$.8116$ ball. Hence any compactly enclosed initial full surface with $|y|\le .74$ pays $\delta_E>.0716$ under every subsequent rigid registration. If the complete starting world also fits $B(0,1.4985)$, the four retained original waist marks give the previously certified $\delta_{\rm mat}>.9323>.3D_0$ under the same quarter advance. The enlarged hard pieces meet the initial radial and width budgets simultaneously. The newly permitted angular and height charts are usable on a physical open collar at both ends of the motion; a full positive lower shoulder chart and a thick common-metric free bridge are separate conditions.
