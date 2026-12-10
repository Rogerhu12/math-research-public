# A reversing half-turn with zero framing and strictly positive torsion

This construction gives actual spatial boundary data for testing a half-turn joint. The surface obtained by starting a one-sided bend from the fixed curve still has a free rim. A separate condition below describes a joint at a moving rim.

## A planar Dirichlet construction

Set $b=1/2$. Let $P$ be smooth on $(0,1)$, positive below $b$, negative above, and have a simple zero at $b$. Require $P=z^{1/4}$ near 0 and $P=-(1-z)^{1/4}$ near 1. We construct a strictly increasing $h$ such that, with $Q''=hP''$ and $Q(0)=Q(1)=0$,
$$
 Q(b)=1,\qquad
 Q=c\,z^{3/4}-\tfrac35d\,z^{5/4}\quad(z\text{ near }0),\qquad
 Q=-h_1(1-z)^{1/4}+c_1(1-z)^{3/4}\quad(z\text{ near }1).
$$
Here $h=c\sqrt z+dz$ near 0 and $h=h_1-c_1\sqrt{1-z}$ near 1, with $c,d,c_1>0$. The Dirichlet solution exists with finite endpoint limits, since each source multiplied by the distance to the nearer endpoint is integrable. The two displayed endpoint expansions omit potentially nonzero multiples of $z$ and $z-1$; these two coefficients are imposed as exact linear conditions on $P$.

For a unit step $h=\mathbf1_{z>w}$, the solution equals $z A(w)$ below $w$ and $P(z)+(z-1)B(w)$ above $w$, where
$$
 A=P+(1-w)P',\qquad B=P-wP'.
$$
These formulas give both continuity conditions and the two endpoint values. For smooth $h$ one can superpose its steps. At an endpoint apply this identity to variations of $P$ with interior support; the singular but fixed endpoint powers remain unchanged.

Choose $0<w_1<w_2<b<w_3<1$. Start with any smooth $P_0$ satisfying the stated signs and powers, and a positive density $h_0'$ agreeing with the indicated singular derivatives near the endpoints. Add to $h_0'$ a positive unit-mass smooth pulse of width $\delta^2$ at each $w_i$; integrate from $h(0)=0$. Adjust $P_0$ by multiples of $r_i=(z-w_i)\chi((z-w_i)/\delta)$, with $\chi=1$ near zero, smooth and compactly supported. The response matrix for the two regular linear coefficients and $Q(b)$, as $\delta\downarrow0$, has columns
$$
 (1-w_i,-w_i,c_i)^T,\qquad
 c_i=(1-b)w_i\ (w_i<b),\qquad c_i=b(1-w_i)\ (w_i>b).
$$
The original smooth density contributes $O(\delta)$ to each column. The three columns are independent because the third function has different slopes on the two sides and cannot agree with one affine function at all three nodes. The uncorrected three entries have finite limits: near the endpoints the baseline problem is fixed, and each interior pulse has the finite response above. Thus the three solved correction coefficients stay bounded for small $\delta$. The variations have $C^0$ size $O(\delta)$ and are supported away from the endpoints and the zero, preserving all requested signs. This proves the exact three conditions.

## The closed space curve

Write $W=P+iQ$. The positive half of the curve is $(W(z),z)$ with increasing $z$, and the other half is its image under $R(x,y,z)=(-x,-y,z)$, traversed backwards. The poles glue smoothly: the local signed parameter is $t=\pm z^{1/4}$ below and $t=\pm(1-z)^{1/4}$ above, the horizontal coordinates are odd smooth functions of $t$, and the vertical coordinate is even. Their horizontal tangents are nonzero. On either open half, $z$ is strictly monotone and $W\ne0$, since at the single interior zero of $P$ the other coordinate is 1. This proves embeddedness.

Put $\mathcal B=(-h,1,hP'-Q')$, $B=\mathcal B/|\mathcal B|$ on the increasing half. Then
$$
 \mathcal B\times\mathcal B'=h'(P',Q',1),\qquad
 B\times B'=\tau(P',Q',1),\qquad \tau=h'/|\mathcal B|^2>0 .
$$
The prime here denotes $z$ derivative. Away from inflections $B$ is the Frenet binormal with a chosen smooth sign, because the arclength acceleration is proportional to the normal projection of $(1,h,0)$. Extend $B$ to the other half by $R$. The identity with signed arclength also holds there, since the traversal reverses, both on the position and on the derivative of $B$. The endpoint expansions directly give $B\to-e_z$ below and $B\to+e_z$ above: multiplying $\mathcal B$ by positive $t$ on the increasing half, horizontal components extend oddly through each pole and the vertical component evenly. The extended field is a smooth unit field, including at all internal curvature zeros. Define $T=\gamma_s$, $N=B\times T$, $T_s=kN$. The scalar $k$ is odd under the half-turn followed by parameter reversal, so it changes sign. It cannot vanish identically, since otherwise the curve would be a straight line. At both poles $k=0$.

At the lower pole $t=z^{1/4}$ and
$$
 hP'-Q'=-c/(2t)+dt,\qquad
 \tau=(2/c)\left[1+(6d/c-4/c^2)t^2+O(t^4)\right].
$$
Here $ds/dt=1+O(t^4)$. Thus for $q=(\log\tau)_s$ the pole has $q=0$ and
$$
 -\tau^2/2-q_s/4+q^2/8=-3d/c\ne0 .
$$
At the upper pole the same endpoint powers give a finite strictly positive torsion limit. The curve therefore meets [the variable-torsion fixed-seam conditions](R637-variable-torsion-and-one-stationary-side.md), at a pole of the half-turn. A positive even height multiplier $H$ automatically satisfies $\int kH/\tau\,ds=0$.

## The framing integer

The two arcs can be straightened to a planar oval through embedded curves by replacing $W$ on the increasing arc with $\exp(-ia\psi)W$, $0\le a\le1$, where $\psi=\arg W$ has its continuous lift, and using the opposite horizontal coordinate on the return arc. The phase is smooth and even in the local signed fourth-root parameters at the poles. The motion stays embedded for the same height and nonvanishing reasons. Along the increasing and the decreasing arc take the same horizontal unit vector $v=i\exp(i\psi)$, project onto the normal plane, and normalize to get the reference framing $E$. The projection stays nonzero: the tangent has nonzero vertical component in each half's interior, and at the endpoints $v$ is perpendicular to the horizontal tangent. Applying the same construction during the isotopy yields at $a=1$ a constant normal to the limiting plane. This reference has linking number zero.

It remains to compare $B$ with $E$. Along the increasing branch $T_z>0$, flatten its oriented normal plane to the horizontal plane by the proper shortest rotation taking $T$ to $e_z$. For a normal vector $U$ the rotated horizontal vector is
$$
 U_h-U_zT_h/(1+T_z).
$$
For $B$ in the open interval this makes an acute angle with $B_h$ by $B_z=-B_h\cdot T_h/T_z$. The direction of $B_h$ is $\arg(1+ih)+\pi/2$. At the bottom the flattened direction is $+T_h$ and at the top it is $-T_h$, since $B=-e_z,+e_z$, respectively. The limiting acute-angle correction is $-\pi/2$ below and $+\pi/2$ above. Its total flattened angle swing is thus $\arctan h_1+\pi$. For $E$ the flattened projected vector is positively proportional to $(I-T_hT_h^T/(1+T_z))v$. It makes an acute angle with $v$ in the interior, equal to $v$ at both endpoints up to positive scale. Its angle swing is therefore $\psi(1)-\psi(0)=\arctan h_1+\pi$, because $W$ starts in the right half-plane, crosses at $i$, and ends in the left half-plane along $-(1+ih_1)$. The relative normal angle has total change zero on this half. On the other half reflection by $R$ takes $B$ to $B$, $T$ to $-T$, and $E$ to $-E$; the relative angle hence again has zero net change. The comparison along the full curve has degree zero. This proves that the signed binormal framing has linking number zero and the knot is an unknot. Rotating the frame a fixed quarter-turn to $N$ preserves that integer.

## What identifies an actual moving rim

For a family of isometric half-surfaces let $s$ be arclength of a candidate rim, $v$ inward geodesic distance, $c=X_v(s,0)$, and $k_g=\gamma''\cdot c$. Suppose the rim itself obeys $Q_t\gamma_t(\phi(s))=\gamma_t(s)$ for a Euclidean isometry whose linear determinant is $\Delta$, an intrinsic circular isometry $\phi$ with derivative $\epsilon$, and $\Delta\epsilon=-1$. Suppose $\kappa>0$, the signed surface normal curvature never vanishes there, $k_g\circ\phi=-k_g$, and $K\circ\phi=K$ there. The second identical copy transformed by $Q_t$ glues to the first in $C^2$. Indeed $c=(k_g/\kappa)n_F+\sigma b_F$ with $\sigma$ of one sign. The paired Frenet normals match, and the Frenet binormals transform with sign $\Delta\epsilon=-1$; therefore the two inward conormals are opposite. Matching the boundary and differentiating it and the conormal matches the tangential and mixed second derivatives. With $n=T\times c$, the normal is matched as well; the remaining transverse derivative is $((K+M^2)/L)n$ where $L=\gamma''\cdot n\ne0$ and $M=c'\cdot n$. This proves the last match. In the half-turn case $\Delta=1,\epsilon=-1$, torsions of the paired curve agree. An isometry continuing to both sides is locally immersing; separation of the two interiors and quantitative reach must still be shown for a proposed closed realization.

The specially constructed asymptotic fixed seam has zero normal curvature itself, so the noncharacteristic division by $L$ in the last argument must not be applied there. It supplies compatible signs and framings for the initial geometric construction. It does not establish an additional moving rim. In particular, enforcing the half-turn on every nearby Fermi circle is too strong even if the axis varies smoothly with the transverse coordinate: differentiating that identity and imposing opposite conormals at a matching circle gives $2X_v=K_0(X)$ for a single Euclidean infinitesimal rigid motion $K_0$ along it. By $|X_v|=1$, $X_v\cdot T=0$, a translational $K_0$ forces a planar curve; for a nontranslational $K_0$, constant length places the curve on a circular cylinder and orthogonality makes its lifted cylinder coordinates satisfy one constant linear differential constraint. A closed regular such curve must be a planar circle (a line parallel to the axis cannot close). A true nonplanar doubled output needs a symmetry confined to that rim, or distinct half-surfaces with separately matched data.
