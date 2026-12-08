# Two moving saddle disks on a complete thick sphere

Let $E$ be the ellipsoid with semiaxes $(a,a,c)=(1.60,1.60,.08)$ and let $R=.70$. The reference body is $E+\overline B_R$ with center zero. Put $H=\operatorname{diag}(a^2,a^2,c^2)$. Its support point with unit outward normal $n$ is

$$P(n)=Hn/\sqrt{n^THn}+Rn.$$

Use $n_t=(\sin(\pi t/2),0,\cos(\pi t/2))$ and $P_t=P(n_t)$. Two antipodal small genuine saddle patches replace neighborhoods of $P_t$ and $-P_t$. These are new physical objects. In particular, the earlier wider-disk star interpolation, its fixed spherical receiver, and its physical feasibility slacks do not enter this construction.

## The two replacements and quantitative second derivatives

In a tangent plane at $P_t$, with its third coordinate pointing along $n_t$, write the original outer surface as the height $b(w)$. It passes through zero with zero gradient. It is a single graph for $|w|\le d=.01$. The containing tangent halfspace and the internal tangent $R$-ball give $-R+\sqrt{R^2-|w|^2}\le b(w)\le0$ for the outer graph. Monotonicity of the normal-cone correspondence of $E$ gives $|n(X)-n_t|\le |X-P_t|/R$ for the parallel surface. In particular $|\nabla b|<.015$ and $\|D^2b\|\le(1+.015^2)^{3/2}/R<1.430$ on the whole graph. All principal radii of the reference surface are at least $R$.

Choose $\mu=2^{2t-1}$, $k=.075\mu$, $j=-.075/\mu$, and $s=.92$. Define $I_k(x)=\int_0^x\sqrt{1-k^2\sin^2(2v)}\,dv$. In the same tangent plane the hard surface has coordinates

$$ (w_1,w_2,z)=s\big(I_k(x),I_j(y), k\sin^2 x+j\sin^2 y\big). $$

Its metric on the fixed $(x,y)$ plane is $s^2(dx^2+2kj\sin(2x)\sin(2y)\,dx\,dy+dy^2)$, constant throughout time since $kj=-.075^2$. Its first two components are strictly increasing in their respective parameters. As a world height $h(w)$, its diagonal second derivatives have the form $2k\cos(2x)/(s(1-k^2\sin^2(2x))^2)$ and the analogous expression for $j$. Hence $\|D^2h\|<.343$. The shape at its center has strictly negative Gaussian curvature, since $kj<0$.

Write $\chi(w)=S(\log(d/|w|)/20)$ for $0<|w|<d$, extend it by one near the origin and by zero at and beyond $d$, and use $S(z)=10z^3-15z^4+6z^5$ on $[0,1]$ with constant endpoint extensions. The true hard graph persists on the entire disk $|w|\le d e^{-20}$. Use $\widetilde b=b+\chi(h-b)$ and take the central reflection at the opposite pole. All joins are $C^2$. In the transition $|S'|\le1.875$, $|S''|\le6$; with $\ell=20$ this gives $|D\chi|\le1.875/(\ell |w|)$ and $\|D^2\chi\|\le(1.875/\ell+6/\ell^2)/|w|^2$. The height difference has $|D(h-b)|\le1.80|w|$ and $|h-b|\le.90|w|^2$. Thus

$$
\|D^2\widetilde b\|\le 1.430+\frac{8.4375}{20}+\frac{5.4}{20^2}<1.866 .
$$

The estimates also give $|\nabla\widetilde b|<.016$ and $|\widetilde b|<.000072$. Graph curvature is bounded by this Hessian norm. Outside the two patches the curvature bound remains $1/R$. The two patch neighborhoods are disjoint since $|P_t|\ge c+R=.78$. These constants hold simultaneously at every real time.

## One material sphere and two fixed material disks

Let material normals $m$ range over one copy of $S^2$, and set $U_t=R_y(\pi t/2)$ so $U_t e_z=n_t$. Away from the two modified charts map $m$ by the reference point $P(U_t m)$. Near the northern material pole use $v=(m_x/m_z,m_y/m_z)$ and the real tangent frame $T=U_t[e_x,e_y]$. In this chart put $\eta=n_t+Tv$. The projected original support parameter is the gradient of the convex potential

$$
 B(v)=\sqrt{\eta^TH\eta}+R|\eta|-P_t\cdot\eta .
$$

Its gradient $u_b(v)$ is the original tangent-plane projection. For $|v|\le.02$, $D^2 B\succeq R(1+.02^2)^{-3/2}I$ and $\|D^2 B\|\le a^2/c+R=32.7$. The first bound follows from the spherical summand. The second follows by differentiating both homogeneous support functions and using $|\eta|\ge1$. Define $J(0)=0$, $\nabla J(v)=u_h(v)=s(I_k(.4v_1),I_j(.4v_2))$. Its Hessian is diagonal in $[.36,.368]$.

Take $\beta=10^{-12}$, $\epsilon=\beta/4$. Let $M_\epsilon$ be the convex smooth positive part that vanishes below $-\epsilon$, equals its argument above $\epsilon$, and has derivative $S((z+\epsilon)/(2\epsilon))$ between them. The new projected material point is

$$ u(v)=\nabla\{J(v)+\beta+M_\epsilon(B(v)-J(v)-\beta)\}. $$

The Hessian of this potential is a convex combination of the two positive Hessians plus a positive semidefinite outer product. The new material projection is consequently regular and injective. It equals $u_b$ for $|v|\ge10^{-5}$ within the chart, by $B-J\ge.16 |v|^2$, and equals $u_h$ for $|v|\le10^{-7}$ by $B-J\le 16.35 |v|^2$. Where the projection changed its norm is below $.00033$. Use $P_t+Tu(v)+\widetilde b(u(v))n_t$ in the tangent graph. Where the material projection is the original one, use the same graph until the outer physical cutoff and then the original surface. The graph is used just on the local branch above the tangent plane disk. For example one may use $|v|\le.02$ whenever the projected point lies within $|w|<d$, since all normals over that physical disk differ from $n_t$ by less than $.015$. The collar beyond it is unchanged. At the south pole use $F_t(-m)=-F_t(m)$. This gives one $C^2$ material sphere, continuous in time in $C^2$, with the two labeled fixed disks $|v|\le10^{-11}$ carrying the exact common metric in $(x,y)=.4v$. The graph cutoffs and complete material map are fixed definitions for every $t$.

## The whole normal tube

The resulting closed immersion has $X\cdot N>.73$ at both patches: the original pole support is at least $.78$, $|P_t|\le2.30$, the graph slope is below $.016$ and the total local displacement is below $.0101$. Elsewhere the support is at least $.78$. Choose any $|a|\le.53$. Since $.53\cdot1.866<1$, the offset $X+aN$ is regular and still has normal $N$. Its support is at least $.73-.53>0$. Its radial projection to $S^2$ is a local diffeomorphism. Compactness makes this map a covering of the entire sphere, and simple connectivity makes it one-to-one. Along any fixed ray $\sigma$ the only intersection radius has derivative $1/(N\cdot\sigma)>0$ with respect to $a$. Thus every pair of distinct offset levels is disjoint, and every individual level is embedded. A nearest point to this compact surface is normal to it, so uniqueness throughout the open $.53$-neighborhood follows from this full normal-coordinate injectivity. This covers both patches, their transitions, all distant pairs and all times at once.

At time zero the entire equatorial circle of radius $2.30$ is preserved; the two new patches have norm below $.791$. The initial diameter is exactly $4.60$. At terminal time $|P_t|=2.30$ against the initial $.78$. The change of the distance between the two opposite material centers gives $\delta_{\rm mat}\ge1.52>.3D_0$. The unique center of symmetry of each bounded nonempty surface is zero; two distinct symmetry centers would produce a nonzero translation period. All points of negative curvature are within $.0101$ of $\pm P_t$, and the two centers have negative curvature. Their radial norm ranges at times zero and one are disjoint. Any Euclidean congruence would preserve the unique center and curvature, contradicting these disjoint ranges. Compactness of the rigid motion minimization (bounded translations suffice) gives $\delta_{\rm E}>0$.

Every initial curve between the opposite labeled centers crosses the plane $z=0$ on the equatorial circle. Its length is at least $2\sqrt{2.30^2+.78^2}>4.85$. The largest center chord throughout time is $4.60$. The same estimate with an endpoint allowance of $10^{-10}$ applies to all cross-disk material pairs in the designated $10^{-11}$ labels. For any two labels in the same designated disk, the straight material segment has length less than $8\cdot10^{-12}$. A path hitting $|v|=5\cdot10^{-11}$ must already travel more than $1.4\cdot10^{-11}$, by the actual physical tangent-plane projection. Up to that circle the material metric is still the exact saddle metric because $|u_h(v)|\le .368(5\cdot10^{-11})<.01e^{-20}$ and $u=u_h$. Consequently each initial same-disk intrinsic distance dominates the corresponding world chord at all times. These are necessary hard-pair tests.

The full induced metric of the intervening surface still varies. For example outside the modified charts the native material map is $P(U_t m)$, and its tangential stretches depend on latitude. The construction supplies a genuinely thick, macroscopic, noncongruent family and a geometry-feasible starting sphere; a common metric on the whole material annulus remains to be attained. The small fixed hard radius secures exact open hard data and uniform curvature control. It does not make the full metric discrepancy disappear under refinement.
