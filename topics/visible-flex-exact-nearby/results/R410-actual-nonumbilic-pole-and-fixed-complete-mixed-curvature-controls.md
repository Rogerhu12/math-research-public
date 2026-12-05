# R410. The actual complete-mixed cap has a strictly nonumbilic pole and its positive cuts admit finite circular controls

Take the **same frozen $p=0$ negative body and positive cap of R407**. Choose Cartesian material coordinates at the positive pole whose first axis is $\theta=0$. Its two polar principal curvatures obey $\kappa_x>\kappa_y>0$. This holds for the genuine limiting cap and for every sufficiently small strict positive cut in the R407 construction when its smooth boundary primitives are obtained by the symmetric heat kernel.

For any finite list of distinct positive integers $j_1,\ldots,j_N$, and each sufficiently late such genuine smooth cut, keep its **entire physical mixed boundary entry fixed**. Vary its rotational metric by radial profiles compactly supported in any prescribed punctured neighborhood of the pole. The resulting true positive disks realize an open neighborhood of the original $N$ circular-curvature moments
$$
     \big(\langle C,\cos(2j_1\theta)\rangle,\ldots,
           \langle C,\cos(2j_N\theta)\rangle\big).
$$
Each profile is zero near both the rim and the pole. The center of this open image is the actual output of the chosen cut. The assertion supplies no common image radius for growing $N$ or shrinking cut, and it does not prescribe the limiting circular row.

## Strict ordering on a whole wedge at the true boundary

Write $Q=Q_*$ for the genuine primitive in [R407](R407-complete-frozen-negative-mixed-curvature-attained-by-a-genuine-positive-cap.md) and $Q_{48}$ for its R399/R405 comparison. The two material reflections give evenness and $\pi$ periodicity. Let $\mathcal S$ interchange the two material axes. On the wedge $|\theta|\le\pi/4$ consider $w_b(\theta)=Q(\pi/2-\theta)-Q(\theta)$. In the exact polynomial $Q_{48}=a_*^2\sum_{j=1}^{48} b_{2j}\cos(2j\theta)/(2j)$ the interchange multiplies each cosine by $(-1)^j$. For odd $j$, write $t=\pi/2-2|\theta|$; then $|\cos(2j\theta)|=|\sin jt|\le j\sin t=j\cos(2\theta)$. The first coefficient is negative. In units $10^{-21}$, its absolute numerator is $161229027357508000000$ and the sum of the remaining odd-$j$ absolute numerators is $22549574430277711419$. These are finite integer sums of the fixed signed decimals in the [R399 checker](R399-physical-mixed-disk-check.mjs). Consequently
$$
 Q_{48}(\pi/2-\theta)-Q_{48}(\theta)
    \ge a_*^2 (|b_2|-.022550)\cos(2\theta).
$$
The R407 comparison gives $\|(Q-Q_{48})'\|_\infty<.001888$. Reflection reduces the distance between the two arguments to $t$ even for negative $\theta$. On $[0,\pi/2]$, $t\le(\pi/2)\sin t$. Since $a_*\ge1$, we obtain on the **entire closed wedge**
$$
                    w_b(\theta)\ge .135\cos(2\theta).              \tag{1}
$$

Use the circle heat flow at time $\tau>0$ to smooth $Q$. It commutes with the two reflections and $\mathcal S$. The smoothed difference $w_{b,\tau}$ satisfies the one-dimensional heat equation on this wedge with zero values at its edges. The comparison principle applied to (1) gives $w_{b,\tau}\ge .135e^{-4\tau}\cos(2\theta)$. The R399 mixed boxes are preserved under heat convolution, and $Q_\tau'\to Q'$ uniformly.

## Transfer to the genuine polar Hessian

Let $q$ be the true Codazzi primitive of a disk, with its value at the pole fixed to zero. The reflected primitive $q\circ\mathcal S$ belongs to the reflected true tensor on the same rotational metric. Their difference $w=q\circ\mathcal S-q$ solves the strictly elliptic homogeneous comparison equation of [R399](R399-finite-amplitude-full-physical-mixed-curvature-chart-on-the-R395-disks.md) on the positive interior. On either diagonal side it vanishes: one side is the fixed line of $\mathcal S$ and the other is fixed up to the material half-turn. Its value at the vertex is zero. On each smoothed strict disk its outer boundary values are nonnegative and positive in the open wedge. Applying the maximum principle on the sector, followed by the strong maximum principle at interior points, gives $w>0$ in the whole open sector. The limiting R407 primitive is the uniform limit on compact disks and extends continuously to its value at the root. Thus its $w$ is nonnegative; it cannot vanish identically because its boundary has (1). The strong maximum principle again gives strict positivity in the open positive sector.

On the spherical polar neighborhood use the gnomonic Cartesian coordinate $z=re_\theta$. By [R408](R408-lipschitz-transfer-of-the-complete-weak-circular-row.md) there is a smooth strictly convex potential $G$ with $G(0)=0$, $DG(0)=0$, and $q=G-z\cdot DG$. The polar Hessian of $G$ is the polar second form because the R408 radial and angular rescalings equal one at $0$. Uniqueness in that normalization transfers the material symmetries to $G$. Put $U=G\circ\mathcal S-G$. Then $U/r\to0$ at the pole and
$$
  (U/r)_r=-w/r^2<0,\qquad E:D^2U=0,\qquad
  E=\operatorname{cof}\big((D^2(G\circ\mathcal S)+D^2G)/2\big).
$$
The equation follows by subtracting the equal gnomonic Monge–Ampère determinants; $E$ is smooth and positive definite on a smaller closed polar disk. In particular $W=-U>0$ on its open wedge and $W=0$ on its sides.

Rotate coordinates to put the two wedge sides on $s=0$ and $t=0$, so the wedge is a quadrant. Its side reflections either preserve the two summands in the averaged tensor or interchange them. Thus $E_{st}$ is odd separately in $s$ and $t$, and Taylor's integral identity gives $|E_{st}|\le C st$ on a small quadrant. Write $L=E:D^2$. Choose $\lambda>0$ with $E_{ss},E_{tt}\ge\lambda$ there. For $P=st(1+k(s^2+t^2))$,
$$
 LP=2E_{st}+6kst(E_{ss}+E_{tt})+6k(s^2+t^2)E_{st}.
$$
Choose $k> (C+1)/(3\lambda)$ and then a sufficiently small fixed arc radius $r_1>0$. This gives $LP\ge0$ on the quarter disk of that radius. On the arc's open portion $W/P>0$. At either endpoint of the arc the ordinary Hopf lemma on the straight side, applied away from the pole and in a neighborhood larger than the quarter disk, gives a strictly positive inward normal derivative for $W$. The corresponding derivative of $P$ is strictly positive. Thus $W/P$ on the arc has a positive lower bound $\epsilon$. The side values are both zero, so the minimum principle for $W-\epsilon P$ gives $W\ge\epsilon P$ throughout the quarter disk. Along the wedge bisector this is a positive quadratic lower bound. In the original first material direction,
$$
       W(re_x)=\tfrac12(\kappa_x-\kappa_y)r^2+o(r^2).
$$
This proves the claimed strict ordering for each actual disk, including the limiting one; quantitative pole separation uniform in the cut is not used.

## The fixed physical mixed-boundary chart and its true quarter constraint

For a small positive heat-smoothed cut the whole physical row is $B=-Q_\tau'/a_\epsilon^2$, in the outward normal convention. Its own quarter variation is
$$
 V_{\epsilon,\tau}=\int_0^{\pi/2}
         \sqrt{a_\epsilon'^2+a_\epsilon^2 B(\theta)^2}\,d\theta .
$$
It converges to the same integral on the frozen negative root since $a_\epsilon,a_\epsilon'$ converge to the matching material root values (up to the irrelevant radial orientation of the squared slope) and $Q_\tau'\to Q_*'$ uniformly. The strict R394 bound there is $V<1.171064<\arccos(1/3)$. Thus the actual positive cuts eventually satisfy the strict quarter hypothesis.

For the positive fixed-physical-$B$ chart, the bulk linearization with its complete homogeneous mixed boundary condition is invertible. This is the index-zero statement and trivial-kernel primitive maximum principle in R399, including the inhomogeneous bulk row in a fixed high Hölder space. The implicit function theorem applies to actual small radial metric variations supported in the interior. We show precisely which annihilator remains when reading out the circular row instead of the mixed row.

Let a smooth symmetric boundary function $\psi$ annihilate $\int\psi\,\dot C$ for all radial variations in a prescribed punctured polar neighborhood. Apply the interior virtual-work argument of [R397](R397-polar-radial-control-of-every-finite-mixed-row-list.md) using this fixed-$B$ linear chart. For arbitrary reflection-invariant compactly supported metric tests the induced interior functional is a tensor distribution $\sigma$. Compactly supported ambient displacements induce zero boundary data and output by uniqueness in the linear chart, giving $\operatorname{div}\sigma=0$, $\sigma:II=0$. As proved in R397, its cofactor is a smooth elliptic homogeneous linear Codazzi field; its first nonzero polar Taylor term is detected by the circular metric variations whenever $\kappa_x\ne\kappa_y$. This requires only the nonumbilicity and the bulk equations, not a boundary type. The hypotheses hold at the actual positive pole proved above. Consequently the stress vanishes throughout the connected interior, so the functional also annihilates all compactly supported interior metric variations.

On the fixed metric at the rim a free circular variation has $\dot C=t$, $\dot B=0$ and $\dot A=-At/C$. Here $t$ is any smooth even, $\pi$-periodic test. Differentiate the quarter endpoint angle of the frame ODE at the actual disk. In the notation of R389/R397 its derivative is
$$
                  \mathcal P(t)=\int_0^{\pi/2} w_C(\theta)t(\theta)\,d\theta .
$$
The strictly recognized quarter bound gives $w_C$ continuous and of a single strict sign. Endpoint radius and slope are fixed. For completeness all $t\in\ker\mathcal P$ are realized in the closure of responses to unrestricted interior metric variations as follows. Pick $t_1$ with $\mathcal P(t_1)\ne0$ (a constant suffices). Vary the boundary value as $C+\lambda t+\eta t_1$, keeping the full $B$ exactly fixed and completing $A=(K+B^2)/C$ pointwise. The ordinary implicit theorem on the quarter angle gives $\eta(\lambda)$ with $\eta'(0)=0$. Integrate the starting frame and position to both mirror planes. Their orientations are perpendicular by construction; the two affine planes meet, so there is no extra position condition. The tangent is normal to each endpoint plane since $B=0$ on each axis and the boundary frame is reflected there. Choosing the initial mirror configuration and reflecting the integrated quarter extends positions and frames periodically with the same material symmetries, as in the frame construction of R397.

Keep the original metric jet at the rim to any prescribed finite order. The two Codazzi equations solve recursively for all desired radial derivatives of $B,C$, with the Gauss equation eliminating $A$ since $C>0$. Applying the radial Gauss–Weingarten equations to the constructed periodic boundary positions and frames gives compatible periodic position jets: angular compatibility at each successive order is the differentiated angular equation using Gauss and Codazzi at the preceding order. Differentiate in $\lambda$, extend this finite polynomial in the inward collar variable with a smooth cutoff, and regard it as an ambient displacement along the actual cap. Its induced first-metric variation vanishes to the prescribed order at the rim and has the desired $\dot B=0,\dot C=t$ there. Fixed-$B$ linear uniqueness identifies the return. Truncating the metric variation off a collar of width tending to zero approximates it by compactly supported interior variations in any fixed required $C^{d,\alpha}$ norm, taking the prescribed vanishing order above $d+\alpha$. Hence the chosen $\psi$ annihilates every such $t$.

It follows from this single kernel condition that $\psi$ is a scalar multiple of $w_C$ on the quadrant, by testing smooth bumps in its interior. Conversely every actual rim response to these metric variations has zero period variation. In particular a linear combination of the listed nonconstant cosines cannot be a nonzero multiple of $w_C$: its quadrant mean is zero, while $w_C$ has strict sign. Orthogonality gives that every coefficient of the combination vanishes. Thus the derivatives of the radial responses span the whole specified finite-dimensional output. Select finitely many smooth radial profiles whose outputs give a nonsingular square matrix. The positive metric and true strict disk persist for sufficiently small profile coefficients in the R399 fixed-$B$ implicit chart. The ordinary finite-dimensional inverse theorem now proves the genuine local open image asserted at the beginning.
