# A larger turning-density waist pays the material amplitude of every sufficiently thick completion

**There is a new exactly registered negative-curvature shoulder with a closed signed normal strip through $r=.34$, an open patch that can travel through the full quarter phase, and a waist displacement greater than $1.1534$ after every Euclidean registration. Any thick closed completion retaining this waist already has enough material amplitude.** The waist contains an unchanged geodesic normal curvature $1/.37$. Thus $\operatorname{reach}\ge D/10$ forces $D\le3.70$, and $.3D\le1.11$. The construction below supplies both reflected shoulders on their actual common metric. Constructing the rest of one thick closed near-isometric surface on a fixed complete metric is still open.

## The waist and its material marks

Take $R=117/100$, $d=37/100$ and $b=d/R=37/117$. Use the smooth even $\pi$-periodic turning window of the [relieved negative shoulder](R938-a-complete-thick-negative-shoulder-exhausts-the-marked-characteristic-sector-before-a-single-spindle-bridge.md). Explicitly, $\delta$ is the angular distance from the transverse axis, $0\le\delta\le\pi/2$. The smooth step $\chi(t)$ equals zero for $t\le0$, one for $t\ge1$, and $[1+\exp(1/t-1/(1-t))]^{-1}$ in between. Set
$$
 Q_0=1-\chi((\delta-.09)/.03),\quad
 f=.12\cos^{128}\delta+.004\cos^4\delta,\quad
 Q=Q_0+(1-Q_0)f,\quad \mu=\langle Q\rangle .
$$
The actual radius of curvature at turning angle $\theta$ is $R\rho(\theta)$, where $\rho=b+(1-b)Q/\mu$. The waist has perimeter $2\pi R$, and $u$ is its arclength divided by $R$. The tangent and outward normal are $(-\sin\theta,\cos\theta,0)$ and $(\cos\theta,\sin\theta,0)$. The common center is fixed by the half-turn and both vertical reflections. The old window estimates depend only on $Q$, so
$$
 .21/\pi\le\mu<.074,\qquad
 \frac{\langle(\cos\delta-\sin\delta)Q\rangle}{\mu}>.9370-.0191.
$$
With $A,B$ the long and short axial supports of the actual waist, its support integral gives
$$
 A-B=(R-d)\frac{\pi}{2}
        \frac{\langle(\cos\delta-\sin\delta)Q\rangle}{\mu}>1.1534 .
$$
The waist quarter phase exchanges its two diametrical pairs. Their lengths differ by $2(A-B)$, giving the claimed lower bound on the maximum material discrepancy after any single Euclidean registration, reflections included. At the long axis $Q=0$ and the waist curvature radius is exactly $d$. The fixed transverse tangent there is vertical, so the spatial waist acceleration is normal to the surface. Every $C^2$ closed carrier agreeing with this hard two-jet has reach at most $d$. This last statement also applies to near-isometric refinements retaining the exact hard patch. It follows from the focal bound, without a derivative estimate for their metric error. If the local moving mark is supported off the waist, its four marked waist positions and its curvature witness remain unchanged at every phase.

## The new physical radial clock

Let the two hemispheres use opposite vertical directions at their common waist, and write $s$ for physical arclength heading into either hemisphere. For $0\le s\le .30$ define $p(0)=R$, $p'(0)=0$, $p''=q^2p$. On $[0,.005]$ use $p_*(s)=R[1+(s/R)^4/64]$, $q_*=\sqrt{p_*''/p_*}$. Blend $q_*$ with $.22$ by the same smooth step on $[.005,.03]$ and then keep $q=.22$. The curvature is $K=-q^2$ and the first form is $ds^2+p(s)^2du^2$. Since $q_*$ is increasing and below $.22$ on the transition, $q$ is nondecreasing. Positive comparison gives
$$
 R\le p(s)\le R\cosh(.22s)<1.173,\qquad
 0\le v=p'(s)\le .22R\sinh(.22s)<.01701 .
$$
The true periodic jet for the regular quartic inlet exists for any smooth positive turning density. In $d\tau=q\,ds$, the two diagonal variables $r_\pm$ start at $\rho$. Their coupled transport equations have mixing coefficient $\partial_\tau\log(p^2q)\ge0$ and cubic coefficient $pvq$, whose integral is $v^2/2$. With $\rho_*=b+(1-b)/\mu<10.546$, comparison yields
$$
 b\le r_\pm\le(1/10.546^2-.01701^2)^{-1/2}<10.73 .
$$
The weighted angular derivative equations are linear with bounded coefficients on every positive-time compact subinterval. Starting from the regular quartic interval gives continuation through all of $[0,.30]$, with periodic frame and position. This is the same comparison and regularity argument as the [periodic diagonal Cauchy construction](R938-an-exact-full-J12-waist-shoulder-with-a-quantified-three-tenths-normal-strip.md), applied here with the new initial data and physical clock.

For $T=X_s$, $e=X_u/p$ and the outward normal $\nu=e\times T$, use the coefficients $\ell,m,n$ of $d\nu$. The diagonal formulas and conventions give
$$
 0<\ell=\frac{2}{p(r_++r_-)}\le1/d,\quad
 m=q\frac{r_+-r_-}{r_++r_-},\quad
 n=-p''\frac{2r_+r_-}{r_++r_-}.
$$
Consequently $|m|\le.22$, $|n|<.610$, and every absolute principal curvature is below $2.722$. For the upper eigenvalue use $(1/d+\sqrt{d^{-2}+4(.22)^2})/2$; the negative eigenvalue has magnitude below $.610+.22$. At $s=0$ the radial and mixed second forms vanish, so the joined reflected position has the true waist two-jet.

The constant-density circular arcs have normalized width $.18\rho_*>1.71>\pi/2$. On a sufficiently short positive open portion of the quartic inlet their hyperbolic characteristic domains still contain an open arc wider than $\pi/2$. There the true solution agrees with the circular comparison at the same physical labels. Angular translation on a compact subpatch through the full phase is an actual ambient rotation. A fixed small mark can be supported above the waist and transported inside this open patch. The proof uses small positive $s$ only. The free cap receives no Cauchy or symmetry constraint from the edge of this circular patch. [Propagation of a marked circular sector](R938-a-turning-plateau-can-move-rigidly-on-a-true-negative-shoulder-and-cannot-cross-a-positive-material-annulus.md)

## Global signed normal coordinates on both shoulders

The angular distance of $T$ from $e_z$ is at most $.610s$. On the upper side $T_z>.983$, $|\nu_z|<.1831$. Since $e_s=-m\nu$ and $\nu_s=me+nT$, one has $|e_z|\le s q(s)$. For $s>0$, $|m/n|\le1/(2pqb)$ and $.30/(2d)<.406<T_z$, hence $\nu_{z,s}<0$. Integrating again gives $|e_z|\le .066|\nu_z|<.0121$, and $a=|e_h|>.9999$. A subscript $h$ here denotes horizontal projection. Every projected ring is strictly convex, since $[e_h,(e_u)_h]=-v\nu_z+p\ell T_z>0$ and the winding is one. At fixed normal direction the horizontal support increases at rate $-\nu_z/a\ge0$. Write $X_h=h n_h^*+c\widehat e$ in its horizontal normal and unit tangent. Thus $h\ge d$, and
$$
 |\gamma|\le d+(R-d)\pi/2,\qquad
 |c|\le|X_h|\le d+(R-d)\pi/2+.610(.30)^2/2<1.655.
$$
This proves $|X|<1.683<5(.34)$ throughout the hard pieces.

Write $Y=X+t\nu$, $|t|\le .34$. The derivative $Y_{u,h}/[p(1+t\ell)]$ is $V=e_h+\eta T_h$ with
$$
 |\eta|=\frac{|t|q|r_+-r_-|}{r_++r_-+2t/p}\le.0748 .
$$
Indeed $\min(r_+,r_-)\ge b>.34/R$. The positive factor $1+t\ell$ retains the orientation. The four tests for the joined strip follow from the preceding explicit constants.

1. The scalar $aY_h\cdot\nu_h$ exceeds $.37(.983)-1.655(.0121)(.1831)-.34>.019$.
2. The horizontal determinant is $[Y_h,V]=h(a-\eta e_zT_z/a)+tT_z+c\eta\nu_z/a-t\eta e_z$. Using $T_z^2+\nu_z^2\le1$ gives the lower bound
$$
 .37(.9999-.0748(.0121)/.9999)
 -\sqrt{.34^2+(.0748(1.655)/.9999)^2}-.34(.0748)(.0121)>.007 .
$$
3. The determinant $[\nu_h,V]\ge T_z-.0748|e_z|>.982$.
4. The signed offset area is positive because $.34(2.722)<1$.

All bounds are strict on the closed signed interval. Reflection gives the same tests for the lower half using the upward-oriented coordinate on the combined strip. The degree at the two rims is one. The [global normal injectivity theorem](R938-two-interior-normal-tests-suffice-with-rim-data-and-one-support-inequality-closes-the-sphere.md) now gives one-to-one signed material normal coordinates, also for unequal offsets of distinct material points, through the closed interval $[-.34,.34]$. Compactness and the strict inequalities allow a slightly larger interval. This bound describes the hard strip's perpendicular normals. Testing all pairs involving a new cap, its own normal map, its metric and the joined surface's actual diameter remains necessary.

The radial clock, the physical turning distribution and the requested normal radius have all changed relative to the $.24$ shoulder. Uniform scaling of that earlier carrier preserves its normalized floor $.36$ and its dimensionless curvature profile; it cannot give this input.
