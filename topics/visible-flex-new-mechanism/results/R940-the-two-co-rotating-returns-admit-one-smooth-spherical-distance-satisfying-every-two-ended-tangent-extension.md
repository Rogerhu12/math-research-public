# A smooth spherical metric realizes all optimized tangent-extension bounds for two co-rotating returns

**Proved.** On the asymmetric [large waist with two co-rotating polar returns](R940-two-co-rotating-polar-disks-and-both-shoulders-pass-every-optimized-tangent-extension-on-the-large-thick-asymmetric-oval.md), choose a narrow central subwindow of total angle $.06$ and the two polar disks of radius $.018$. Retain the full waist $|z|\le .024$, the vertical walls and both shoulders on this subwindow, and its two planar radial spokes leading into those disks. There exists one **smooth Riemannian metric $g$ on the same closed material sphere** such that

* every physical embedding $X_t$ is short with respect to $g$ and exactly isometric on the indicated hard portions;
* for every pair of indicated hard labels $p,q$, every old phase and every choice of the two continuation lengths for which the tangent-extension theorem gives an intrinsic upper bound $U$, the true distance satisfies $d_g(p,q)\le U$.

Consequently all the lower world-chord and upper continuation constraints hold in a single connected smooth length surface. The closed embeddings have $D_0<3.177$, reach $>.318$ and, at the last phase, $\delta_{\rm mat}>.305D_0$ and $\delta_{\rm E}>0$. The change of registration below allows the area form to vary in the unprotected shoulder collars. The earlier area-preserving registration and its larger pairwise-tested hard sets remain separate results.

## One angular collar for the true and comparison metrics

Use the earlier $a=.55$, shoulder radius $b_s=.320$, cylinder height $1.10$, the arclength shift $\tau$, and limiting circular material window of total angle $>.7579$. Center angular labels $\varphi$ there, normalized so that $ds=a\,d\varphi$ on the window. The smaller fixed angular band $|\varphi|\le .36$ stays in the rotating circle after smoothing. In the entire closed cylindrical wall, label all points by base arclength $s$ and true height. In each shoulder label the points by the same arclength $s$ of the original waist and by meridian arclength. Keep this labeling on a collar up to shoulder angle $v=1.405$ (and an open reserve), choosing the raw parallel motion
$$
                    P(s+\tau t)-\delta(u)n(s+\tau t)+z(u)e_z .
$$
Here $\delta(u)$ is the meridional inward displacement. The sign of $z$ is reversed below. On $|\varphi|<.36$ carry this same angular motion all the way to both planar faces, then retain the rigid meridian spokes and the two full radius-$.22$ disks with the same rigid rotation. A smooth vector field on the original closed shell realizes the two prescriptions: the constant angular arclength velocity in the parallel collar is identical to the rigid rotation in the swept common circle sector. Extend their common vector field by a cutoff from neighborhoods of these compact traces, including the plane disks. For the unmarked witness one may move an arbitrarily shallow asymmetric bump on the **other** end of the upper flat face, in a small neighborhood of $(2.05,0)$ (the core contains the radius-$.005$ disk there). Alternatively turn such a bump on continuously from zero; the two enclosed volumes then differ. None of the paths used below visit this modification. Small $C^2$ changes preserve the strict tube and diameter margins.

Take a smooth $0\le\chi(s)\le1$, supported in the common window, identically one for $|\varphi|\le .30$. On the cylinder use $g=du^2+ds^2$ with $u$ increasing meridional arclength. Continue in each complete low shoulder by
$$
                  g=du^2+\big(1-\delta(u)\chi(s)/a\big)^2ds^2.       \tag{1}
$$
The real tensor in these coordinates has angular coefficient $(1-\delta\kappa_t(s))^2$. Here $0\le\kappa_t$, $\delta\kappa_t<1$, and $\kappa_t=1/a$ on the support of $\chi$. Hence $X_t^*g_{\rm Eucl}\le g\le du^2+ds^2$ throughout this collar. Both signed smooth meridians match the cylinder in all jets.

Extend $g$ as the actual common rigid metric in a strip $|\varphi|<.29$ through both full caps, up to and across the open polar disks, and on each whole polar disk of radius $.2195$. These tensors agree where their domains overlap. They have open buffers inside the regions of validity of their respective majorants. On the remaining material use a large constant multiple of any fixed smooth metric as a majorant for all poses. A smooth partition of unity, freezing the first two prescriptions on the indicated compact working sets, finishes $g$. In particular the full rectangular majorant (1) is available through $v=1.40$ and the copied rigid metric on $|\varphi|\le .27$ and $\rho\le .219$. Only these inner working sets are used in the distance estimates.

## Short paths on the same sphere

1. **Waist and vertical-wall pairs.** The complete auxiliary flat cylinder $(P(s+\tau t),z)$ is isometric and has reach at least $.325$. Its true intrinsic distance lies below every active two-ended bound. A straight developed shortest segment, with periodic choice of the shorter arclength increment, stays between the two endpoint heights, hence lies in the actual complete cylinder of (1). This proves the required inequality for two waist labels or one waist label and one vertical part of the protected window.

2. **Shoulder against the waist.** In the notation of the earlier four-variable calculation take the improved comparison length
$$
 M_{\rm path}=\sqrt{(a\theta+l)^2+(.55+b_s v-z_q)^2}.
$$
For the ideal shoulder this is the length of the straight rectangular path in the $(s,u)$ coordinates. At $v\le1.40$ the actual $g$-length of that path is at most the same bound after inserting the actual meridian arclength, which is uniformly arbitrarily close to $b_s v$. The straight path only visits the complete wall and low shoulder. Run the [checker](../scripts/r940_verify_all_two_ended_tangent_extensions_on_the_asymmetric_oval_with_two_corotating_disk_returns.js) with `--corridor`. It uses the same four-variable box, interval estimates and support-line test as the prior proof, now with $M_{\rm path}$. It visits 72,177 nodes, with 448 escape leaves, 35,641 strict supporting-price leaves and zero unresolved. The uniform strict margins absorb the arclength, normal and endpoint differences of the smoothing. Points on the small end circle again escape by the chord-size bound.

   For $1.40\le v\le\pi/2$ there is no active test, so no path through an unpriced collar is needed. Indeed $Z=.55+b_s\sin v-z_q$, $n_q\cdot(q-p)\ge\delta$, and $h_x=p_x-q_x\ge-\delta$ by support at the shoulder generator. Thus $d\sin\alpha+d\sin\beta\ge Z\sin v+\delta(1-\cos v)$. Also $d^2\ge Z^2+\delta^2$. The lower bound on the squared triangle-test norm from the earlier proof is therefore at least
$$
 Z^2+\delta^2+2r\big[Z\sin v+\delta(1-\cos v)\big]+2r^2>1.645>16r^2 .
$$
Use $z_q\le.025$, $r=.318$ and the lower endpoint $v=1.40$ in the increasing factors. The planar spoke and polar-disk mixed pairs also escape exactly as before by vertical separation and the waist support disk.

3. **Pairs in the rigid portion.** Use a virtual smooth closed surface of revolution, with full radius-$.55$ cylinder and both actual smoothed shoulders going to radius-$.230$ plane face disks. It has reach at least $.319$ by the same convex rolling proof. All indicated rigid-hard points, their normals and their relative chords occur on it with the identical frame. Every active bound $U$ is therefore at least the intrinsic distance of the corresponding virtual points. We exhibit a minimizing path on that auxiliary surface whose full length is copied to the real $g$.

   For points within the two narrow spokes, shoulder windows or their vertical walls, both angles lie in $[-.03,.03]$. One can select a shortest curve entirely between the endpoint angles. In the absence of a pole, replace its lifted angular increments by increments monotone between the endpoints, proportional to the original total angular variation and no larger in absolute value. The meridian coordinate is unchanged, so length cannot increase in the metric of revolution. If the curve uses a pole it can instead approach and leave it along endpoint meridians. All these meridians are copied through the indicated true strip.

   Points in a single radius-$.018$ disk have the plane chord inside the copied disk. Points in opposite disks have $d>\sqrt{12}\,r$, so their test is inactive. It remains to join a point of a spoke to a point of the small upper disk; reflection gives the lower case. Activity requires $d<\sqrt{12}\,r$ and hence $z_p>-.234$. There is an explicit route along the same meridian to the top plane and then a straight line to the target, of length less than $1.81$. A minimizing geodesic has Clairaut constant $|c|\le.018$, since it reaches cylindrical radius at most $.018$. Outside that radius its meridian velocity cannot vanish. If it initially travels away from the upper face, it must reach the lower small-radius region before returning; even reaching just the lower face from $p$ and then coming back to the top costs more than $2.37$ by the vertical coordinate alone. Thus its portion up to the first visit to the upper radius-$.219$ disk is directly toward the upper pole, unless it starts inside that disk. In the latter case the entire straight plane chord works.

   For meridian length element $du$ and cylindrical radius $\rho$, its angular variation satisfies
$$
       |d\varphi|=\frac{|c|}{\rho\sqrt{\rho^2-c^2}}\,|du|.
$$
The cylindrical part has length $<.785$ at radius $.55$. The whole shoulder has length $<.505$ and radius at least $.2299$. In the top plane there is at most $.011$ additional radial length before the radius reaches $.219$. Inserting these three upper lengths (even $.795$ for the first) and the respective radius lower bounds $.55,.2299,.219$ gives total angular deviation $<.225$. The initial angle is at most $.03$ in absolute value. The entire outer path therefore stays in the copied rigid angular region $|\varphi|<.255$, and its remaining straight plane segment is in the copied full disk. This proves $d_g\le U$ for the last class.

Since every entire physical map is short, $d_g$ also dominates the physical chords at all times. The abstract metric and its paths are fixed throughout the movie. A lower Lipschitz bound for the free-disk embeddings and a curvature bound on the arbitrary part of $g$ have not been obtained here.