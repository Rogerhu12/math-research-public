# A real positive cap from the boundary curve of its Gauss image

**Proved.** Take the [common polar metric](./R940-the-full-belt-and-two-changing-positive-polar-disks-with-one-common-connection-and-one-scalar-curl.md) with radius $\rho=.6$ and angular extent $U=.45$. Use the two vertical mirrors as there. On the circle bounding this entire disk prescribe the vertical component of the normal as a function of its **actual spatial longitude** $q$,
$$
             p_b(q)=\cos U+d(q).
$$
For every sufficiently small mirror-even $C^{4,\alpha}$ perturbation $d$, $0<\alpha<1$, with $\int_0^{2\pi} d(q)\,dq=0$, there is an actual $C^{2,\alpha}$ isometric embedding of the disk realizing this condition. It is unique near the round embedding after fixing translation and the axial phase. Families continuous in that norm give embeddings continuous in spatial $C^2$. This includes the whole pole and prescribes a function, not just the two pole curvatures. The result works for every fixed $0<U<\pi/2$, with smallness depending on $U$.

The material location on this boundary of each prescribed longitude is **output**. This matters in joining the cap to an open belt. Below we also prove uniqueness from this boundary input without perturbative smallness in an inverse-longitude class.

## A nonsingular boundary problem on the closed disk

Use the ordinary polar coordinates $(u,\phi)$ of the round disk, metric $g=\rho^2(du^2+\sin^2 u\,d\phi^2)$, and smooth conformal disk coordinates $(x,y)=\tan(u/2)(\cos\phi,\sin\phi)$. Let $z_0=\rho\cos u$, $p_0=\cos u$. For a candidate spatial height $z$ set
$$
 p=\sqrt{1-|\nabla z|_g^2},\qquad
 B(z)=\det_g\nabla^2 z-\rho^{-2}(1-|\nabla z|_g^2),\qquad
 \gamma=g-dz^2 .
$$
Use heights in a $C^{2,\alpha}$ neighborhood of $z_0$, even under each coordinate reflection and with $\int(z-z_0)\,dA_g=0$. Here $p>0$ and $\gamma$ is positive. The equation $B(z)=0$ gives flatness of $\gamma$. For smooth $z$ its curvature is $K_g/p^2-\det_g\nabla^2z/p^4$, by applying Gauss to the graph in $g-dZ^2$ with a unit timelike normal. In fact the ambient tangent curvature numerator in a $g$-orthonormal pair is $K_g$, the second form is $\pm\nabla^2 z/p$ with negative normal square, and the area squared is $p^2$. At the stated regularity use smooth approximation in $C^2$ for this identity for the exterior derivative of the connection in distributions.

We describe the function $q[z]$ on the boundary even for heights not yet satisfying $B=0$. Let $\sigma$ be the positive symmetric square root coframe of $\gamma$ in $(x,y)$, and choose the connection one-form $\omega$ by
$$
              d\sigma=-J_2\,\omega\wedge\sigma,
$$
where $J_2$ is rotation by $\pi/2$ on the two components. Thus $R(\theta)\sigma$ is closed when $d\theta=\omega$, with $R$ the usual rotation. The connection is $C^{0,\alpha}$ and smooth as a function of the height in these Banach spaces. On the boundary integrate $\omega(\partial_\phi)$ minus its angular mean from $0$ to $\phi$ to define $\theta_b$. For either mirror the connection changes sign under pullback, by conjugating $J_2$ by the reflection, and the angular coefficient is even under the corresponding angle reflection. Its mean-subtracted integral is odd and vanishes on both axes. Define
$$
               V_b=-p\,R(\theta_b)\sigma(\nabla^\gamma z).
$$
Then $q[z]$ is the argument of $V_b$, with lift starting at zero. At the base solution $\sigma$ is the differential of the horizontal projection of the round cap (a positive symmetric radial derivative matrix), so $V_b=\sin U(\cos\phi,\sin\phi)$. Nearby $q[z]-\phi$ is a smooth function of $z$ in $C^{1,\alpha}$, with the required reflection parity, and $q[z]$ is increasing. For a solution of $B=0$, $\omega$ is closed on the entire disk. Integrate it from the origin and use the zero axial phase there. The resulting function is odd under the mirrors and restricts to $\theta_b$ since the boundary mean vanishes. Integrating $R(\theta)\sigma$ gives the horizontal position $Y$ with $Y(0)=0$. This uses the elementary primitive theorem also for continuous distributionally closed forms, by local smoothing and then path integration. Now $(Y,z)$ has first form $g$ and upward unit normal $(-p\,dY(\nabla^\gamma z),p)$. Thus the boundary formula is the true longitude on a solution. The primitives depend continuously in $C^{1,\alpha}$ and $C^{2,\alpha}$ respectively. Close to the round cap this is an embedding, for instance by the uniform positivity of the symmetric part of $dY$ on the convex conformal disk.

## Exact solution and automatic compatibility

Use one auxiliary **constant** $\mu$. Solve for $(z,\mu)$ by setting the following two expressions equal to zero:
$$
             B(z),\qquad p|_{\partial}-\cos U-d(q[z])-\mu.
$$
This is a continuously differentiable map into mirror-even $C^{0,\alpha}$ interior and $C^{1,\alpha}$ boundary data. The extra derivatives allowed on $d$ suffice for ordinary composition in these spaces, by Taylor's formula with integral remainder. At $d=0,z=z_0,\mu=0$ the derivative in the unknowns, on increments $w,m$, is
$$
 -\frac{p_0^3}{\rho}\operatorname{div}_g(p_0^{-2}\nabla w),
                 \qquad \tan U\,\partial_{\nu_g} w-m.
$$
Indeed $\nabla^2z_0=-p_0g/\rho$ and $\nabla z_0=\rho\nabla p_0$. The unit conormal points toward increasing $u$. This pair is an isomorphism on the mean-normalized space with the scalar coordinate. To see surjectivity first remove the smooth nonzero factors in conformal coordinates to obtain the Euclidean Laplacian plus a smooth first-order term, and the Euclidean outward derivative minus a positive constant times $m$. Without the first-order term choose $m$ by the unique flux compatibility condition and solve by the classical Neumann theorem, fixing the additive constant by the given weighted mean. See G. Nardi, [Schauder estimate for solutions of Poisson's equation with Neumann boundary condition](https://ems.press/content/serial-article-files/44281), 2014, Theorems 3.1 and 4.1. Reflection invariance follows by uniqueness. The first-order perturbation is compact from $C^{2,\alpha}$ to $C^{0,\alpha}$. For a homogeneous solution of the full pair the divergence equation integrated over the disk forces $m=0$, then integration against $w$ gives $\nabla w=0$. The mean fixes $w=0$, proving the claim by the compact operator alternative.

The implicit function theorem gives a unique small solution and continuous dependence. Its Gauss map lies in the upper hemisphere and stays close to that of the round cap in $C^1$. By Gauss the signed area is the prescribed $2\pi(1-\cos U)$. Equivalently integrate the smooth area primitive $(1-p)dq$ on the hemisphere along the boundary to get
$$
          2\pi(1-\cos U)=\int_0^{2\pi}(1-\cos U-d(q)-\mu)\,dq .
$$
The zero mean forces $\mu=0$. These area and Stokes identities hold for $C^1$ normal maps as well by smooth approximation. Conversely a nearby isometry with the stated phase and normalization has this height equation by Gauss and its horizontal map is the indicated developing map. This proves local uniqueness.

## Exact cap response and a comparison bound even for large data

On an annulus of a rotational metric $dr^2+a^2ds^2$ let $v=-a'(r)>0$, $J=v_r>0$, $A=aJ$, and use the [inverse longitude equations](./R940-the-full-belt-and-two-changing-positive-polar-disks-with-one-common-connection-and-one-scalar-curl.md). Assume $q_s>0$ with no normal pole on the annulus, $q(0,r)=0$ and unit winding, with the prescribed mirror phase. At fixed $q$ write $s=S(q,v)$ and set
$$
 P(q,v)=\int_0^q p(\xi,v)\,d\xi,\qquad
 P_v=S,\qquad \beta=vP_v-P,\qquad W=1-P_q^2 .
$$
Indeed $p_v=S_q$ by signed area. This gives a $C^2$ potential already for $C^2$ positions. Its increment over a longitude turn is $2\pi C v$ for a cap extending to a regular north pole with $v\to1/C$, $p\to1$, or when this increment is given on one boundary. Put $M=W\cos\beta+P_{qq}\sin\beta$. Positive parallel normal curvature is exactly $M>0$, since the entry is $M/(a S_q\sqrt W)$. Transforming the remaining curl to fixed $q$ gives
$$
 a M S_r=W\sin\beta-p_q\cos\beta+aJ\sin\beta\,S_q^2.
$$
Thus the **single** equation for $P$ is
$$
 F=\cos\beta(P_{qq}+AW P_{vv})
       +\sin\beta\big(A(P_{qq}P_{vv}-P_{qv}^2)-W\big)=0.        \tag{1}
$$
Conversely with the increment and mirrors as above and $P(0,v)=0$, $S_q>0$, $W>0$, these formulas solve signed area and the full curl, giving position differentials by the cited frame equations. For the symbol matrix with diagonal entries $F_{qq}^*,F_{vv}^*$ denoting the derivatives with respect to the corresponding pure second derivatives and off-diagonal half the mixed derivative, direct expansion gives
$$
        F_{vv}^*=A M,\qquad
        \det F^*=A(W+\sin\beta\,F).
$$
This proves strict ellipticity on the indicated branch. It also shows the sign change of the determinant on a negative-curvature strip with $v$ a valid coordinate.

For two such solutions on a compact positive strip with common $a$, $M_i>0$, put $w=(P_1-P_2)/v$. Then
$$
               \sup |w|\ \le\ \sup_{\text{two boundaries}} |w|.       \tag{2}
$$
At any interior maximum of $w$, $P_q$ and $\beta$ coincide for both solutions. Along the segment between their jets at that point $F^*$ is affine since these lower arguments coincide. Both endpoint matrices are positive definite, so uniform positivity persists on this whole segment and locally in $(q,v)$. Subtract (1) by integration of its derivative along the segment there. The equation for $w$ is linear elliptic with continuous bounded coefficients and **no** zeroth-order term since adding a constant times $v$ to $P$ leaves $F$ invariant. The strong maximum principle makes the maximum set open in the interior. By connectedness and periodicity this proves the upper bound and the same proof applies to $-w$. On a cap one takes the inner boundary to the pole, since $p\to 1$ uniformly gives $P_1-P_2\to0$ there. Hence two such caps with identical boundary normal curve have identical $P$, $S$ and frames and differ at most by translation.

The constructed caps are in this class. In conformal coordinates the horizontal normal vanishes at the pole by the two mirrors and its derivative is uniformly close to the round one. Near the pole, its determinant with its angular derivative is bounded below by a positive constant times the squared conformal radius, by integrating the radial derivative from zero and using the uniform $C^1$ closeness. Away from the pole the strict longitude and curvature inequalities follow by compactness. This proves that the response $S=P_v$ is inherent to the cap problem, not an independent adjustable parameter.

In particular for the full spherical cap prescribed above, one can give the incoming $p_b$ directly, compute the resulting $S_b$, and compare it to the actual material label of that longitude on the strip approaching the cap. If the metric extends smoothly, $p_b$ and $S_b$ match as functions, and the nondegenerate branch and mirror phase hold, the normals and differentials match and so do their first derivatives. Indeed angular derivatives agree and the preceding formula for $S_r$ and $p_r=J S_q$ determine the transverse derivatives. Integrating the matching differentials gives a $C^2$ join up to translation. This still requires solving the intervening transition from the waist. Nothing here asserts that the particular algebraic normal interpolation of the linked construction meets that response.
