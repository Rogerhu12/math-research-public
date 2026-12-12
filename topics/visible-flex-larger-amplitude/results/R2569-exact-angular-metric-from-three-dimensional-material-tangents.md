# R2569. Differentiating R2160’s exact angular normalization and pricing the two remaining metric entries

**Proved.** R2160 already constructs this three-dimensional angular normalization on the actual R2151 sphere, including closure, its pole two-jets, physical joins, and the two freely variable components of the unit tangent. We give its full derivative with respect to a trial Cartesian position, exact prices for the remaining two Gram entries, and radial derivative bounds for their control. Applying the completed R2259 certificate sharpens its position bound. The same differentiated construction is implemented on the two difficult B initial-surface refinements identified below.

Write $x$ for a regular radial parameter, $q$ for longitude of period $2\pi$, $g$ for the metric of the fixed physical initial sphere and $Z(x,q,t)$ for a trial position. All surfaces and the target metric have the same two orthogonal vertical mirrors, with their fixed longitudes. On the regular part assume $v=|Z_q|>0$. At either pole use the native Cartesian disk described below. Assume the native one-sided jets of each radial order through two, together with their angular derivatives used below, extend continuously across each join in its physical chart. The finite native angular expansions of R2151 and its stated B trials have this property. Use continuous time-dependent data with the same bounds. Put
$$
 s=\sqrt{g_{qq}},\qquad T=Z_q/v,\qquad
 Y=\bar Z+\mathcal I(sT),\qquad
 \bar Z=(2\pi)^{-1}\int_0^{2\pi}Z\,dq .
$$
Here $\mathcal I f$ is the unique periodic, mean-zero primitive of a continuous zero-mean vector field. Equivalently its nonconstant Fourier multipliers are $1/(im)$. In particular one integrates all three ambient components of the actual unit tangent. Zero horizontal projected speed anywhere on a regular circle is allowed.

**Closure, equivariance and price.** For each vertical mirror $M_i$, let $\rho_i$ be its action on longitude. Then $Z_q(\rho_i q)=-M_i Z_q(q)$, and $s,v$ are even. Therefore $\int sT$ belongs to both $(-1)$ eigenspaces of $M_i$. These eigenspaces are two distinct horizontal lines, so the integral vanishes. Uniqueness of the centered primitive retains both mirrors. It also commutes with reflection across the waist. Consequently $Y_q=sT$, $|Y_q|^2=g_{qq}$, and $Y=Z$ whenever the speeds already agree. In particular $Y(0)=Z(0)$ when $t=0$ and $Z(0)$ defines $g$. Away from the poles, the differential in a twice-mirrored trial direction $V$ is
$$
 D Y[V]=\bar V+\mathcal I\big[(s/v)(I-TT^\top)V_q\big].
$$
This gives actual ambient trial directions even on an overhanging circle.

Let $\lambda=s/v$, $\Delta=Y-Z=\mathcal I[(\lambda-1)Z_q]$. The centered periodic primitive has $\|\mathcal I f\|_\infty\le(\pi/2)\|f\|_\infty$. Indeed its convolution kernel, using normalized angular measure, is $\pi-\theta$ on $0<\theta<2\pi$. Differentiating under the integral gives for $j=0,1,2$
$$
 \|\partial_x^j\Delta\|_\infty\le {\pi\over2}
 \sum_{k=0}^j{j\choose k}\|\partial_x^k(\lambda-1)\|_\infty
             \|\partial_x^{j-k}Z_q\|_\infty .
$$
All norms here may be restricted to one circle. In particular no unresolved rotation angle or phase enters this estimate. With $E=g_{xx},F=g_{xq},G=g_{qq},S=E-F^2/G$, the two unwhitened errors are exactly
$$
 d=|Z_x|^2-E+2Z_x\cdot\Delta_x+|\Delta_x|^2,\qquad
 l=\lambda Z_x\cdot Z_q-F+\lambda\Delta_x\cdot Z_q .
$$
The target-orthonormal frame $(\partial_x-(F/G)\partial_q)/\sqrt S$, $\partial_q/\sqrt G$ gives the error matrix $\left(\begin{smallmatrix}a&b\\b&0\end{smallmatrix}\right)$ with $a=(d-2Fl/G)/S$, $b=l/\sqrt{SG}$. The exact relative operator error and squared Frobenius error are respectively
$$
 { |a|+\sqrt{a^2+4b^2}\over2},\qquad a^2+2b^2 .
$$
Thus an independent held grid may measure both its worst direction and its RMS using the same physical sphere and metric.

**The pole and seam two-jets.** First align the initial and trial horizontal pole derivatives as in R2533 (use the common diagonal horizontal scaling at reflected pole pairs). Keep this scaling constant near each pole, with its time-zero value the identity. In a polar chart $p=r(\cos q,\sin q)$ the aligned position expands as
$$
 Z=P_*+r A(q)+\tfrac12 r^2 B(q)e_z+O(r^3),\qquad
 A(q)=(a_0\cos q,b_0\sin q,0).
$$
Here $P_*$ lies on the vertical axis, $a_0b_0\ne0$, and $B$ is the restriction of the actual vertical quadratic form to the unit circle. The two mirrors eliminate horizontal quadratic and vertical linear terms. The native polynomial pieces at the pole give uniform angular derivatives and differentiated remainders up to the order used here. Since the reference has the same $A$, both of the positive speeds divided by $r$ have leading value $|A_q|$ and vanishing linear radial term: the $r^2$ term of the position is vertical. Thus $\lambda-1=O(r^2)$ with the corresponding differentiated estimates. The horizontal part of $\Delta$ is $O(r^3)$ and its vertical part $O(r^4)$, including their first two Cartesian derivatives with loss of at most one power of $r$ per derivative. Indeed $\partial_{p_i}$ is a bounded angular combination of $\partial_r$ and $r^{-1}\partial_q$, while $\mathcal I$ and angular differentiation retain these radial orders. Integrating never alters the original quadratic vertical coefficient. Defining $\Delta=0$ at the pole gives a $C^2$ extension with zero two-jet there.

If two pieces meet at $r=r(x)$, their common position and derivatives in the physical chart give common angular derivatives and scalar speed. The whole position construction commutes with the radial substitution, so $\Delta_x=r_x\Delta_r$ and $\Delta_{xx}=r_x^2\Delta_{rr}+r_{xx}\Delta_r$. The same argument handles angular and mixed jets. At the waist $Y(-x,q)=M_zY(x,q)$, and the input's physical one-sided identities give the horizontal first radial derivative and the vertical zeroth and second radial derivatives zero there. This proves full two-jet matching also under the waist doubling. Uniform differentiated pole estimates, bounded denominators on the compact regular charts, and continuity in each native coefficient imply $C^2$ continuity of the resulting three-slab movie.

**A numerical constant from the already certified initial sphere.** On R2151, take $\epsilon=7.400849\,10^{-9}$ from R2259. At a pole, each of the two positive horizontal singular values of the original movie differs from its respective initial value by a factor in $[\sqrt{1-\epsilon},\sqrt{1+\epsilon}]$. A single diagonal scaling $L$ (vertical entry one) therefore has singular values between $1/\sqrt{1+\epsilon}$ and $1/\sqrt{1-\epsilon}$ throughout the sphere. Apply it to the original movie and set $Z=L F_t$. The pole alignment above holds at both mirrored poles, $\|L-I\|<3.71\,10^{-9}$, and the angular speed ratio, on every regular circle and in its polar limit, obeys
$$
 \sqrt{(1-\epsilon)/(1+\epsilon)}\ \le\lambda\le\
 \sqrt{(1+\epsilon)/(1-\epsilon)},\qquad |\lambda-1|<7.400851\,10^{-9}.
$$
In particular, the fixed R2160 length estimate $\|Y-F_t\|_\infty\le57D_0[(1/\sqrt{1-\epsilon}-1)\sqrt{1+\epsilon}+2(\sqrt{(1+\epsilon)/(1-\epsilon)}-1)]$ and R2194’s $D_0<3.30655$ now give $\|Y-F_t\|_\infty<3.50\,10^{-6}$ throughout the actual movie. The $j=0$ inequality also prices individual circles. A bound on the first two radial derivatives of the signed speed error is still needed to infer a whole-movie reach or a full relative Gram bound for this transformed movie.

**Numerical reproduction of the two difficult B trials.** The full three-dimensional primitive, true position differentiation, mixed and radial fit, and two independently shifted physical grids are implemented in commit 39d42e8f158826e14f1a44ccbd19cde0a4f7294d, file .github/workflows/larger-6b811939-spatial-four-fans-1661.yml. Use matrix $(part,level)\in\{0,1\}\times\{0,2\}$. Part 0 uses the measured $t=.972$ fifth native layer from run 48954924037, artifact 16610290937, archive SHA-256 6ed8f5ddca6fd6554f1ac1003c38d11913c4213e86e529ba655b31dd8ae91073, coefficient SHA-256 cc15948837c0700faa392186a7684850cc42bb85c2f8fac9717968ddaccf2b13. Part 1 uses $t=31/48$ and the fourth layer from Chrono part 15, run 48949350509, artifact 16609797856, archive e3fe2d12bd290c81fc61d9c92484d47a5dc78bb37dba134fd54ae21fa1e8688a, coefficient 934078c3a89ce54bf2419055d0f4e16cf5f7b77df1c5d45c437ae68abbde3511. Both trials retain their actual B initial surface. Each grid recomputes the full physical geometry and Fourier primitive at its own nodes, and outputs the global peak and sample-weighted Frobenius RMS for the unmodified, retracted, and optimized surfaces. Numerical acceptance of either difficult clock requires its actual output. The analytical statement establishes one metric component on the whole sphere and the exact price of the remaining two.

The immediate predecessor is [R2160, A closed global angular normalization on the physical fine sphere, through both poles](R2160-a-closed-global-angular-normalization-on-the-physical-fine-sphere.md). The neighboring topic’s R935, “Conformal centering and direct integration of the actual material latitude tangents,” treats latitude tangent integration with conformal centering.
