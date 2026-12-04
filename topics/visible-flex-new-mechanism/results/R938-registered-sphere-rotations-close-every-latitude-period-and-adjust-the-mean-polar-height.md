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

The same data select the angular change using its true curl. Put $\tau=N_u\cdot T_1-N_y\cdot e$, $\sigma=N_u\cdot e+N_y\cdot T_1$, $V=a\times N$, and $\zeta_i=a\cdot N_i$. For an active disk set $c_1=f''(\zeta)(\zeta_u V\cdot T_1-\zeta_y V\cdot e)$ and $c_2=f''(\zeta)(\zeta_u V\cdot e+\zeta_y V\cdot T_1)$. The world derivative formulas give
$$
 \tau'=(\tau+\alpha c_1)\cos\beta-(\sigma+\alpha c_2)\sin\beta,\qquad
 \sigma'=(\sigma+\alpha c_2)\cos\beta+(\tau+\alpha c_1)\sin\beta .
$$
In particular $|F'|=P|\tau'|$ also in each transition. On an inner disk its squared integral is the Rayleigh expression at $(\cos\beta,\sin\beta)$ for the real matrix with entries $\int P^2\tau^2$, $-\int P^2\tau\sigma$, $\int P^2\sigma^2$ over that material preimage with measure $dy\,du$. Opposite phase vectors have the same squared curl and opposite contributions to the height. Their signed traces also differ: on a connected positive-curvature island a putative genuine symmetric second form must retain one sign. The expression does not remove this requirement or account for a change of transition profile without its $c_1,c_2$ terms.

If $K\ne0$ almost everywhere, $\delta$ can be made arbitrarily small with finitely many disjoint disk collections. The Gauss field is a local diffeomorphism wherever $K\ne0$. On a countable cover of this open set the material measure pushes forward to a measure absolutely continuous with respect to round area. The rest is null. Remove the two compact hard-rim curves, their symmetry images and the symmetry meridians, a set of zero round area. Inside the remaining open fundamental quadrant choose disjoint disks with closures in it. To obtain finite approximate coverage, take $r$ sufficiently small that the points at distance $>2r$ from the complement occupy more than half the remaining area. A maximal disjoint family of $r$ disks with centers in that inner set covers the inner set upon doubling radii. The round area of a doubled disk is at most four times the original area, so this finite step removes at least one eighth of the remaining area. Repeat on the residual open set and finally shrink finitely many chosen disks slightly to leave transition regions. Absolute continuity gives the desired material-mass bound. Very narrow transitions can have large shear.

For the stored and true smaller-core profiles, $q$ has degree seven in $x=r^2$ on every joint spline span of the free annulus. Its seventh coefficient is nonzero by the [true endpoint bounds](R938-the-true-shoulder-jet-preserves-the-complete-reciprocal-lapse-curvature-and-latitude-gates.md), and all the added spline terms have degree at most three. On an open flat span $t=\sqrt j(q-2xq_x)/q$ would be constant, giving $j(q-2xq_x)^2=t^2q^2$ as a polynomial identity. The case $t=0$ is excluded by degrees. Otherwise leading degrees force $j$ constant and then $q-2xq_x$ proportional to $q$. Thus $q$ would be a single monomial of degree seven. This would give $|t|=13\sqrt j>1$ since $j>.288$, contrary to the [full-radius estimate](R938-a-complete-family-of-Gauss-directions-joins-both-true-rims-on-the-repaired-smaller-core-metric.md). There are only finitely many curvature-zero latitudes.

For the [aligned smaller core](R938-a-continuous-set-of-tilted-and-shifted-true-polar-donors-retains-all-hard-piece-normal-balls.md), its untilted rim sag is below $.226$, while the true shoulder height is at most $.24$. Hence $H_{\rm off}<.466$. The [first saved finite field](https://github.com/Rogerhu12/math-research-public/actions/runs/47301215597) measured $H_{\rm pref}(0)=1.7687309681\ldots$. At those values $\delta<.98836$ covers $H=1.14$, so it suffices to cover more than $.4571$ of the total mass $1.44542$. Exact symmetries, the preferred height and any claimed mass bound must be checked on the field being used. Applying the finite measured height to the true smooth field requires its own comparison. No small whole curl, spatial curvature, or global reach follows from height and period compatibility alone.

## A single angular primitive with an exactly matched angular metric and both full hard rims

This section gives a physical alternative to the [Cartesian Poisson reconstruction](R938-one-registered-Gauss-field-gives-a-clamped-Cartesian-annulus-and-a-frequency-resolved-bound-on-its-actual-metric.md). The earlier [closed-latitude tangent primitive](R938-one-centered-primitive-of-the-latitude-tangent-builds-the-whole-two-ended-spindle-bridge.md) requires actual closed curves and end jets. Here the period and height construction supplies the two zero-mode conditions. The only additional endpoint adjustment uses the free-side second radial derivative of the inverse material angle.

Put $a=PT_1$, $b=Pe$ and $F=b_y-a_u=P\tau N$, with $\tau=N_u\cdot T_1-N_y\cdot e$. On each true rim, matching its full frame, Gauss direction and first derivatives gives $F=0$ by symmetry of its true second form. Assume the direction field has the necessary one-sided radial two-jets there and $N_u\cdot e\ne0$ everywhere on both rims. Both conditions can be met for the smaller-core construction. On the shoulder $N_u\cdot e=2/(r_++r_-)\ge1/13.91$ in its registered outward convention; on the positively curved core it exceeds $1.06P$. The inverse-longitude chart is regular near these ends.

First set $F_y=0$ on both free-side boundaries. For the finite control $\bar u=u+w$, $\bar Z=Z+\partial_\Theta M$, $\bar\phi=\phi+tw-M$, $M(y,\Theta)=\int_0^y t' w$, take $w=w_y=0$ at the ends, $M=0$ on the right rim, and prescribe on each rim
$$
 w_{yy}=-\frac{\tau_y}{N_u\cdot e}.
$$
Evaluate the right-hand side in the unmodified material chart and express it in the same rim longitude. No derivatives across the weld are used. At that rim $M,M_y,M_{yy}$ vanish. Differentiating at *fixed material angle* gives the exact finite relations $\bar N_{yy}=N_{yy}-w_{yy}N_u$ and $\bar N_{uy}=N_{uy}$. The new frame and its first derivatives agree there, so $\bar\tau_y=\tau_y+w_{yy}N_u\cdot e=0$. The prescribed ratio is odd under the vertical reflection and periodic by a half-turn. One realizes this adjustment at either end by $(y-i)^2\chi((y-i)/h)w_{yy}(i,\Theta)/2$ with a smooth cutoff. Subtract a smooth interior radial function times the resulting weighted integral to restore $M(T,\Theta)=0$ for all angles; use a support where $t'$ has one nonzero sign. As $h$ decreases, these changes tend uniformly to zero in $w,w_\Theta$ and $M_\Theta$, preserving $j>0$ and $|Z|<1$. Apply the sphere-disk height adjustment *after* this step, with disks avoiding the hard-rim directions. This order preserves the end correction, all periods and the final preferred height. A strict height bracket persists under the preliminary small change.

Let $\mathcal I_u$ be the zero-mean periodic angular primitive of a zero-mean field. With both periods and displacement now matched, the actual position
$$
 X(y,u)=\langle X_L\rangle+\int_0^y\langle a(z,\cdot)\rangle\,dz+
                          \mathcal I_u b(y,u)
$$
has
$$
 X_u=b,\quad X_y=a+\mathcal I_u F,\qquad
 X_{uu}=b_u,\quad X_{yu}=b_y,\quad X_{yy}=a_y+\mathcal I_u(F_y).
$$
Indeed $\langle b\rangle=\langle F\rangle=0$ on every latitude. Both end positions are determined by their true mean and angular derivative. $F=F_y=0$ at the ends gives the remaining full physical jets: $a_y$ and $b_y$ are the true derivatives there from the common metric connection and first Gauss data. Thus $|X_u|^2=P^2$ at every material point. The other two Gram entries involve only $\mathcal I_u F$. For example $\delta=\sup|\mathcal I_u F|/P$ gives normalized operator error at most $2\delta+\delta^2$. This trial has a different regularity cost from the Poisson construction: the radial second derivative involves $\mathcal I_u F_y$. Neither this derivative nor the curvature can be bounded just by the height fit.

The exact metric and shape can be checked using two scalar distortions and one angle. Expand
$$
 P^{-1}\mathcal I_u F=\alpha e+\beta T_1+\gamma N,\quad
 w=|1+\beta+i\gamma|,\quad \theta=\arg(1+\beta+i\gamma).
$$
On the immersed part $w>0$ the actual normalized metric in $(u,y)$ is $\bigl(\begin{smallmatrix}1&\alpha\\\alpha&\alpha^2+w^2\end{smallmatrix}\bigr)$. Exact equality requires just $\alpha=0$ and $w=1$. The actual outward normal is $\widehat N=\cos\theta\,N-\sin\theta\,T_1$. Put $c_\theta=\cos\theta$, $s_\theta=\sin\theta$. The normalized second form entries in those original coordinates are
$$
 L=-[c_\theta(N_u\cdot e)+t s_\theta]/P,\quad
 M=-c_\theta(N_y\cdot e)/P,\quad
 Q=[-\alpha c_\theta(N_y\cdot e)+w(\theta_y-N_y\cdot T_1)]/P.
$$
Indeed $X_y=P[\alpha e+w(c_\theta T_1+s_\theta N)]$. Upon differentiation the $\alpha_y,w_y$ terms are tangent, and differentiating the rotated radial direction gives normal component $\theta_y-N_y\cdot T_1$. The other two entries follow from $X_{uu}=(Pe)_u$ and $X_{uy}=(Pe)_y$. In the true world orthonormal frame the entries are $L,(M-\alpha L)/w,(Q-2\alpha M+\alpha^2 L)/w^2$. This retains the correct normal component of $\mathcal I_u F_y$ without charging all its tangential derivatives as physical bending. The formulas do not assert the existence of a nonzero-error exact solution. If the actual map is everywhere exactly isometric, projecting $e_u,e_y$ onto the actual radial unit direction imposes the further identities $t(c_\theta-1)=(N_u\cdot e)s_\theta$ and $(N_y\cdot e)s_\theta=0$ automatically.

At internal spline knots a piecewise smooth $F$ can have different one-sided $F_y$. When this happens the preceding formula initially describes one $C^1$, piecewise $C^2$ position. It can be made globally $C^2$ while preserving both end collars and $|X_u|^2=P^2$ exactly. Assume the piecewise construction is smooth in the angle to the indicated orders, $P\in C^2$, $b,b_y$ are continuous and $b_{yy}$ is bounded in the smooth pieces. In disjoint radial neighborhoods of the interior knots, mollify $X$ only in the radial variable, with cutoffs equal to one near each knot and zero before the ends. Denote the result by $\widetilde X$. There is no delta term in the second radial derivative of $b$ since $b_y$ is continuous. Hence $\widetilde b=\widetilde X_u$ has uniformly bounded $\widetilde b_{yy}$. Moreover $|\widetilde b|\to P$ through two radial derivatives. For the second derivative, write $n_b=b/|b|$. In each piece
$$
 P''=n_b\cdot b_{yy}+\frac{|(I-n_b n_b^t)b_y|^2}{|b|}.
$$
The direction $n_b$ is uniformly continuous and $b_{yy}$ is bounded. It can therefore be taken outside a shrinking convolution with uniformly vanishing error. The other term is continuous, and so is $P''$. This proves the claim after mollification. The cutoff transition regions lie in smooth pieces. The angular and mixed derivatives needed for the normalized arclength map converge there and near the knots by the same continuity of $b,b_y,b_u$.

On each complete mollified latitude rescale about a fixed origin by $2\pi P/\int|\widetilde b|\,du$ and then reparametrize by normalized arclength, fixing the initial angular mark. The reparametrization is the inverse of $u\mapsto2\pi\int_0^u|\widetilde b|\,dv/\int|\widetilde b|\,dv$. Its derivative is positive and it converges in $C^2$ to the identity by the preceding estimates. The scale also tends to one in $C^2$. This is a single $C^2$ position with actual angular metric $P^2$, true hard-end jets and the other Gram estimate up to $o(1)$. On any compact immersed input with a uniform bound $B$ for the one-sided physical absolute principal curvatures, the smoothed positions have principal curvatures at most $B+o(1)$. In fact the first form and normal converge uniformly. Near a knot the new Hessian is an average of one-sided Hessians in a common limiting tangent frame, with uniformly vanishing errors from the normal and metric coefficients since all Hessians stay bounded. This preserves the two signed quadratic-form bounds up to $o(1)$. Normalized arclength changes the labels, and the preceding spatial scale is $C^2$-close to one. For an arbitrary numerical candidate the requisite piecewise bounds, immersion, and two-point inequalities remain to be established on its own position.
