# Registered sphere rotations close every latitude period while changing the mean polar height

**Proved construction.** On a fixed rotational annulus, suppose a Gauss field and its parallel material frame have the two registered hard-end frames, the correct signed Gauss area and the aligned vertical-plane symmetries below. Explicit sphere rotations preserve both ends, the signed area, and the zero world period of every latitude. They can match a prescribed polar height under a mean test. The formulas require no angular inversion or frame integration and remain valid when a world longitude folds. The actual clamped Cartesian position, its curvature and its normal tube still depend on the resulting world curl.

## The two coupled means

Use $g=P(y)^2(du^2+dy^2)$, $t=-P_s$, $ds=P\,dy$, $0\le y\le T$. Write $N$ for the direction and $e,T_1=N\times e$ for the angular and radial unit vectors of its parallel frame. Thus $U_u=Pe$, $U_y=PT_1$. Assume the half-turn $S$ about the vertical and reflection $R$ in a vertical plane give
$$
 (N,e,T_1)(y,u+\pi)=S(N,e,T_1)(y,u),\qquad
 (N,e,T_1)(y,-u)=(RN,-Re,RT_1)(y,u).
$$
Both end positions have these registrations. Then $\langle U_u\rangle_u=0$ at every latitude, while $\langle U_y\rangle_u$ is vertical. The height at which the end position mean agrees with the frame integral is
$$
 H_{\rm pref}=H_{\rm off}+\int_0^T P\langle T_{1,z}\rangle_u\,dy,\qquad
 H_{\rm off}=\langle(X_L)_z\rangle-\langle(X_R)_z-H\rangle.
$$
Here the center of the receiving cap may translate vertically. $H_{\rm off}$ depends only on the two hard pieces relative to their registered origins.

In the [registered longitude chart](R938-one-registered-Gauss-field-gives-a-clamped-Cartesian-annulus-and-a-frequency-resolved-bound-on-its-actual-metric.md), put $b=\sqrt{1-Z^2}$, $u=c+J$, $j=J_\Theta>0$, $W_\Theta=Z$ and $\phi=tJ-W+\phi_0$. With only the half-turn imposed both means are vertical and
$$
 \frac{\langle U_y\rangle_z+i\langle U_u\rangle_z}{P}
  =e^{i\phi_0}\mathcal S(y),\qquad
 \mathcal S=\langle j b\exp(i(tJ-W))\rangle_\Theta .
$$
The brackets on the left denote material angular means. If $\mathcal S$ never vanishes and the initial real part is positive, closing every angular primitive requires radial mean $P|\mathcal S|$ throughout. If $|\mathcal S|\ge s_0>\epsilon$ and $|\langle U_u\rangle|\le P\epsilon$ everywhere, this mean can decrease from $P|\mathcal S|$ by at most $P\epsilon^2/(s_0+\sqrt{s_0^2-\epsilon^2})$. This follows by squaring the identity and taking the branch selected by continuity. A common frame rotation on each circle can fit a height while leaving a large world period.

## An explicit sphere-disk transformation and its derivatives

Choose a closed spherical disk strictly inside one symmetry quadrant, disjoint from both hard-rim Gauss-image curves and their copies. Let $a$ be its unit center and take a smooth $f(\zeta)$, $\zeta=a\cdot N$, vanishing on a neighborhood of the disk exterior. For amplitude $\alpha$ set
$$
 \theta=\alpha f'(\zeta),\qquad \beta=\alpha[f(\zeta)-\zeta f'(\zeta)],\qquad O=R_a(\theta).
$$
The new world directions are
$$
 N'=ON,\qquad e'=O(\cos\beta\,e+\sin\beta\,T_1),\qquad
 T_1'=O(-\sin\beta\,e+\cos\beta\,T_1).
$$
$R_a$ is the proper rotation about $a$. These formulas are smooth at the disk center and across its boundary. In spherical coordinates about $a$ the map sends $(\vartheta,\zeta)$ to $(\vartheta+\alpha f'(\zeta),\zeta)$, preserving the directed sphere area. In unit tangent coordinates its differential is a rotation and a shear of magnitude $|k|=|\alpha(1-\zeta^2)f''(\zeta)|$. The two singular values are $(\sqrt{4+k^2}\pm|k|)/2$.

For $i=u,y$, $\theta_i=\alpha f''(\zeta)(a\cdot N_i)$ and $\beta_i=-\zeta\theta_i$. In particular,
$$
 N'_i=ON_i+\theta_i a\times N',\qquad
 e'_i=O(\cos\beta\,e_i+\sin\beta\,(T_1)_i)
              +\theta_i a\times e'+\beta_i T_1'.
$$
The corresponding last term in $(T_1')_i$ is $-\beta_i e'$. The projected rotation from the cross product has angular rate $(a\cdot N')\theta_i=\zeta\theta_i$ and is canceled by $\beta_i$. The material connection of the frame is therefore unchanged. These formulas yield the actual transformed curl and divergence including at a world pole.

Use the same $f$ on the disk carried by $S$ and the opposite $f$ on the two reflected disks. Since $RR_a(\theta)R^{-1}=R_{Ra}(-\theta)$ for an orthogonal reflection, direct substitution gives precisely the two original equivariances. Disjoint four-disk collections can be applied together. Their transformations equal the identity near both hard-end curves, hence on entire neighboring material collars. The world period $\int_0^{2\pi} U'_u\,du$ is exactly zero on every latitude. Thus $\int_0^u U'_u(y,v)\,dv$ defines a periodic Cartesian curve at every $y$. Its radial derivative must still agree with $U'_y$ up to a latitude-dependent translation to solve both tangential equations.

## Height coverage

Give the material annulus the measure $P\,dy\,du/(2\pi)$ of total mass $L$, its meridian length. Suppose $f=+1$ on chosen inner disks and $f=-1$ on their reflected partners. Denote by $\delta$ the mass of all material points whose original $N$ is outside these inner disks. On the preimages of the inner disks $N'=N$ and the frame rotates by $+\alpha$ or $-\alpha$. Consequently at $\alpha=\pi$ the new $T'_1=-T_1$ on their full preimage. The other points contribute an error of at most two units per element of mass relative to complete reversal. This proves
$$
 |H_{\rm pref}(\pi)-(2H_{\rm off}-H_{\rm pref}(0))|\le2\delta .
$$
All heights between $H_{\rm pref}(0)$ and $2H_{\rm off}-H_{\rm pref}(0)+2\delta$ are attained if the former is greater. If starting below the target, use the lower bound with $-2\delta$ instead. Every intermediate field retains both hard frames and every angular period. At finite amplitude the integral uses the new world directions evaluated at the original material labels.

The inner disks can also carry different constant phase angles $\beta_i$, opposite on reflection partners and equal on half-turn partners. Their individual height contributions are explicit. Put $m_i=\int_{N\in I_i}(T_{1,z}+i e_z)P\,dy\,du/(2\pi)$. The transformed preferred height is within $\delta$ of $H_{\rm off}+\sum_i\operatorname{Re}(e^{i\beta_i}m_i)$. Reflection partners have conjugate $m_i$, so the choices $-\arg m_i$ and $\pi-\arg m_i$ respect the symmetries while maximizing or minimizing the core contribution. This permits wider transitions or smaller rotations when a given collection already supplies the requisite height range. The actual smooth transitions can be evaluated rather than estimated by their full mass.

If $K\ne0$ almost everywhere, $\delta$ can be made arbitrarily small with finitely many disjoint disk collections. The Gauss field is a local diffeomorphism wherever $K\ne0$. On a countable cover of this open set the material measure pushes forward to a measure absolutely continuous with respect to round area. The rest is null. Remove the two compact hard-rim curves, their symmetry images and the symmetry meridians, a set of zero round area. Inside the remaining open fundamental quadrant choose disjoint disks with closures in it. To obtain finite approximate coverage, take $r$ sufficiently small that the points at distance $>2r$ from the complement occupy more than half the remaining area. A maximal disjoint family of $r$ disks with centers in that inner set covers the inner set upon doubling radii. The round area of a doubled disk is at most four times the original area, so this finite step removes at least one eighth of the remaining area. Repeat on the residual open set and finally shrink finitely many chosen disks slightly to leave transition regions. Absolute continuity gives the desired material-mass bound. Very narrow transitions can have large shear.

For the stored and true smaller-core profiles, $q$ has degree seven in $x=r^2$ on every joint spline span of the free annulus. Its seventh coefficient is nonzero by the [true endpoint bounds](R938-the-true-shoulder-jet-preserves-the-complete-reciprocal-lapse-curvature-and-latitude-gates.md), and all the added spline terms have degree at most three. On an open flat span $t=\sqrt j(q-2xq_x)/q$ would be constant, giving $j(q-2xq_x)^2=t^2q^2$ as a polynomial identity. The case $t=0$ is excluded by degrees. Otherwise leading degrees force $j$ constant and then $q-2xq_x$ proportional to $q$. Thus $q$ would be a single monomial of degree seven. This would give $|t|=13\sqrt j>1$ since $j>.288$, contrary to the [full-radius estimate](R938-a-complete-family-of-Gauss-directions-joins-both-true-rims-on-the-repaired-smaller-core-metric.md). There are only finitely many curvature-zero latitudes.

For the [aligned smaller core](R938-a-continuous-set-of-tilted-and-shifted-true-polar-donors-retains-all-hard-piece-normal-balls.md), its untilted rim sag is below $.226$, while the true shoulder height is at most $.24$. Hence $H_{\rm off}<.466$. The [first saved finite field](https://github.com/Rogerhu12/math-research-public/actions/runs/47301215597) measured $H_{\rm pref}(0)=1.7687309681\ldots$. At those values $\delta<.98836$ covers $H=1.14$, so it suffices to cover more than $.4571$ of the total mass $1.44542$. Exact symmetries, the preferred height and any claimed mass bound must be checked on the field being used. Applying the finite measured height to the true smooth field requires its own comparison. No small whole curl, spatial curvature, or global reach follows from height and period compatibility alone.
