# A fixed material with a complete wide circular shoulder, a small flat return, and a moving eccentric waist

The old R935 material b9aa has less than .023 intrinsic radius gain available from its flat circle to its bridge plateau. Here the full right meridian is designed first in physical distance. It has starting radius .90, length .32 and radius gain greater than .16. This is a different metric. Every proposed time, spatial trial and refinement uses the same new tensor. The noncircular waist, two stationary central disks, physical end folds and the marked solid end caps are the prescribed R937 ones.

## 1. A complete right side and its circumference budget

Put $\ell=8/25,\ e=1/8,\ R=9/10$. For $x=s/\ell\in[0,1]$, directed from the flat circle toward the waist, define $w(x)=S_5(\min(x,1-x)/e)$, with the increasing quintic $S_5(v)=10v^3-15v^4+6v^5$ clipped at its endpoints. Set
$$
 \theta(x)=\frac{\pi}{2(1-e)}\int_0^x w(t)\,dt,\qquad
 r=R+\ell\int_0^x\cos\theta(t)\,dt,\qquad
 z=47/40-\ell\int_0^x\sin\theta(t)\,dt .
$$
This profile is regular, has radial tangent at the flat end, vertical tangent at the bridge end and vanishing meridional second derivative at both ends. Its revolution has first form $ds^2+r^2dp^2$. The principal curvatures in absolute value are at most $\pi/[2(1-e)\ell]<5.62$ and $1/R<1.12$. The turn is monotone and $\theta(1-x)=\pi/2-\theta(x)$. Hence the radial gain and the height loss coincide, with
$$
 \ell/2<\Delta=\ell\int_0^1\cos\theta(t)\,dt<\ell/\sqrt2<.227.
$$
Write $r_1=R+\Delta,\ z_1=47/40-\Delta$. On the entire flat return $D=r$ and $|D_s|=1$. It extends to the physical hard plate before any clock matching is performed.

For the actual zero-control upper spatial shoulder apply the specified planar fold $(x,v,z)\mapsto(C(x),v,z+B(x))$, where $(C',B')=(\cos\alpha,\sin\alpha)$. Continue the constant slopes from $|x|=.75$ along the two outer tails. The flat return remains exactly isometric in the mathematical definition. On the turn, a tangent $(a,b,c)$ has squared length $a^2+b^2+c^2+2\sin\alpha\,ac$ after folding. This gives explicit relative first-form error at most $1/400$ on that whole shoulder. The search pays its nonzero mixed term. The original fold evaluator retains its separate Taylor and binary error. For $\|X\|$ denoting the horizontal norm on a raw section, the waist plus support correction has $\|X\|<1.42$. For the unit-power interpolation in §2 the same bound holds by convexity at each fixed normal angle. For all three input schedules, $\|X\|\le .55+1.127+.04<1.72$; the horizontal fold changes this by less than .001. All heights have absolute value below 1.19 including the raised static caps. Thus even the three-seed conservative bound $D_{\rm body}<4.2$ gives $.03D_{\rm body}<.126$. In the tested range $0\le s\le\pi(.03D_{\rm body})/2$ we have $\theta(s/\ell)\le5.62s<s/(.03D_{\rm body})$ for $s>0$. The radius increase meets the earlier necessary test $D(s)-R\ge \tau\sin(s/\tau)$ even with zero normal-curvature contribution. These bounds on the modeled shoulder leave the full physical reach and the image motion to be measured.

## 2. One angular label, three metric entries, and the hard welds

The remaining material coordinate is $0\le y\le1$, with the same original R937 material angle $p$ registered by arclength at the waist and by polar angle at the top. Write $a=.58,b=.85$. On $a\le y\le b$ take $x=(b-y)/(b-a)$ in §1. On $y\ge b$ use a decreasing radius from .90 to the radius $r_e$ of the actual outer R937 open collar. The positive speed $-r_y$ has value $v_c=\ell/(b-a)$ and derivative zero at $b$. At 1 it has the true old values $v_e=-r_y(1),v'_e=-r_{yy}(1)$ from that collar. Use a constant interior speed, with end windows of widths $1/40$ and $1/2048$. In an end window use $1-S_5(d)$ at normalized distance $d$ from that end to blend into the left constant $v_c$ or the right linear $v_e+v'_e(y-1)$. The sole interior constant is fixed by $\int_b^1(-r_y)\,dy=.90-r_e$. The integrals of $1-S_5(d)$ and $d(1-S_5(d))$ are $1/2$ and $1/7$. This is a radial clock on one fixed flat annulus. The source checks positivity and the hard data.

On $0\le y\le a$ choose the positive height $z(y)$ with prescribed endpoint values $z_0=.26+{\rm START}+{\rm SPAN}\cdot{\rm LEFT}$, $z_1$. Its speed in degree-five Bernstein form has controls $(v_0,v_0,m,m,v_c,v_c)$ where $v_0={\rm SPAN}\cdot{\rm LENGTH}$ is the original initial derivative, and $m=3(z_1-z_0)/a-v_0-v_c>0$. Set $t=(z-z_0)/(z_1-z_0),\ g=S_5(t),\ D=.825+(r_1-.825)g$. On this middle piece freeze
$$
 M_{yy}=z_y^2+(6g_y/5)^2,\qquad M_{yp}=0,\qquad M_{pp}=D^2.
$$
On the turn use $M_{yy}=v_c^2,\ M_{yp}=0,\ M_{pp}=r^2$; on the complete returning disk use $M_{yy}=r_y^2,\ M_{yp}=0,\ M_{pp}=r^2$. The folded hard plate outside the central coordinate, the mirrored half, the waist and the fixed marked grip disks retain their true prescribed metric. The true velocity and acceleration at each seam ensure the two-sided world position and all its first and second traces agree. In particular the two height functions have derivative $v_c$ and second derivative zero at $a$, and the two radii have derivative $-v_c$ and second derivative zero at $b$. The hard R937 inner and outer joins retain their original radial, mixed and angular derivatives. The finite code reports their full six-jet difference.

The signed curvature of the middle metric in its $t$ coordinate is
$$
 -\frac{(r_1-.825)(z_1-z_0)^2 S_5''(t)}
 {D\,[(z_1-z_0)^2+(6S_5'(t)/5)^2]^2}.
$$
It is strictly negative for $0<t<1/2$ and strictly positive for $1/2<t<1$. The right turn has positive interior curvature and total terminal change of radius slope one. The middle part has zero net change of radius slope. The two mirrored halves supply $4\pi$ total Gaussian curvature including the flat shoulders; the compactly supported stationary mark graphs have zero total curvature by their unchanged planar boundary.

For the physical middle seed let $h_W(\theta)=\tfrac12\cos2\theta+\tfrac14(\cos3\theta+\sin3\theta)$ and $\eta=1/80$. At each height use the planar support function $D+\eta(1-g)h_W$, translated by $(.55(1-g^n),0)$, $n=1,2,4$. Invert the one actual arclength primitive
$$
 p=\theta+\eta(1-g)
 \left[-\tfrac34\sin2\theta-\tfrac23(\sin3\theta+1-\cos3\theta)\right]/D .
$$
Its derivative is positive since $D\ge .825$ and $|h_W+h_W''|\le1.5+2\sqrt2$. At fixed true $p$ this produces different radial normal and tangential velocities around the ellipse-like waist. The unbent $G=D^2$ holds by this exact circumference normalization. The actual $E$ and mixed $F$ still depend on $p$. Apply the prescribed fold with its smooth physical-height window, reflect the lower half, and use $p+\beta$ followed by the compensating rigid rotation for each material time $\beta$. The stationary marked disks stay pointwise fixed. Their union has diameter at least $47/20$. The full-shell solver varies this physical seed while keeping the entire target above fixed.

## 3. Hard chords and what the public solve measures

For any curve crossing directly from one end of the free annulus to the other, with angular lift of magnitude at least $\delta\in[0,\pi]$, Minkowski's inequality and $D\ge .80$ give length squared at least $L^2+.80^2\delta^2$. Here
$$
 L\ge\sqrt{(z_1-z_0)^2+(6/5)^2}+.32+(.90-r_e)>1.77 .
$$
The physical endpoint difference has vertical component below .88, using the true hard heights. Its horizontal norm is bounded by $.66+1.65\sin(\delta/2)$ when $\delta$ is the principal endpoint difference. Indeed the noncircular waist differs from its nominal material circle by less than .075, from the arclength formula and $\eta(|h_W|+|h_W'|)$. Include the center shift .55, the difference of hard radii below .026 and the small folded horizontal adjustment. Thus $1.77^2+.80^2\delta^2$ suffices for the true squared chord across every direct angular class. The supplied rational comparison splits $[0,3.2]$ in intervals of length $1/40$, with the degree-five upper sine Taylor polynomial on each upper endpoint. This addresses direct hard chords, and gives no general upper bound for other distance or curvature obstructions.

The solver freezes the mathematical descriptor before selecting the three translation schedules. It uses a single shared finite $C^2$ piecewise quintic position table as numerical evaluation of the right meridian. Both finite coordinate derivatives and its numerical metric are computed from that same table, and a separately doubled panel table reports all position/first/second differences. This comparison does not certify continuum roundoff. The core isocircumference, squared-speed, and cross terms are separately reported for the whole retained physical world on three material/phase grids. Curvature, both ordered tangent-ball inequalities, welded faces, hard stationary components, and the two directions of full-image distance are sampled on those worlds. The two step-selection grids receive all regular two-dimensional clamped Cartesian shape columns. The third grid is held out. A failed physical trial does not replace a feasible incumbent. Continuous isometry, global embedded reach, and macroscopic distance must still be obtained for a qualifying family.
