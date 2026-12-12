# Any continuous local rigid symmetry on the charged sphere forces a round piece

**Proved.** Use the $C^{1,1}$ peak sphere $X$ of the [superlacunary equilibrium](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md) with $k=1/R$. If a nonzero ambient infinitesimal rigid motion $L(x)=c+\omega\times x$ is tangent throughout a connected open patch, that patch lies on a sphere of radius $R$. In particular neither translation nor nonzero-pitch screw symmetry can hold on any open part. This includes patches with arbitrary measurable changes in the signs and directions of the extreme curvatures, such as the type of [helicoidal example](./R940-a-thick-negative-curvature-helicoidal-patch-has-no-continuous-active-principal-line.md) obtainable from the geometric conditions alone.

The extra input here is the actual calibrated equilibrium. Write $G=X^*e$, $S=dX^{-1}dN$ and let $\rho$ denote its signed-direction **positive** focal measure, with tag $(p,v,\epsilon)$, $|v|_G=1$. Thus the sign of a calibrated eigenvalue of $S$ is $-\epsilon$. We first give a transverse test independent of rigid symmetry.

## A switching test without a prescribed active line

There can be no coordinate rectangle, with a $C^{1,1}$ submersion $t$ as first coordinate, satisfying the following conditions a.e. for some $\delta>0$ and some measurable $z$ with values $\pm 1$.

* The eigenvalues are $kz(t)$ and $\lambda$ with $|\lambda|\le k-\delta$.
* For a unit $kz(t)$ eigenvector $a$ one has $|dt(a)|\ge\delta$.

No continuous choice of $a$, even as an unoriented line, is assumed. Shrink to a rectangle off the mirrors and the finite observation net, where $N\cdot e>1/2$ for some constant unit vector $e$. We may use a bi-Lipschitz rectangular system with first coordinate $t$.

By [directional calibration](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md), for $\rho$-almost every tag and along a single sequence $h\downarrow0$,
$$
 \dashint_{B_h(p)}|\partial_v N(y)+\epsilon k\,dX_p(v)|^2\,dy\longrightarrow 0
$$
with constant components for $v$ in the chart. Freeze the frame and metric at the center up to $O(h)$ errors. Wherever $z(t(y))=\epsilon$, the operator $S_y+\epsilon k I$ has least singular value at least $\delta$. Hence the fraction of these points in the disk goes to zero. Also $|dt_p(v)|\ge\delta$ for almost every tag. Indeed if it were smaller by a positive amount, continuity would give a uniform separation of the normalized extension of $v$ from both active unit eigenvectors in the disk. Its projection to the other eigenspace would then be bounded below, again contradicting calibration.

The fraction statement has two consequences. Opposite tags cannot occur over the same base point after discarding a $\rho$-null set, since the same sequence of radii is used. More precisely the tag sign is determined by the limit of the disk averages of the measurable sign function, a Borel function of the base wherever this limit exists. Also, above every Lebesgue value of $z$ we have $\epsilon=-z(t)$ on the retained tags, by the bi-Lipschitz bound on the proportion of exceptional levels in a disk.

For nonnegative smooth compactly supported $\chi$ define
$$
       \nu=t_\#\big(\chi(N\cdot e)\epsilon\,dt(v)^2\rho\big).
$$
The full spatial support of $\rho$, sign uniqueness at the base and the strictly positive lower bounds allow $\chi$ such that $\nu$ has nonzero total mass. Apply the [focal balance](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md) to $\chi e f(t)$ and its reflected copies. Its unique second derivative of $f$ contributes $\int f''\,d\nu$ per copy. This assertion as a bound requires no evaluation of $\nabla^2 t$ on singular pressure. Mollify the field for fixed smooth $f$. The $f''$ coefficient of the weak Hessian is continuous and converges uniformly after mollification. All remaining terms are bounded by $C\|f\|_{C^1}$, since the weak Hessian of $t$ is bounded. All terms of the balance except the second derivatives of the field obey this bound as well, using the first-order bound for the lacunary variation. Consequently
$$
                 |\int f''\,d\nu|\le C\|f\|_{C^1}.
$$
By the [one-dimensional primitive argument](./R940-no-lipschitz-active-principal-line-even-with-measurable-sign-switching.md) the nonzero signed projection has a bounded variation density. Some open subinterval has density of one strict sign a.e. The sign rule at Lebesgue values forces $z$ constant a.e. on this interval. That gives an open inverse image forbidden by the [single-sign strip exclusion](./R940-the-saturated-equilibrium-has-no-patch-with-one-fixed-active-sign-and-a-uniform-gap-in-the-other-curvature.md). This proves the transverse test.

## The orbits of a rigid motion

Away from zeros of $L$ take the material unit vector $b$ mapping to $L/|L|$. It is Lipschitz. The local flow of $L$ preserves the patch wherever defined for short times, because the restriction is a Lipschitz tangent field and uniqueness holds in ambient space. It carries the continuous oriented normal by the rotational part of the flow. Thus
$$
      dX(Sb)=(\omega\times N)/|L|                              \tag{1}
$$
a.e., with a continuous right side. The tube bound gives $|Sb|\le k$ everywhere in this sense.

If $|Sb|<k$ anywhere, take a smaller box with a uniform gap, avoiding the exceptional mirrors and net. There is a smooth ambient coordinate constant on orbits, whose restriction $t$ to the surface has nonvanishing differential. For example take a smooth transverse section of the ambient flow and choose a coordinate on the section nonzero in differential on the projected surface tangent. The restricted coordinate is $C^{1,1}$. In local orbit coordinates the sign of the extreme eigenvalue is a function of $t$ a.e. To justify this for a rough surface, use a $C^{1,1}$ transverse curve $p(t)$ and write the image as $P_s X(p(t))$ for the rigid flow $P_s$. The normal is its linear part applied to $N(p(t))$. At almost every transverse parameter all first derivatives of these two curve functions exist and the derivative matrices along the whole orbit are rotated copies. Hence the eigenvalues are independent of $s$ there.

By actual a.e. saturation one eigenvalue has magnitude $k$. For its unit direction $a$ and the other eigenvalue $\lambda$,
$$
          k^2-|Sb|^2=(k^2-\lambda^2)(1-\langle a,b\rangle_G^2).
$$
Both factors have uniform positive lower bounds. Since $b$ spans the kernel of $dt$, the hypotheses of the transverse test follow, a contradiction. Thus $|Sb|=k$ throughout the regular orbit set.

Because $S$ is symmetric with norm at most $k$, we have $S^2 b=k^2 b$ a.e. If the component of $Sb$ perpendicular to $b$ is nonzero anywhere it stays so on an open set by (1). There the two eigenvalues are $k,-k$ a.e. The immersion is weakly minimal there and smooth since in conformal coordinates its components are weakly harmonic. Distinct constant principal curvatures of nonzero product are impossible: Codazzi in a principal orthonormal frame makes both connection coefficients zero, whereas Gauss gives curvature $-k^2$. We conclude $Sb=\gamma b$, with $\gamma=\pm k$ locally constant. By (1),
$$
                        \omega\times N=\gamma L(X).                \tag{2}
$$
This rules out translations and, by pairing with $\omega$, screws of nonzero pitch.

For pure rotation take the axis vertical through the origin. Then $N=\gamma X_{\rm hor}+n_3 e_3$, with $r=|X_{\rm hor}|\le R$. The level $r=R$ has empty interior: an open piece would be a cylinder of radius $R$ with transverse curvature zero, excluded by the single-sign strip theorem. On $0<r<R$ we have $n_3\ne0$ and $X-\gamma^{-1}N$ has zero horizontal part. Its derivative is vertical, and tangent by the unit normal identity. It is therefore zero a.e. on this set. We next show that the remaining level $r=R$ has area zero.

Indeed a local meridian through any regular orbit is a $C^{1,1}$ unit-speed plane curve $(r(u),z(u))$. On each interval where $0<r<R$ it lies on a circle of radius $R$ centered on the axis, by the preceding derivative argument. On a fixed small interval with $r>0$, no component of $\{r<R\}$ can have two interior endpoints with $r=R$. Both ends would be the same unique point of that circle of maximal radius, violating local injectivity. Thus on this interval the closed level $r=R$ is an interval, a singleton or empty. Its empty interior leaves at most one point. Flowing along the orbits proves the claim. The Lipschitz center map is consequently constant on every connected regular patch. The remaining axial points are isolated locally since the tangent plane there is invariant under rotation and hence horizontal. Removing a closed discrete set does not disconnect a connected surface patch. Continuity supplies the same center throughout, proving the assertion.
