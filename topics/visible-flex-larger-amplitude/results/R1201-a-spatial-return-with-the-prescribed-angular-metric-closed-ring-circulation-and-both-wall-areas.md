# R1201. A spatial return with the prescribed angular metric, closed-ring circulation and both wall areas

2026-11-30 UTC. Keep the original R1199 material sphere and its single metric $g=F_{90}^*e$. The following family keeps the two entire disk images, their marked positions and both seam jets from that construction. The complete wall has its exact angular metric. Its upper and lower halves separately have their prescribed areas, and the circulation of the mixed entry is exact on every material ring. Every full transverse meridian lying over an active vertical edge is a genuinely spatial curve at each positive phase. Neither its unaveraged mixed entry nor its transverse speed has been identified with the prescribed function. We also locate the precise point at which whole-ring rigid controls fail to correct the mixed entry.

The comparison remains globally embedded. Its original diameter, grip, held-frame distance and strict Euclidean-quotient separation are certified below. The all-phase signed tube estimate on this changed wall is positive with an explicit constant. Only a neighborhood of the initial phase is shown to retain the required $.1D_0$ thickness. The larger R1199 tubular bound belongs to its own return.

## 1. One initial sphere, one angular metric

Use the full footprint, functions and sign convention of R1199. In particular $\Omega$ is the $.834$ by $.986$ rectangle with four $.003$ convex corner transitions, $\rho$ is even on the six R1193 pulse cells, $0\le\rho\le.0162$, $\int\rho<.00226$, and the taper $a$ depends on $x$. Set $b_0=-a^2/2$, $c=90(1+t)$, $\lambda=90/c$, $A_c=b_0/c=\lambda A_{90}$ and $Z_c'=\sqrt{1-(A'_c)^2}$. Write $T_c,N_c,\Gamma_c$ for the actual carrier with $\Gamma'_c=T_c,\ T'_c=c\rho N_c,\ N'_c=-c\rho T_c$. Its total rotation is below .407. The symbols $q(u),z(u)$ below denote the *original* R1199 profile at $c=90$. No time-dependent meridian shelf is used here. Its station is $0\le u\le2L$, $L<.917$, $h=.58$, and
$$
 (q')^2+(z')^2=1,\quad z(0)=0,\quad z(L)=-h,\quad z(2L)=-2h.
$$
The function $z$ decreases strictly in the interior; $z'=z''=0$ at the two rims. The meridian has nonzero curvature arbitrarily near either rim, with $q'(0)=1$ and $q'(2L)=-1$.

Take the fixed carrier consisting of the two footprint disks at heights $0,-2h$ and its original side $(x,y)=p(s)+q(u)n(s),\ z=z(u)$ with $s$ increasing arclength on $\partial\Omega$. Define first the position without the correction
$$
 C_c(x,y,z)=\big(Z_c(x),\,\Gamma_c(y)+(A_c(x)+\lambda z)N_c(y)\big).
 \tag{1}
$$
In the last two world coordinates the $y$ derivative is $\Lambda T_c$, where $\Lambda=1-90\rho(A_{90}+z)$, independent of $c$. At $c=90$ this is exactly the old whole sphere. Its current top and bottom caps agree identically with the two R1199 moulding caps at every $c$. For an arbitrary wall ring the angle vector of (1) has squared length
$$
 B^2=x_s^2+\Lambda^2y_s^2;
$$
it is the same at phase zero. On the old side $\rho\,y_u=0$ and $A'_{90}x_u=0$ by the actual four straight sides and their corner positions. Put $f_0=A'_{90}x_s z'$, so that $\oint f_0\,ds=0$. The three entries of (1) in order $ss,su,uu$ are exactly
$$
 B^2,\qquad \lambda^2 f_0,\qquad 1-(1-\lambda^2)(z')^2.
 \tag{2}
$$
Every physical ring closes, including all four corner arcs. Its length is explicitly
$$
 P_\Omega+2\pi q(u)-2(90)z(u)\int_{\mathbb R}\rho .
 \tag{3}
$$
Outside the two active straight sides one integrates $1+\kappa_\Omega q$. The two active sides add equal integrals of $-90z\rho$. We use $3.5<P_\Omega\le3.64$ and $\oint B\,ds<7.76$.

The square of the original area density minus the square of that of (1), divided by $B^2$, is
$$
 (1-\lambda^2)(z')^2
 \left[1-(1+\lambda^2)(A'_{90})^2x_s^2/B^2\right].                \tag{4}
$$
In the taper on the straight end $B=1,|x_s|=1$; elsewhere the second term vanishes. Thus (4) is positive whenever $\lambda<1$ and $z'\ne0$. Both uncorrected area densities are at most $B$. Integrating their difference over each half wall gives a loss exceeding $.63(1-\lambda^2)$: indeed $\int_{\rm half}(z')^2du\ge h^2/L>.366$, and $(1-2(.049)^2)(3.5)(.366)/2>.63$.

## 2. Two exact area roots with fixed boundary position and jets

At each $z$ translate the *entire* ring in world coordinates by
$$
 d_c(z)e_x+\epsilon(1-\lambda^2)j(z)(0,T_+),\qquad \epsilon=10^{-6},
 \tag{5}
$$
where $T_+$ is the unit director of the positive affine tail for that phase. The second summand is an actual spatial displacement. Take for instance $j(z)=(1-((z+.29)/.08)^2)^3_+$ on $|z+.29|\le.08$ and zero outside. It is $C^2$, nonzero, and $|j|\le1,\ |j'|\le75,\ |j''|\le5000$. It vanishes at both disks and the equator. The axial displacement on each of $[-h,0]$ and $[-2h,-h]$ has its own scalar coefficient $\alpha$ and is $d_c(z)=\alpha p(z)$. To define $p$, rescale each interval increasingly to $[0,1]$. Let $p'(z)$ ramp from zero to one by cubic smoothstep over $[0,.04]$, stay one through $.46$, then ramp back to zero at $.50$. On the other half-period take its negative translate. Integrate from the lower interval endpoint. Then $p,p',p''$ vanish at both endpoints, $|p'|\le1,\ |p''|\le1.5/(.04h)$ and $\int_{\rm half}|p'|\,|dz|\ge.84h$.

The actual full map is (1) plus (5) on the initial carrier, with the same formula on the disks at their constant endpoint heights. It is thus a single Cartesian position. Its values and all marked space jets through order two at either lip are those of the corresponding disk continuation: the two physical $u$-jets $z',z''$ vanish there, and $q',q''$ have their prescribed planar traces. The two independent response functions join through two jets also at $-h$. Since (5) is constant around each ring, its squared angular speed remains exactly $B^2$.

For one half let $\mathcal A_c(\alpha)$ be the area of this actual piece computed as the integral of the world cross product norm. It is convex in $\alpha$. Reflection of $x$ interchanges the two straight sides, sends the axial displacement to its negative, and preserves the other displacement and the absolute area; hence the function is even. It is strictly convex on each finite interval. For example on the positive-tail subinterval of either straight $x$ side the angle tangent is parallel to $T_+$. The infinitesimal area per unit angle length as a function of $\alpha$ is
$$
 \sqrt{(\pm q'+\alpha p'(z)z')^2+\lambda^2(z')^2}.
$$
It is strictly convex on an open subset with $p'z'\ne0$. The remaining contributions are convex and cannot cancel this strictness.

At $\alpha=0$ the small second displacement increases the half area above its value from (1) by at most
$$
 7.76\,\epsilon(1-\lambda^2)75h < .00034(1-\lambda^2).
$$
Together with (4) this gives a strict initial deficit. At $\alpha=8$, sum the contributions from the two opposite vertical sides. Their angle lengths per unit footprint arclength are $\Lambda\ge1$. The magnitude of the projection of the transverse velocity onto $e_x$ suffices since the angle tangent there is perpendicular to $e_x$. The elementary inequality $|b+d|+|-b+d|\ge2|d|$ gives
$$
 \mathcal A_c(8)\ge 2(.980)(8)(.84)h>7.63 .
$$
Each original half has area below $7.76L<7.12$. Consequently at each positive phase the unique positive root of $\mathcal A_c(\alpha)=\mathcal A_{90}(0)$ lies strictly between zero and eight. At $c=90$ the root is zero by evenness and strict convexity. Uniform boundedness and continuity of the compact-domain area integral give continuity of both root functions on the full closed time interval, including the zero root. This construction uses no time differentiability there. It gives a strong $C^2$ position family, with real upper and lower cap registrations unchanged.

The circulation has a stronger conclusion than the area integral. Writing $D(z)$ for (5),
$$
 g_{su}=\lambda^2 f_0+C_{c,s}\cdot D'(z)z',\qquad
 \oint g_{su}\,ds=0=\oint g_{su}(0)\,ds                              \tag{6}
$$
where on the right $0$ denotes the initial phase. Both identities hold for every $u$: $\oint f_0 ds=0$ and the other integral is the scalar product with the closed-circle position period. Nothing here asserts equality of $g_{su}$ pointwise. The actual $g_{uu}$ is the squared norm of $C_{c,u}+D'z'$, without a renormalization.

On a true straight vertical side at fixed active $y$, the unperturbed meridian and its axial displacement lie in $(e_x,N_c(y))$. There is a curved subarc outside the support of $j$ that determines this plane: near the upper lip $z$ is nonzero inside and has zero first derivative at the lip whereas the $x$ coordinate has nonzero tangential derivative there; a straight arc with that tangent would have constant $z$. Now $(0,T_+)$ has component along $(0,T_c(y))$ at least $\cos(.407)>0$. At any point of that meridian where $j\ne0$, the extra term in (5) leaves the plane. This proves nonplanarity of each full such meridian at every positive phase.

## 3. Embedding, signed distance and geometry

The initial position is exactly $F_{90}$. Thus its diameter is below $2.63$ and the pointwise fixed registered grip has diameter above $.616$. Both closed disks agree with R1199 at all times. The support proof for held distance holds verbatim for the entire wall: both summands (5) are perpendicular to the fixed grip normal after registration. The same initial bottom point therefore lies at least $.58$ from the full final image. The original maximal absolute principal curvature was below $1.9$. On the final upper disk at any $|x|>.395$ in the interior and an active $y$ pulse plateau, one principal curvature has magnitude $180(.0162)=2.916$. No global Euclidean motion, including a reflection, identifies these closed images. The compactness argument of R1199 gives positive quotient distance.

Here are explicit global bounds for the changed signed tube. Work before the harmless registration. In (1) with the axial displacement only put $s_*=A_c(x)+\lambda z\le0$. For two raw points in the box with $-2h\le z\le0$ let $\Delta v$ be the difference in the two world components of $\Gamma(y)+s_*N(y)$. Subtract first at fixed $s_*$ and then at the second ordinate. Projection onto that second tangent gives $|\Delta y|\le|\Delta v|/\cos(.407)$. Projection onto the second normal similarly gives $|\Delta s_*|\le(1+\tan(.407))|\Delta v|<1.44|\Delta v|$. The argument uses that the fixed-$s_*$ arc has tangent directions varying by at most .407, with speed $1-c\rho s_*\ge1$ everywhere.

The first world-coordinate difference is $\Delta X=\overline{Z'}\Delta x+\overline{d'}\Delta z$ and $\Delta s_*=\overline{A'}\Delta x+\lambda\Delta z$, where the bars are actual secant slopes. Since $|\overline{d'}|\le8,\ |\overline{A'}|/\lambda<.049,\ \overline{Z'}>.9988$, the elimination denominator $\overline{Z'}-\overline{d'}\,\overline{A'}/\lambda$ exceeds .606. It follows that $|\Delta x|<40|(\Delta X,\Delta v)|$ and $|\Delta z|<4.9|(\Delta X,\Delta v)|$, using also $1/\lambda\le2$. The Euclidean norm of all three raw differences is below $41|(\Delta X,\Delta v)|$. The remaining displacement in (5) has Lipschitz constant at most $.000075$, so the whole ambient formula has true lower chord ratio greater than $1/42$ on this box. This proves injectivity on the whole carrier and regularity in its charts.

Uniform derivative bounds suffice for an explicit, conservative tube. The full ambient derivative has norm below 9 by its column norms $1,\ 1+104.9(.0162)<2.70,\ \sqrt{8^2+1}+.000075$. The Hessian has norm below 700. Indeed $|\rho'|\le .0324/[.0615(.468)]<1.13$, $|s_*|c\le104.9$, so the $yy$ second partial is below $104.9(1.13)+2.70(2.916)<127$. The $zz$ entry is below $8(1.5)/(.04h)+.005<518$, $xx$ below $1.39$, $xy$ below $.15$, $yz$ below $1.46$, and $xz=0$. These bounds hold on the whole convex raw box, including the two response-function joins. The original *unbent* carrier has signed tube of radius at least $h/1.022$ by R1199 §4. For chord $w$ between any two points of it, Taylor's formula about the first point bounds the distance of the physical chord from the physical tangent plane by
$$
 9\,\operatorname{dist}(w,T_{\rm raw})+700|w|^2/2
 \le (9(1.022)/h+700)|w|^2/2 .
$$
Since the physical chord is at least $|w|/42$, the signed tangent-ball inequality gives reach at least $1/[42^2(9(1.022)/h+700)]>7.8\,10^{-7}$. This is a spatial length, not a metric error. It includes opposite sides and different charts. Equivalently, either open tangent ball of that radius misses the rest of the physical image. A nearest-point argument then gives uniqueness of the normal projection below that radius.

The initial reach bound $.265$ exceeds $.1D_0$. It persists with a strict smaller margin for some positive time: the normal map at the initial phase on any compact strip $|v|\le r<.265$ is an injective immersion and a $C^1$ embedding; compactness and its local inverse estimates preserve this under small $C^1$ changes of the normal map. The strong $C^2$ time continuity proved above supplies those changes. The explicit all-phase bound is much weaker. We have not shown the large all-phase thickness criterion after the area corrections.

## 4. Why rigid motions of these marked rings cannot finish the mixed row

Allow any smooth rotation and translation of each marked physical curve $C_c(\cdot,u)$ independently as $u$ varies. Fix a station with $z'\ne0$. In its moving frame the extra mixed entry is the scalar product of $C_{c,s}$ with $V+\omega\times C_c$. On the two opposite straight sides both old and new uncorrected mixed entries vanish. At each common active ordinate $y$ the angle tangent is a nonzero scalar multiple of $(0,T_c(y))$, with opposite perimeter orientations. Subtracting the two required zero equations uses the nonzero separation along $e_x$ between their positions. It gives $(\omega\times e_x)\cdot(0,T_c(y))=0$ for every active $y$. Since the directors span the last plane, $\omega$ is parallel to $e_x$.

It remains that a planar rigid velocity $V_{yz}+\omega_x J U$ be perpendicular to $U'(y)$ on the nonstraight plane curve $U(y)=\Gamma_c(y)+\lambda zN_c(y)$. Its regularity follows from $\Lambda\ge1$. If $\omega_x\ne0$, the equation says that $U'$ is parallel to $U-O$ for the single planar center $O$ of that velocity. On an interval away from $O$ the argument of $U-O$ is therefore constant. This contradicts the positive curvature of an actual pulse interval. Hence $\omega=0$, and $V_{yz}=0$ follows from the spanning tangents. On the straight horizontal end at an $x$ outside the taper, the tangent is parallel to $e_x$ and both desired mixed entries are zero; it forces $V_x=0$. At a true taper point the uncorrected difference is $(\lambda^2-1)A'_{90}x_s z'\ne0$. This is a contradiction.

The argument fixes the material marks on the rings. Beyond this class one can change their spatial shapes or their actual material matching. The per-ring circulation, the two area roots and the exact angular entry above impose useful target equations on that problem. They do not solve its two remaining local Gram equations or establish one-part-per-million convergence.
