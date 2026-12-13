# R3326. Localize the regularity assumption to parabolic null directions

In the R3298 route to uniform descent on the fixed metrics, the regularity assumption on the **marks** can be confined to null directions at zero intrinsic curvature. Here are sufficient hypotheses.

* Use R3290, including its compactness, geometry, symmetry and strict chamber support. Keep orthogonal double marks and a single unoriented line for each sign wherever present.
* On the open set $k<0$ the limiting isometric embedding is locally $C^{2,1/2}$. It suffices that its two asymptotic line fields are locally $1/2$-Hölder.
* At a mark on $k=0$ with zero normal curvature, assume a local $1/2$-Hölder bound for that sign on its own projection near this mark. No such condition is needed anywhere else.

The conclusion is the same small-error uniform relative decrease as in R3298. Neither a Hölder bound for the normalized errors nor one for either mark on an entire negative-curvature patch is required. For the original R2151 and B metrics, a verified description of the exceptional set is given below. In particular if the limiting second derivative is locally $o(\sqrt h)$ at its parabolic points, at most **one** sign per such point needs the local condition.

## Absorb the changes in direction paid for by the normal equation

Use the equilibrium, the round averaging formula and the common notation of R3290. Let $m,n$ be the projected masses with unit world marks $U,V$, and $\mu=m+n$. Use $L,N$ for their normal curvatures. In particular
$$
 |L|\,m=|N|\,n ,\qquad \mu(B_h)\le C h.                 \tag{1}
$$
The first equality follows by taking total variation of the normal equation. In this proof $m_h,n_h$ denote the *actual* nonnegative scalar averages with the common round kernel. Their sum has the same $O(1/h)$ bound. Denote their integrated product by $I_h$.

Consider like-positive pairs at distance at most $2h$. The absolute coefficient of the product in the integrated identity is bounded by $C(\operatorname{dist}(U(p),U(q))^2+h^2)$ in the line metric by R3298. Negative pairs are treated separately with the same proof. The mixed coefficient has the other sign with a fixed lower bound on its magnitude, by R3190. We need the following local comparisons.

1. If $L\ne0$ at the center then $m\le C n$ on a smaller box by (1). Consequently uniform continuity of the line on its closed projection bounds the integral of these like pairs by $o(1)I_h$.
2. At a null positive mark with $k=0$ the hypothesis gives a like coefficient $O(h)$ locally.
3. At a null positive mark with $k<0$ choose the nearby continuous asymptotic field $U^0$ on the whole box. Then
$$
 |U-U^0|\le C|L|
$$
with compatible orientations, by a simple root of the normal curvature on the unit circle. Shrink once to keep those orientations and the same branch. The like coefficient is bounded by
$$
 C_0\big(h^2+|U^0(p)-U^0(q)|^2+|L(p)|^2+|L(q)|^2\big).             \tag{2}
$$
The last two terms have integrated contribution bounded by $C_1\sup |L|\,I_h$ by (1). We may shrink their coefficient as much as desired by restricting to a sufficiently small neighborhood of the center, keeping $C_1$ fixed.

These are all cases since a null direction requires $k\le0$. In case 3 first choose neighborhoods with the last coefficient below any prescribed $\epsilon>0$. Then take a finite subcover of all marked base points by smaller neighborhoods. At each averaging center use just one containing box for each sign, so no multiplicity factor enters the $\epsilon I_h$ estimate. More explicitly one can partition the centers according to the first box containing their whole $h$-ball, using a Lebesgue number and a separate open complement of the projection. All constants other than this absorption coefficient may depend on the finite cover.

The other terms integrate to $O_\epsilon(1)$ by $\int h(m_h+n_h)^2=O(1)$. Absorb the two $\epsilon I_h$ terms into the mixed side of the R3290 identity and use its vanishing remainder. This gives $I_h=O(1)$. Hence the pair and almost-everywhere opposite-mass estimates (1) and (2) of R3298 hold for dyadic $h$.

## The critical exponent for the comparison field

In case 2 use R3298 directly. In case 3 the local $O(h)$ part of (2) likewise contributes $o(1)$ along dyadic scales. Here are details because $U$ itself may lack the required modulus. For $m$-almost every $p$ in the box, for each fixed $R$,
$$
 \int_{B_{Rh}(p)} |U-U^0|\,dm\le C n(B_{Rh}(p))=o(h^{3/2}).
$$
The tangent-measure argument of R3298 up to the first angular variation uses just continuity and the transverse positive flux. Thus the rescaled first measure divided by $h$ converges to a constant multiple of length on one line through zero. If the multiple is zero, the bound $O(h)$ for the squared variation of $U^0$ suffices pointwise. Otherwise $U(p)=U^0(p)$ by the last inequality and continuity.

Apply the first-angular-variation argument there with $(U^0(p+hz)-U^0(p))/\sqrt h$ in local coordinates. The difference from the true variation has vanishing rescaled $L^1$ by that inequality. In the transverse vector test only the world factor dotted with the transverse vector is divided by $\sqrt h$, and the undivided material factor converges by continuity. Thus every locally uniform limit of the comparison variations is constant along the tangent line and zero there, exactly as in R3298. This proves
$$
 h^{-2}\int_{B_{2h}(p)}|U^0(p)-U^0(q)|^2\,dm(q)\longrightarrow0.
$$
By the half-Hölder bound and (1) these functions are locally uniformly bounded. Dominated convergence and the product-kernel estimate of R3298 prove the claimed integral limit for the finite cover.

With $\epsilon$ fixed small, the mixed contribution is now at most a strictly smaller multiple of itself plus $o(1)$, giving $I_h\to0$. The R3290 argument from the mixed product to the exclusion of equilibrium proves the assertion. No bound on the initial error threshold or on subsequent compactness is inferred.

## Where the remaining test is needed on two fixed inputs

For the R2151 and B initial metrics there are no polar zeros of Gaussian curvature, and every other curvature zero is simple in the smooth cell or from the side of each incident radial cell. At a seam this last assertion means a nonzero one-sided gradient of the analytic extension of the cell. In particular along some straight coordinate ray entering the cell the curvature has a nonzero first derivative. A limiting isometric $C^2$ immersion with second derivatives of modulus $o(\sqrt h)$ at the point cannot have vanishing second form there. Otherwise its Gauss determinant along the ray would be $o(h)$, contradicting that derivative. The second form therefore has rank one, with only one null line. The sign restriction follows by orthogonality.

To verify the simple zeros take the R2778 two tangent and three Hessian vectors $T_0,T_1,H_{00},H_{01},H_{11}$ in scaled coordinates. Set
$$
 A=T_0\times T_1,\qquad
 P=(A\cdot H_{00})(A\cdot H_{11})-(A\cdot H_{01})^2 .
$$
Away from the pole this differs from Gaussian curvature by a smooth strictly positive factor. At the pole use the analytic cancellation of the two lowest polar powers as in R2778. On each common radial cell use the coordinate $x$ in $[-1,1]$, or $[0,1]$ at the origin, and 128 equal angular cells per quadrant with centered local variable $y$ in $[-1,1]$. The signed test excludes common zeros of $P,P_x,P_y$ on every closed box. The table gives strict lower bounds for the largest absolute component, in these **local cell units**, and for $|P|$ on the polar axis. Maximum simultaneous bisection depth in both variables is three.

Input | Chart | Radial cells | Lower bound | Polar bound
---|---|---:|---:|---:
R2151 | Shoulder | 352 | $5.64\cdot10^{-7}$ | 
R2151 | Disk | 240 | $5.19\cdot10^{-8}$ | .11249
B | Shoulder | 416 | $3.92\cdot10^{-7}$ |
B | Disk | 279 | $7.28\cdot10^{-8}$ | .09113

[Run 49090754748 source](https://github.com/Rogerhu12/math-research-public/commit/7f23838c0c44c9e37eef8af5c8b54c780bc5a499), parts 0–3. Report SHA-256 in table order

    0a0047c23e995fea005a3bda080f286b83b31f573c9d74add1cd6222adda8242
    9b7f1f88f3c531183beffafd6fe075125a29c891332bf13d07a4e22b40f887af
    d14c6689b17929701476a3316afc242a8054b437b7bf7a688341d3e582f7dbd7
    8263e0907a95de1e7719855146e4eedb3be0060f05f9506cde037ff3c18f6fe7

For details use 640-bit inputs, the R2151 exact position at time zero and, for B, the R2506 initial additions, restoring their constraints before differentiation. Expand each scalar jet component into radial powers through 24 and trigonometric frequencies through 183. The omitted radial mass per frequency is below $10^{-18}$ and the degree before truncation is at most 120. The radial export costs $2^{-52}$ relative plus $2^{-130}$ absolute per entry. Expand trigonometric functions at each angular midpoint through order 22. For $q=183\pi/512<1.124$ the absolute series sum is at most $e^q<3.08$ and the tail weighted by $1+j$ is below $10^{-18}$. Reflection signs use the sine parity of the component, toggled for $T_1,H_{01}$.

Let $M<150$ be the summed absolute radial mass over all frequencies in one component. A simultaneous allowance $2\cdot10^{-11}(1+M)$ covers its values and both first derivatives of the local polynomial throughout a rectangle. Indeed the omitted radial terms through first derivative cost below $184(121)10^{-18}$. The angular power-factor and sine/cosine exports are within $2^{-51},2^{-52}$ respectively. Including multiplication, summing their absolute errors over the 23 orders costs below $2.5\cdot10^{-14}$ per frequency before the derivative multiplier. The matrix products have length 184 and the differentiated nested Horner evaluation has fewer than 210 operations per path. With $u=2^{-53}$ the resulting coefficient of $M$ is bounded by
$$
 25(2.5\cdot10^{-14}+3.08(3\cdot184+210+10)u)<10^{-11}.
$$
This leaves room for the derivative uncertainty times both box half-widths in the value test, since the undifferentiated error uses multiplier one and the two differentiated coefficients each cost less than $7.4\cdot10^{-12}$. The three second derivative mass sums of the exported polynomial are inflated by $1+10^{-11}$ for at most 575 positive terms. Use these for the first derivative ranges about the midpoint, then the first derivative ranges for the value. The remaining vector and product rules use center-radius arithmetic, padding after each operation by $10^{-13}$ relative to the radius and $10^{-14}$ times the absolute center plus $10^{-200}$. Thus the strict tests include the arithmetic losses as well as all cell boundaries.
