# Spatial rigid sweeps and sliding closed geodesics force ambient motion, but flexing meridians give a binormal flow

**Proved.** Suppose an immersed band has coordinates $(s,v)$ with $|X_s|=1$ and
$$
                      X_s\cdot X_v=F(s),\qquad |X_v|^2=G(s).
$$
This is the angular isometry condition, with the meridians parametrized by arclength. No axis, plane, or intersection pattern is imposed on the space curves $X(\cdot,v)$.

1. If all marked meridians are rigid copies of one nonlinear curve, the sweep is a single ambient one-parameter Euclidean motion. This holds at $C^2$ and does not require geodesic meridians.
2. For closed geodesic meridians of an embedded torus, assume $C^3$ regularity and permit independent sliding of their arclength origins in the congruences. Even then, if the images are congruent, the angular sweep is ambient.
3. For genuinely bending geodesic meridians there is a converse description by a variable-speed binormal flow. The two intrinsic functions become prescribed speeds. We give the frame system including at inflections and the scalar system away from them. It retains an explicit pair of period conditions.

The first two statements rule out getting a new angular mechanism just by carrying the same space section around. In a periodic angular coordinate an ambient sweep is a rotation after an overall rigid change, so its marked motion has zero displacement after rigid alignment. A separate perturbation that barely changes the positions will also give only small marked displacement on that part.

## Marked spatial meridians

Write
$$
                  X(s,v)=a(v)+R(v)Y(s)
$$
with $R(v)$ orthogonal. Locally one may choose $a,R$ differentiably from the images of a fixed noncollinear triple, using orthonormal frames from its two differences. In the nonplanar case a fourth point fixes the remaining discrete choice, constant by continuity. In the planar case either consistent choice works.

The body velocity is a Killing field $W_v(y)=b(v)+c(v)\times y$ so that $X_v=R W_v(Y)$. With $T=Y'$ one has
$$
       W_v(Y)\cdot T=F,\qquad W_v(Y)\cdot T'=F',\qquad |W_v(Y)|^2=G .
$$
The middle equation follows by differentiation since $(c\times T)\cdot T=0$. At every mark with $T'\ne0$ only a sign is left undetermined, and continuity fixes it. Thus $W_v$ agrees with a single field on a curved subarc. Three noncollinear points determine a Killing field. The body velocity is constant and integration gives the asserted ambient motion. Constancy persists around the parameter circle by overlap. On a closed surface of revolution type with regular poles one may apply this argument on its open cylinder, since a straight meridian cannot connect two fixed endpoints in a regular angular sweep.

## Sliding labels on closed geodesics

Use a common period $P$ in $s$. Geodesicity gives $F'=0$ by taking $X_{ss}\cdot X_v$. The new representation is
$$
              X(s,v)=a(v)+R(v)Y(s+\sigma(v)),\qquad
              w(s)=\sqrt{G(s)-F^2}>0 .
$$
If the section is a round circle its slide can be absorbed in $R$. Otherwise a differentiable choice is possible locally for congruent embedded images even when one starts without chosen slides. To see this, use the action of Euclidean motions and circle isometries of the parameter on the single arclength curve. Its infinitesimal kernel consists of $W(Y)+\gamma T=0$. If $\gamma\ne0$ the curve is a compact orbit of an ambient one-parameter group, hence a circle. If $\gamma=0$ the nonlinear curve forces $W=0$. With trivial kernel choose seven scalar evaluations at finitely many marks giving invertible differential, by finite-dimensional linear algebra. The inverse function theorem supplies the local group coordinates. Every nearby orbit member has a representative in this neighborhood, since for a convergent sequence the translations stay bounded, and the orthogonal and parameter groups are compact. A limit representative at the base member can be removed by its stabilizer. This proves the local choice, with any parameter reversal first absorbed into $Y$.

In the variable $t=s+\sigma(v)$, every $W_v$ belongs to the vector space
$$
                  \mathcal L=\{W: W(Y)\cdot T\text{ is constant}\},
$$
since the constant is $F-\sigma'$. Its tangentially orthogonal component has length $w(t-\sigma)$ and is orthogonal also to $T'$.

First consider a nonplanar $Y$. On an arc with curvature $\kappa>0$ and Frenet torsion $\tau\ne0$, the subspace with $W(Y)\cdot T=0$ has dimension at most one. In fact $W(Y)=\phi B$ with $B$ the Frenet binormal. Differentiating gives
$$
 c\cdot N=-\phi',\qquad c\cdot B=-\phi\tau,\qquad
                    (\phi\,c\cdot B)'=0
$$
where $N$ is the Frenet principal normal. Thus $\phi^2\tau$ is constant, and evaluation at a point is injective on this subspace since zero value forces the field to vanish on the whole arc. No derivative of torsion is used. If no such arc exists, use instead any arc of positive curvature. There the curve is planar and $W(Y)$ lies along its fixed binormal. A perpendicular field on the full curve has constant $W(Y)\cdot c=b\cdot c$. If the curve has a nonplanar collection of such arcs, the next argument handles even a change of osculating plane through straight subintervals.

Indeed a field of zero tangential component satisfies $c\cdot B=0$ on every such planar arc. If two arc planes have independent normals, $c$ lies in a fixed line. For fixed $c$ the translation $b$ is unique because a pure translation would have to be parallel to both normals. This again gives dimension at most one. If all arc planes are parallel the tangent always belongs to their common direction plane, first on the curved set, then by continuity on its closure, and on any remaining straight intervals by constancy there. That would make $Y$ planar. In all nonplanar cases $\dim\mathcal L\le2$.

Suppose the slide is nonconstant on a local parameter interval. The translates $w^2(t-\sigma)$ lie in the span of the finitely many products of components of the restricted fields and their tangent projections. Thus $w^2$ is a trigonometric polynomial. In fact if a periodic function has translates over an interval lying in dimension $d$, it has at most $d$ nonzero complex Fourier coefficients. Testing any $d+1$ such coefficients would give the same number of distinct, linearly independent exponentials of the shift. On any open straight subarc the squared perpendicular velocity of a Killing field is a polynomial in arclength of degree at most two. Hence in that case periodicity and analytic continuation already imply $w$ constant. Otherwise curved points are dense. On those points the perpendicular velocities all lie on the same line. Choose its oriented unit vector by the perpendicular velocity at one reference parameter. This choice extends continuously to the full curve because $w>0$. Continuity in $v$ fixes the sign everywhere. Taking scalar products with this unit field, the translates of $w$ themselves lie in dimension at most two in the nonplanar case. Since a positive nonconstant real function requires at least the mean and a pair of nonzero frequencies, this again forces $w$ constant.

For a planar section split the field into in-plane and perpendicular components. On every curved arc the in-plane part is a constant multiple of $T$. If that constant were nonzero, the in-plane field, itself a plane Killing field, would make the signed curvature constant and nonzero on each such arc by differentiation. Continuity then gives the same curvature everywhere, a round circle. Thus only perpendicular fields remain, and their signed components are affine functions of the two plane coordinates of $Y$. The translates of $w$ lie in the span of these two coordinates and one. Nonconstant $w$ would force precisely these three dimensions, the span of the mean and a sine and cosine pair. Then the two coordinates themselves lie in this same space. Arclength parametrization forces their two harmonic vectors to be perpendicular and of equal length, again a circle.

Constant $w$ with constant $F$ gives a flat metric, impossible on a compact immersed surface in three-space. For instance at a farthest point from a fixed origin the second derivative test in every tangent direction makes the second form definite. Hence a nonconstant slide is impossible for this torus, and locally constant slides reduce to the marked argument. On overlapping intervals the rigid generators agree by the same three-point test along the common section.

## What genuinely changing meridians must do

For geodesic meridians let $F$ be the constant shear and $w=\sqrt{G-F^2}$. On the open coordinate cylinder take
$$
 T=X_s,\qquad P=(X_v-FT)/w,\qquad N=T\times P .
$$
Use the signed normal acceleration convention here, with $T_s=kN$, $P_s=mN$. The complete frame equations are
$$
 \begin{aligned}
 N_s&=-kT-mP,\\
 T_v&=w'P+(Fk+wm)N,\\
 P_v&=-w'T+(Fm+wn)N,\\
 N_v&=-(Fk+wm)T-(Fm+wn)P .
 \end{aligned}
$$
Equality of mixed derivatives gives, with $\mathcal D=\partial_v-F\partial_s$,
$$
 \mathcal D k=w m_s+2w'm,\qquad
 \mathcal D m=w n_s+w'(n-k),\qquad
                  kn-m^2=-w''/w .                                           \tag{1}
$$
These are also sufficient on a simply connected strip with smooth data, by integration of the compatible frame and the position one-form $T\,ds+(FT+wP)\,dv$. For a torus one must check both period generators. Along each, both the rotation of the frame and the position increment have to close, and together those checks are sufficient for periodic immersion by uniqueness of the integrated equations. At an ordinary point of nonzero meridian curvature $P$ is the Frenet binormal up to sign. The velocity after subtracting the constant slide is exactly that binormal with speed $w(s)$, a prescribed **spatially varying** speed. Conversely the velocity formula on a family of arclength curves gives these same three metric entries directly. The displayed frame formulation remains applicable at $k=0$.

Where $k\ne0$ the scalar variables $U=wk,\ V=w^2m$ reduce (1) to
$$
 \mathcal D U=V_s,\qquad
 \mathcal D V=w^2\partial_s\left(\frac{V^2/w^2-w w''}{U}\right)-w w'U .
$$
This uses $wn=(V^2/w^2-ww'')/U$. On a periodic meridian $\int U\,ds$ is independent of the angular parameter. In particular a search permitting genuinely changing meridians can enforce this linear identity along with the two frame periods. The scalar equations alone give neither the periods nor the global two-sided normal tube.
