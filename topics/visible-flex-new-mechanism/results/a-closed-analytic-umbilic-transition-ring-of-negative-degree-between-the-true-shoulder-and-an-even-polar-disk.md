# A spatially closed analytic collar with the umbilic required between the true shoulder and an even polar disk

Use material coordinates $(t,u)$ with $u$ of full period $2\pi$ and $t$ increasing from waist to pole. The metric is $dt^2+p(t)^2du^2$. In the real material frame $E=X_u/p,\ T=X_t,\ N=T\times E$, write the second form in the order $(E,T)$ as $(\ell,m,n)$. Its equations are
$$
 \ell n-m^2=K=-p''/p,\qquad
 p\ell_t=m_u+p'(n-\ell),\qquad p m_t=n_u-2p'm .
$$
All winding numbers below use the one periodic material half-circle $0\le u\le\pi$. The construction also produces the genuinely closed physical circle of period $2\pi$.

## Which angular change the bridge must accomplish

Put $A=(\ell-n)+2im$. On the [genuine expanding J12 shoulder](R938-an-analytic-mass-strip-and-all-original-arclength-derivatives-at-the-genuine-J12-outlet.md), $K<0$ and $\ell>0$. At an angular label with $m=0$ the Gauss equation gives $n<0$. Thus $A$ avoids the nonpositive real half-line, and has winding zero. At a receiving circle of the [complete even polar disk](a-complete-even-polar-disk-can-receive-any-expanding-rim-and-both-small-curvature-signs.md), the same inward convention gives $A=2\sigma c e^{-\tau}e^{-2iu}$ with $\sigma=\pm1$. This circle has winding $-1$. The same conclusion holds for a fixed angular phase shift.

Every continuous half-periodic shape joining these two circles must have $A=0$ somewhere in the intervening annulus. In an exact immersion, such a point has $\ell=n=h$, $m=0$, $K=h^2$. If $K=0$ the entire second form vanishes there. For a transverse zero at $h\ne0$, differentiating Gauss and using Codazzi gives the oriented Jacobian
$$
 \det D_{t,u}(\operatorname{Re}A,\operatorname{Im}A)
  =\frac4p\big(\ell_u^2+m_u^2\big)-\frac{2K'}h m_u .
$$
Indeed $n_u=-\ell_u$, $\ell_t=m_u/p$, $m_t=-\ell_u/p$ and $n_t=K'/h-\ell_t$ at that point. If all intervening zeros are transverse, at least one has negative Jacobian, by degree on the material half-annulus oriented by $dt\wedge du$. The winding conclusion itself assumes no transversality.

## A genuine embedded carrier for this change of winding

Choose $P>0,\ 0<V<1,\ 0<e<1-V$. At $t=0$ prescribe $p=P,\ p'=V$. Set
$$
 b(u)=1-e\cos(2u),\quad \theta(u)=u-\tfrac e2\sin(2u),\quad
 \ell(u)=P^{-1}\sqrt{b(u)^2-V^2},\quad h=\ell(0)>0 .
$$
The seed curve is the unit-tangent plane oval defined by $\Gamma_u=P E$, $E=(\cos\theta,\sin\theta,0)$. Its full period closes exactly because $\theta(u+\pi)=\theta(u)+\pi$. Center its constant half-turn at the origin. Its positive curvature $b/P$ and total turning $2\pi$ imply it is an embedded strictly convex oval. For example, projection against each support normal has exactly one maximum and one minimum, proving strict support and simplicity. Write $e_p=(-\sin\theta,\cos\theta,0)$ and $e_z=(0,0,1)$. On the whole closed curve prescribe
$$
 T=-\frac Vb e_p+\frac{P\ell}{b}e_z,\qquad
 N=\frac{P\ell}{b}e_p+\frac Vb e_z=T\times E,\qquad
 m=\frac{V\ell_u}{b^2},\qquad n=\frac{h^2+m^2}{\ell}.
$$
These are actual Darboux data in one world coordinate system. In detail, $\Gamma_u=P E$, $E_u=-VT+P\ell N$, $T_u=V E+P mN$ and $N_u=-P\ell E-PmT$. To check the middle identity write $T=-\cos\chi\,e_p+\sin\chi\,e_z$ with $\chi=\arg(V+iP\ell)$; then $\chi'=P m$. Both position and frame return exactly at $2\pi$, and at $\pi$ they are related by the world half-turn. There is no unspecified Euclidean monodromy.

Choose
$$
 K_1=\frac{4h}{P}m_u(0)=\frac{16eV}{P^3(1-e)}>0,\qquad
 p(t)=P+Vt-\frac{Ph^2}{2}t^2-\frac{PK_1+Vh^2}{6}t^3
$$
near zero. Then $K(0)=h^2$, $K'(0)=K_1$. This choice is local to the transition collar; outside it one can design another meridian. Solve the two displayed evolution equations for $(\ell,m)$ after substituting $n=(K+m^2)/\ell$. They are an analytic first-order system solved for $(\ell_t,m_t)$ with analytic periodic initial data and $\ell\ge h>0$. Cauchy–Kowalevski on finitely many overlapping coordinate rectangles and uniqueness give a common $|t|<\epsilon$, with the same reflection and period. Gauss and both Codazzi equations then hold identically. Integrating the flat Euclidean frame and position system from the actual curve and frame gives an analytic immersion on its universal cover. By uniqueness, translation in $u$ by $2\pi$ has identity pose, since it does at the initial curve. Translation by $\pi$ gives its prescribed ambient half-turn. This proves existence of an actual physical annulus; the positional data supply the full period. An inner closed collar is embedded after shrinking $\epsilon$, by local regularity about the transverse $T$ and compactness of the embedded initial curve.

At $u=0$ one has $\ell=n=h,\ \ell_u=m=0,\ m_u>0$, and the preceding Jacobian is $-4m_u^2/P<0$. At $u=\pi/2$, $m=0$, $\ell>h>n$. Throughout the open half-period, $m$ has the sign of $\sin(2u)$ at $t=0$, and its two real zeros on that period are simple. Parity and compactness preserve those signs and zeros on small nonzero $t$. On the marked meridian $u=0$ the derivative of $\ell-n$ is $-2m_u/P<0$. Thus for all sufficiently small $t<0$ both axis values of $A$ are positive and its circle has winding zero. For sufficiently small $t>0$, $A(0)<0$, while $A(\pi/2)>0$; the two open arcs lie in the upper and lower complex half-planes in that order, giving winding $-1$. The second umbilic on the full material circle is the true half-turn mate.

## A thick explicit example

Take $P=1,\ V=1/20,\ e=1/2$. On the central ring $h^2=99/400$, $\ell\le3/2$, $|m|<0.202$ and $0<n<0.581$. The bound for $m$ follows from $|b_u|\le1$, $b\ge1/2$ and $|m|=|V b_u|/(P b\sqrt{b^2-V^2})$. The bound for $n$ follows from $\ell\ge\sqrt{99}/20$. The symmetric shape operator therefore has norm below $1.703$. The chosen $K_1$ is $0.8$.

The map $(t,u,d)\mapsto X(t,u)+dN(t,u)$ is one-to-one on $|t|\le\epsilon_1,\ |d|\le1/2$ for some $\epsilon_1>0$. First, the planar normal chart of this strictly convex oval is one-to-one for planar signed distance less than $2/3=1/\max\kappa_\Gamma$. A direct verification uses its planar support function $H(\theta)$. For each inward distance $a<2/3$ the parallel curve has radius of curvature $H+H''-a>0$, so it is the boundary of a strictly convex body with support $H-a$. Different such bodies are strictly nested because their support functions differ by a positive constant. This holds also for outward distance. On the ribbon $t=0$ the horizontal projection of $X+dN$ is precisely an inward planar normal offset $dP\ell/b$ with modulus at most $1/2$. Its planar foot recovers $u$, after which $d$ is unique. On this compact ribbon the full three-dimensional derivative is nonsingular because $|d|\,\|\mathrm{II}\|<1$ in the orthonormal frame. The inverse-function theorem gives local injectivity in neighborhoods of all its points, including both edge offsets. Failure of uniform injectivity for collars shrinking to $t=0$ would yield two coincident-image sequences with limits on this compact ribbon. The limits coincide by the established ribbon injectivity, contradicting the local inverse there. This is a normal chart for the collar with its specified surface normals. Nearest-point questions for an isolated patch with boundary can also involve its boundary normal cone.

The construction provides one physical, thick internal ring and a two-sided analytic neighborhood with the required change of winding. It leaves the two annuli joining its full named poses and shape traces to the actual J12 outlet and polar disk to be found. The witness for the original problem still requires the completed closed carrier, a uniform global normal tube and the labelled fixed-metric family.
