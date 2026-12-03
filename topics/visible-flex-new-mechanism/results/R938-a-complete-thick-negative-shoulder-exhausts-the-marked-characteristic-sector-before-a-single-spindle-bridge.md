# A complete thick negative shoulder exhausts the marked characteristic sector before a single spindle bridge

There is a fixed choice of a whole, exactly isometric spindle shoulder with the following simultaneous properties. It has the transported marking disk required for the static construction, consumes the full angular width of its large-radius circular inlet arc, has both absolute principal curvatures below $3.48$, lies in the world ball of radius $1.209$, and has injective signed material normals for $|d|\le .25$ with strict room. It uses physical radial arclength $0\le s\le .24$ and its lower reflection. It is an alternative to the previously frozen clock. This removes an obstruction to designing the next radial interval. It does not produce the rest of a sphere. [Single-static reduction](R938-a-single-thick-spindle-bridge-with-a-quarter-turn-hairpin-waist-suffices-at-every-phase.md) · [Propagation from the true plateau](R938-a-turning-plateau-can-move-rigidly-on-a-true-negative-shoulder-and-cannot-cross-a-positive-material-annulus.md)

## Inlet and clock

Use $R=2.56/\pi$ and the previously defined smooth, even turning-density window $Q_0(\delta)$ of period $\pi$, viewed at angular distance $\delta\in[0,\pi/2]$ from a transverse axis. Its core is one on $[0,.09]$, its mean is $.21/\pi$, and it is nonincreasing. To leave just this pair of constant arcs choose
$
 Q_e=Q_0+10^{-5}(1-Q_0)\cos^2\delta,\qquad
 \rho=.36+.64Q_e/\langle Q_e\rangle,\qquad \varrho=.36+.64/\langle Q_e\rangle .
$
Outside the plateau $Q_e'<0$ in the open quarter. The waist radius of curvature at turning angle $\theta$ is $R\rho(\theta)$, with normalized true arclength $u$ of period $2\pi$. This is a new physical curve. It has mean $\rho=1$, $.36\le\rho\le\varrho$, $9.92<\varrho<9.94$, and true plateau half-width $.09\varrho$ in $u$. The old and new normalized windows have mean absolute difference below $2\cdot10^{-5}/(.21/\pi)$, by the triangle inequality before and after division by their means. The support function $h(\theta)=R\int_0^\pi \rho(\theta+\xi)\sin\xi\,d\xi/2$ gives a change of the difference of the two axial supports bounded by $R\pi(.64)2\cdot10^{-5}/(.21/\pi)$. The old normalized axial difference exceeds $.942$, so the new physical material half-chord witness exceeds $.766$. Also $.36R\le h\le R(.36+.32\pi)<1.114$. The construction below also works for the original plateau window. That earlier waist has other constant arcs of radius $.36R$ whose characteristic wedges this calculation does not consume. [Original waist and supports](a-broad-turning-mass-plateau-supports-the-entire-marked-quarter-phase-with-both-poles-free.md)

Set $p_*(s)=R[1+(s/R)^4/64]$ and $q_*=\sqrt{p_*''/p_*}$. Choose any fixed smooth nondecreasing cutoff $\chi$ equal to zero up to $s=.005$ and one from $s=.03$. Put $q=(1-\chi)q_*+.46\chi$ up to $.03$, thereafter $q=.46$ through $.24$. This is nondecreasing: $q_*$ increases and is below $.46$ on the transition. Define $p''=q^2p,\ p(0)=R,\ p'(0)=0$. The exact quartic holds on the first open interval, with $p''(0)=0$. Positive-integral comparison with the constant-$.46$ clock gives
$
 R\le p\le R\cosh(.46s)<.823,\qquad 0\le v=p'\le R(.46)\sinh(.46s)<.042.
$
This is one rotational reference $g=ds^2+p^2du^2$.

## True complete shoulder

The published regular quartic inlet applies to the actual positive smooth waist curvature. Its unscaled angular variables $r_+,r_-$ start at $\rho$; indeed $p(0)\ell(0)=1/\rho$, with $\ell$ the inward circumferential second form on the orthonormal frame. Use its diagonal equations in angular time $d\tau=q\,ds$, with $A=\partial_\tau\log(p^2q)\ge0,\ B=pvq,\ B\,d\tau=v\,dv$. Positive comparison gives
$
 .36\le r_\pm\le(1/144-v^2)^{-1/2}<13.91 .
$
The upper comparison uses the weaker initial bound $12$. Continuation through the smooth rise of $q$ also requires a gradient estimate. In the two transport equations, differentiating the left side introduces the products $\pm (r_+)_{u}(r_-)_{u}$. Multiplication by $r_++r_-$ cancels these products exactly with the derivative of that weight along the corresponding characteristic. Thus $(r_++r_-)(r_\pm)_u$ solve a coupled linear transport system with coefficients bounded in terms of $A,B,r_\pm$ on every closed positive-time interval. Grönwall controls the first gradients, after which differentiating the smooth equations controls higher orders. The initial quartic already provides the solution up to the start of that interval. Arbitrarily steep but fixed smooth cutoffs may enlarge the finite Grönwall constant. The integrated space frame and position are periodic by the true inlet and radial compatibility. [Diagonal system, weighted gradients and true frame](R938-an-exact-full-J12-waist-shoulder-with-a-quantified-three-tenths-normal-strip.md)

The actual orthonormal entries with inward orientation are
$
 \ell={2\over p(r_++r_-)},\quad m=q{r_+-r_-\over r_++r_-},\quad
 n=-p''{2r_+r_-\over r_++r_-}.
$
Hence $0<\ell<3.410,\ |m|\le.46,\ -2.43<n\le0$. The positive eigenvalue is at most $(3.410+\sqrt{3.410^2+4(.46)^2})/2<3.48$; the negative one has magnitude at most $2.43+.46=2.89$. Write $T=X_s,\ e=X_u/p,\ \nu=e\times T$ for the outward normal. Then $T_s=-n\nu,\ e_s=-m\nu,\ \nu_s=me+nT$. Initially $T=e_z$ (the vertical unit vector), so $|T_h|\le2.43s,\ |X_h-\gamma|\le2.43s^2/2,\ |X_z|\le s$, with horizontal projection indicated by a subscript $h$. These bounds place both mirror shoulders in $B(1.209)$.

The long plateau supports the same true rigid disk through the quarter-turn on the first quartic subinterval. For its circular comparison at later $s$, the exact characteristic slope is
$
 |du/ds|={\varrho q\over\sqrt{1-\varrho^2v^2}},\qquad
 |\kappa_{\rm rad}|={\varrho p''\over\sqrt{1-\varrho^2v^2}}<1.91 .
$
There is no singular slope on this shoulder. On the final $.21$ alone the integral of the slope exceeds $9.92(.46)(.21)>.958>.09\varrho$. Thus a point on the outer rim cannot have both backward characteristics entirely inside that original circular arc. This exhausts the **forced circular-comparison wedge**, not the full Cauchy problem. All outer traces are those of the actual solution from the entire waist. It does not follow that noncircular states are arbitrary there or that a later positive region is automatically compatible. [Sharp propagation for an exact $C^2$ competitor](../../visible-flex-larger-amplitude/results/R918-a-rigid-shoulder-characteristic-wedge-forces-an-overlong-terminal-cap-chord.md)

## Global normal map of the joined strip

Here $e_z,T_z,\nu_z$ in scalar expressions denote vertical **components**. The angular distance of $T$ to the vertical is bounded by $2.43s$, so $T_z>.83$ and $|\nu_z|\le|T_h|\le.5832$. Initially $e_z=\nu_z=0$. Since $|e_z|\le\int_0^s q\le sq(s)$ and $|m|/|n|\le1/(2pq\cdot .36)$ whenever $q>0$, we obtain
$
 \nu_{z,s}=m e_z+nT_z<0,\qquad |e_z|\le Q|\nu_z|,\qquad Q=.46(.24)=.1104.
$
The first statement uses $.24/(2R\cdot .36)<.41<T_z$; the second integrates $e_{z,s}=-m\nu_z$ using that $|\nu_z|$ is increasing. Put $a=|e_h|>.9978$, so $|e_z|<.065$. Each horizontal ring projection is strictly convex: its tangent has winding one by continuation from the waist and $[e_h,(e_u)_h]=-v\nu_z+p\ell T_z>0$. Let $\widehat e=e_h/a$, let $n_h^*$ be its outward horizontal unit normal, and write $X_h=h n_h^*+b\widehat e$. At a fixed normal azimuth the plane support increases at $h_s=T_h\cdot n_h^*=-\nu_z/a\ge0$. Thus $h\ge.36R>.293$ on every ring, and $|b|\le1.184$ by the horizontal position bound.

At a signed offset $|d|\le.25$ write $Y=X+d\nu$. Its horizontal angular derivative divided by $p(1+d\ell)$ is $e_h+\beta T_h$, with
$
 |\beta|=\left|{dm\over1+d\ell}\right|
 =|d|q\,{|r_+-r_-|\over r_++r_-+2d/p}\le .115 .
$
The cancellation in the last inequality uses $\min(r_+,r_-)\ge.36>.25/R$. In the horizontal frame the $n_h^*,\widehat e$ components are $(T_z/a,-e_z\nu_z/a)$ for $\nu_h$ and $(-\nu_z/a,-e_zT_z/a)$ for $T_h$. For the first interior test set $w=\nu_z^2\le.341$. Then
$
 a\,Y_h\cdot\nu_h
   \ge .293\sqrt{1-(1+Q^2)w}-.25+(.25-1.184Q)w>.027 .
$
The right side is concave and the asserted inequality holds at both endpoints. For the azimuth test, taking the determinant in the same orthonormal frame gives
$
 [Y_h,e_h+\beta T_h]
 =h(a-\beta e_zT_z/a)+dT_z+b\beta\nu_z/a-d\beta e_z.
$
The two terms $dT_z+b\beta\nu_z/a$ are at least $-\sqrt{.25^2+(.115\cdot1.184/.9978)^2}$ since $T_z^2+\nu_z^2\le1$. The entire determinant exceeds
$
 .293(.9978-.115\cdot.065/.9978)
 -\sqrt{.25^2+(.115\cdot1.184/.9978)^2}-.25\cdot.115\cdot.065>.003 .
$
Also $[\nu_h,e_h+\beta T_h]\ge T_z-.115|e_z|>.81$. The full offset area has positive sign since $.25(3.48)<1$. These are the four tests for all points and offsets, with winding one at both rims by homotopy to the waist. Reflection keeps them on the lower side with the increasing vertical material coordinate. The normal theorem proves injectivity for the whole combined strip including distinct materials and distinct offsets. Strict bounds on the compact ranges admit a slightly larger offset than $.25$. This conclusion is about the strip's material normal lines; it does not include the free boundary normal cone. [Global normal injectivity from rim and interior tests](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md)

## Exactly what remains for one fixed complete object

Preserve one genuine positive disk with fixed spherical scale $S=.35$ and receiving radius $P=.21$. A positive $C^2$ profile on the intervening nonpolar material interval can match both $p$-germs: for example use a positive smooth extension of each germ and a smooth convex interpolation equal to the appropriate germ near each end. **Select the resulting profile once.** The actual missing object is an isometric annular immersion on this metric that matches the two physical end frames and positions, leaves the complete closed surface in a ball of radius $1.25$, and has a globally injective normal tube with strict margin above $D/10$, including all cross-piece pairs. A varying family of independently fit profiles would not provide the required numerical refinement. A genuine disk of this radius has material distance at most $.35\arcsin(.6)<.22524$ to its pole. With vertical outward pole normal at height $1.22$, an actual positive disk with $\max|\kappa|<4$ stays below its pole, above $1.22-2(.22524)^2$, and inside $B(1.241)$. Indeed along a unit radial geodesic the outward normal rotates through at most $4(.22524)<\pi/2$. Its vertical coordinate is concave and its second derivative has magnitude below four. Its horizontal radius is at most $.22524$. Every intrinsic shortest arc between two points has length at most $2(.22524)<\pi/4$ and lies in the spherical material disk. The existing short-arc two-ball theorem then gives the disk its own signed normals through radius $.25$. The stated heights also separate the disk normals from all retained shoulder normals and from the opposite disk. These are sufficient receiver conditions. The measured curvature $3.276332$ on the finite middle-phase disk is a candidate for the bound, not its uniform proof. [True two-ball comparison](an-exact-even-single-harmonic-polar-cap-with-variable-gaussian-curvature-and-both-normal-balls.md) · [Returned disk and bridge fields](../notes/R938-nine-fixed-Dirichlet-data-on-one-continuous-meridian-and-five-reclamped-physical-spheres.md)

Once such a bridge and receiver prove the complete sphere conditions on the fixed metric, one static object gives all material phases. The exact waist supplies $.766>.3(2.50)$; the one transported disk and the strict global reach margin supply the image change after one fixed arbitrarily small modification. None of the existing bridge fits proves this last common realization.
