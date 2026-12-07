# A closed inflected asymptotic line with a full periodic transverse-curvature parameter

Let $e_r(t)=(\cos t,\sin t,0)$, let $e_\theta=e_r'$, and put
$$ \Gamma(t)=(5+\cos 2t)e_r(t)+\sin(2t)e_z,\qquad 0\le t\le2\pi. $$
This is a simple closed regular curve, since its nonvanishing horizontal projection has longitude $t$. Its diameter is 12: $|\Gamma|^2=26+10\cos2t$, and the two farthest radial tips at $t=0,\pi$ are antipodal. Put $c=\cos2t$, $w^2=29+10c+c^2$, and $T=\Gamma'/w$. The oriented normal is the normalization of
$$ B=-8\sin t(5-c)e_r-4\cos t(4+c)e_\theta+6\cos t(11-c)e_z. $$
In fact $\Gamma'\times\Gamma''=(\cos t)B$. The vector $B$ is nonzero at both ordinary inflections as well as everywhere else. Set $N=B/|B|,\ e=N\times T$. In arclength $s$ the equations are
$$ T'=ke,\quad e'=-kT+\tau N,\quad N'=-\tau e,\qquad
k=\cos(t)|B|/w^3 . $$
The triple determinant and squared cross product each contain $1+c$. Cancelling it gives
$$ \tau=-\frac{6(40-31c+c^2)}{1553+427c+23c^2-3c^3}. $$
The numerator of $|\tau|$ decreases and its positive denominator increases on $[-1,1]$. Thus $3/100\le|\tau|\le3/8$ and the torsion extends smoothly through the inflections. Rotation by $\pi$ in longitude changes the sign of $k$ and preserves $\tau,w$. This yields $\int k/\sqrt{|\tau|}\,ds=0$ exactly.

## Full periodic data

The actual position $X=\Gamma+ve$ is an immersed annulus for all sufficiently small $|v|$, with metric $dv^2+P^2ds^2$ and $P^2=(1-kv)^2+\tau^2v^2$. At the closed line its first form and oriented tangent plane are the prescribed ones. In an orthonormal frame in the $v,s$ directions write $l,m,n$ for the signed second-form entries and put $f=P_v/P$. Here $l_0=n_0=0,\ m_0=\tau$, and $f(0)=-k$. Subscripts $v$ denote differentiation in the transverse direction. The following equations concern smooth jets:
$$ m_v=P^{-1}l_s-2fm,\quad n_v=P^{-1}m_s+f(l-n),\quad ln-m^2=K,\quad P_{vv}=-KP. $$

Keep the true position and first derivatives on the full closed line. Then $n=0$ and $m=\tau$ are fixed there, whereas $l$ is initially free. One transverse Gauss differentiation gives
$$ 2\tau l_s=\tau_s l+f l^2+4f\tau^2-K_v. $$
The ruled metric gives $K=-\tau^2$, $K_v=4f\tau^2$. Write $\omega=|\tau|$ and choose a periodic primitive $J_s=f\sqrt{\omega}/(2\tau)$ using the exact cancellation above. For every $a$ in any interval for which $D=1-aJ>0$ the data
$$ l_a=a\sqrt{\omega}/D,\quad m=\tau,\quad n=0 $$
solve the entire periodic equation. For a curve with an everywhere positive signed $k$ and a nonzero one-sign torsion, the primitive is nonperiodic, and only the zero solution around this same ruled metric is periodic. The signed inflections therefore have a direct effect on these boundary data.

## One common fourth-order metric jet

The common metric may be chosen when constructing a new object. At $v=0$ retain $P,P_v,K,K_v$ as above and let the common function $K_{vv}$ vary. Set $A=\tau_s/(2\tau),\,C=f/(2\tau),\,f_v=\tau^2-f^2$, so that $l_s=Al+Cl^2$. Write $l_1=l_v$ on the line. Differentiating Gauss twice and using both Codazzi equations gives
$$
 2\tau(l_1)_s=(2\tau_s+3fl)l_1+R_0+R_1l+R_2l^2+R_3l^3-K_{vv},
$$
where
$$
R_0=(4f_v-16f^2)\tau^2,\quad R_1=3f\tau_s-2\tau f_s,\quad
R_2=A_s-A^2+f_v+6f^2,\quad R_3=C_s-AC .
$$
For verification, $m_v=l_s-2f\tau$ and $n_v=\tau_s+fl$. Substitution into $(ln-m^2)_{vv}$ leaves $ll_{ss}-2l_s^2$ in its highest powers. Its quartic terms cancel after using $l_s=Al+Cl^2$.

The homogeneous integrating solution is $\tau/D^3$. The solvability condition for a periodic $l_1$ is therefore the vanishing of the integral of
$$ \frac{D^3}{2\tau^2}(R_0+R_1l_a+R_2l_a^2+R_3l_a^3-K_{vv}). $$
After clearing $D$ this is a polynomial of degree at most three in $a$. Choose $K_{vv}=R_0+\sum_{j=0}^3 c_jJ^j$. Equating coefficients amounts to prescribing four moments of $\sum c_jJ^j$ with weight $\tau^{-2}ds$ against $1,J,J^2,J^3$. Their Gram matrix is positive definite because $J$ is smooth and nonconstant. Hence there is one such common function for every parameter $a$ simultaneously. Taking a periodic primitive then supplies each $l_1$. The actual transverse three-jet of position is $X_v=e,\ X_{vv}=lN,\ X_{vvv}=l_1N-l^2e-l\tau T$. For instance the fixed metric polynomial
$$ P(s,v)=1+fv+\tfrac12\tau^2v^2-\tfrac12f\tau^2v^3+
   (\tau^4-8f^2\tau^2-K_{vv})v^4/24 $$
realizes all the stated metric jets and is positive on a common neighborhood of the circle. Choosing these moments generally changes the ruled metric beyond the retained derivatives. In particular the zero-parameter branch in a higher-order numerical continuation is to be evaluated using the newly chosen common metric. An actual nonzero-width common-metric realization must still solve the remaining transverse equations. Periodicity here is proved for the data and equations displayed.

## A full initial surface and its focal test

The explicit spherical normal-section tube
$$ Y=\Gamma+\rho\sin\theta\, e+\rho(1-\cos\theta)N $$
is periodic in both variables. At an inflection $k=0$ and at the opposite station $\theta=\pi$, the normal is $N$ up to a sign. In the world orthonormal basis $(T,e)$ the shape form, up to overall sign, is
$$ \begin{pmatrix}2\rho\tau^2&\tau\\ \tau&1/\rho\end{pmatrix}. $$
Indeed $Y_s=T-2\rho\tau e$ and $Y_\theta=-\rho e$ at this station, with the $N$-components of $Y_{ss},Y_{s\theta},Y_{\theta\theta}$ equal to $-2\rho\tau^2,-\rho\tau,-\rho$. The matrix determinant is $\tau^2$, and its trace is at least $2\sqrt2|\tau|$. Its largest eigenvalue is at least $(1+\sqrt2)|\tau|$. Since the whole surface contains the diameter-12 spine and $|\tau|=3/8$ at that inflection, every constant $\rho$ on this fixed input violates the requested curvature bound. This uses the true geometry at one point of the full tube, while the earlier transverse data concern the central line.

For the distinct input $\Gamma_b=(5+\cos2t)e_r+b\sin(2t)e_z$, $1\le b\le 11/5$, the same two simple inflections and both spatial symmetries persist, the spine diameter stays 12, and the cancelled inflection torsion equals $-3/(8b)$. This last formula follows by scaling the triple determinant by $b$, and the leading squared cross-product at the inflection by $b^2$. The observed focal obstruction at the original $b=1$ consequently has a different numerical threshold for the scaled spines; their entire geometry has to be tested afresh.

## Radius of the spine and the true circular tube

For the original $b=1$ curve, the squared curvature is
$$
 (1+c)(1553+427c+23c^2-3c^3)/(29+10c+c^2)^3 < (67/200)^2 .
$$
Both positive polynomial factors in the numerator and the denominator increase. Taking the numerator at the upper and denominator at the lower endpoint on each of the four half-unit subintervals of $[-1,1]$ proves the bound. For longitude separation $\delta\le\pi$ the planar projections of two points have radius at least 4, hence their chord has length at least $8\sin(\delta/2)$. A chord shorter than $2.8$ has $\delta\le 2\arcsin(.35)$, so its shorter longitude arc has length $\ell\le\sqrt{40}\delta$ with $B\ell<\pi/2$, $B=67/200$. Along that arc, integrating $T(v)\cdot T(w)\ge\cos(B|v-w|)$ gives $|d|^2\ge 2(1-\cos B\ell)/B^2$. For *every* unit normal to the spine at the first endpoint one has $|n\cdot d|\le (1-\cos B\ell)/B$. The planar estimate already handles all longer chords. The normal-ball characterization of reach thereby gives $\operatorname{reach}(\Gamma)\ge 7/5$ for this particular spine. The surface spanning it still has to satisfy its own two-sided-ball tests.

The second complete surface is the actual circular tube about $\Lambda=\Gamma+\rho N$. On its angular cross section set
$$
 E=(e+\rho\tau T)/\sqrt{1+\rho^2\tau^2},\qquad
 Y=\Lambda-\rho\cos\theta\,N+\rho\sin\theta\,E .
$$
Both $N,E$ are orthogonal to $\Lambda'=T-\rho\tau e$. At $\theta=0$ the true directed ambient tangent plane is spanned by $T,e$. With the sign $II=N\cdot d^2Y$, its entries on $(T,e)$ are $0,\tau,l_0$ with $l_0=1/\rho-\rho\tau^2$. To compute the last entry, remove the $T$-component of $Y_\theta$ before normalizing by $\rho/\sqrt{1+\rho^2\tau^2}$. The normal-section surface in the preceding section has instead $l_0=1/\rho$.

The same argument allows periodic perturbations for either of these two initial metrics at the first transverse Gauss differentiation. After subtracting the equation for $l_0$, write $l=l_0+h$. Then
$$h_s=(\tau_s/(2\tau)+fl_0/\tau)h+fh^2/(2\tau).$$
For the scaled spines used here, $fl_0/\tau$ changes sign under $t\mapsto\pi-t$, whereas $ds/dt,\tau,l_0$ are invariant. A periodic primitive of $fl_0\,ds/\tau$ can be chosen even under that reflection. The homogeneous solution $H=\sqrt{|\tau|}\exp\int fl_0\,ds/\tau$ is then even. Thus $J_s=fH/(2\tau)$ also has a periodic primitive and $h=aH/(1-aJ)$ solves the full-period boundary equation. The two circumferentially closed trial surface families realizing these new contact curvatures retain their actual full tensor fields away from $\Gamma$ for separate measurement.


## A further common metric derivative from the signed reflection

Center arclength at $t=\pi/2$ and reflect $s\mapsto-s$, equivalently $t\mapsto\pi-t$. The simultaneous transformation $v\mapsto-v$ fixes the parity of the coefficients. Here $f=-k$ is odd, $\tau$ is even, and the periodic primitive $J$ is even. The preceding common $K_{vv}$ is even and every $l_0=l_a$ is even. The equation for $l_1$ has odd homogeneous logarithmic derivative and even forcing. Its vanishing integral allows the periodic primitive to be chosen odd, so $l_1$ is odd.

More explicitly, write $l_j,m_j,n_j$ for actual transverse derivatives. For $j\ge1$, the order $j+1$ Gauss equation becomes
$$
2\tau(l_j)_s=[(j+1)\tau_s+(j+2)fl_0]l_j+S_j-\partial_v^{j+1}K .
$$
Here $S_j$ depends only on lower $l_i$. Indeed, $m_{j+1}$ contains $(l_j)_s$ with coefficient one, $n_{j+1}$ contains $fl_j$, and the other occurrence of the unknown in the product $ln$ is $(j+1)l_j n_1$, where $n_1=\tau_s+fl_0$. The other terms contain only previously determined derivatives. Its homogeneous factor is $H_j=|\tau|^{(j+1)/2}/(1-aJ)^{j+2}$.

At $j=2$, $S_2$ is odd. This also follows directly from the displayed Codazzi equations: if $l_i,m_i,n_i$ have parity $(-1)^i$ for the lower orders, then each term in the order-three Gauss equation apart from the new unknowns is odd. Taking the single common $K_{vvv}=0$ gives the odd periodic density $S_2/(2\tau H_2)$, whose integral vanishes. It has an even periodic primitive. Thus all branches have a periodic $l_2$ and agree in the metric derivative $P_{vvvvv}=-3fK_{vv}-15f\tau^4$. The fourth physical position derivative on the circle is
$$X_{vvvv}=(l_2-l_0^3-l_0\tau^2)N-3l_0l_1e-(2l_1\tau+l_0m_1)T.$$
This proves compatibility of the complete fifth transverse metric jet for the entire parameter interval. The next even-order Gauss forcing is a separate condition.


## Recognizing the meridians without prescribing material coordinates

Let a genuine radius-$\rho$ tube surround any smooth closed embedded space curve of reach greater than $\rho$. Take arclength $s$ on the centerline and any periodic orthonormal normal frame. With its angular coordinate $u$, the tube metric is
$$g=h(s,u)^2ds^2+\rho^2(du+\omega(s)\,ds)^2,\qquad h>0.$$
The integral of $du+\omega ds$ on every loop in the oriented meridian class is exactly $2\pi$. Indeed, its longitudinal projection has degree zero and the integral of the one-form $\omega(s)ds$ on the base circle therefore vanishes. Integrating the pointwise length inequality shows that all these loops have length at least $2\pi\rho$. Equality forces $ds=0$ almost everywhere and monotone traversal of precisely one true meridian. Conversely every cross-sectional circle attains equality.

Consequently the marked common metric determines the full unparametrized meridian foliation and the tube radius. In an embedded continuous marked movie the unoriented class is also the primitive generator of the kernel of the inclusion into the bounded solid tube. This kernel is locally constant: sufficiently close $C^1$ embeddings of the same compact surface are related by a normal-graph isotopy and a material reparametrization isotopic to the identity. The isotopy carries the bounded component to the bounded component. Thus the class stays fixed throughout even without first selecting a continuously varying centerline frame. For an isolated unmarked comparison the correspondence of the meridian classes is a separate hypothesis. An isometry preserving this class carries the actual circular fibers to circular fibers. The earlier congruent-material-ovals rigidity result can then be applied; along individual circles arc coordinates differ only by sign and an additive section-dependent angle. For that gauge the mixed metric coefficient fixes the normal-frame rotation, and the angular mean of the positive horizontal coefficient $h$ fixes the base arclength. The circular-tube conclusion therefore requires neither a preselected material longitude nor a preselected material meridian parametrization. [Earlier proof for a shared geodesic meridian metric](R940-a-common-geodesic-meridian-metric-locks-a-torus-swept-by-congruent-material-ovals-in-arbitrarily-oriented-planes.md)

There is also a quantitative intermediate test for a $C$-bilipschitz material identification between two true tubes preserving this class. The two systoles in the class imply $C^{-1}\le\rho_1/\rho_0\le C$. On the image of any initially minimizing meridian, let $Z=\int h\,|ds|$. The vector triangle inequality gives $\sqrt{Z^2+(2\pi\rho_1)^2}\le L\le 2\pi C\rho_0$. Hence
$$Z\le 2\pi\rho_1\sqrt{C^4-1}.$$
In particular the total variation of its base arclength is at most this quantity divided by $\min h$. This estimates longitudinal registration of the fibers; it does not assert an extrinsic rigidity bound at finite strain.
