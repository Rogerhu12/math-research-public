# R3058. A finite normal construction and the signed cost of changing the reference

In R3054 replace the surface integral by **six signed distances**. At each tangent direction the transport price, in ppb, is now known to within $.0001$ from a scalar on the fixed initial sphere alone. In particular a single centering dilation can exploit an asymmetric cost. This construction retains spatial $C^2$ even at the knots.

**Distance regularity at the required scale.** Keep the notation $A_s,g_s,\rho_s$ of R3030 for R2698. Use the minimum $h$ of 1 and the radial widths in the two R2830 partitions of the changed initial sphere. For $x=A_1(p)$ put
$$
 \epsilon=2^{-90}h,\qquad
 B_i(x)=\frac{\rho_1(x+\epsilon e_i)-\rho_1(x-\epsilon e_i)}{2\epsilon},\qquad N=B/|B|.
$$
The coordinate axes here are fixed in space. We claim
$$
 |N-n_1|<10\epsilon,\qquad \|DN-D^2\rho_1(x)\|<10^{-9}.
$$
In the first bound apply R3030's Hessian estimate to the three centered averages of partial derivatives, then normalize. To see the second, first work on the surface. Write $U,H$ for the first and second derivative arrays in flat chart coordinates, using a fixed Cartesian frame on the flat disk. R2830 gives $\|U^\dagger\|<5,\ \|H\|<180$ with the left pseudoinverse. The third derivative norm within each cell is below $10^{12}/h$. Here are details justifying this coarse estimate.

* By the expansions of R2654 and R2710, each scalar entry of $H$ is a polynomial in radius of degree at most 200 with trigonometric degree at most 200 after multiplication on each positive disk cell by $(r/b)^2$, where $b$ is its right endpoint. Indeed the native and spectral orders are bounded by 123, polar differentiation needs at most two divisions by $r$, and the rotation back involves at most two angular factors. On the central disk cell the polar divisions cancel exactly, and neither there nor on the shoulder is a multiplier needed.
* Markov's polynomial inequality bounds the radial derivative of every unscaled entry by $10^8/h$, since the scaled derivative costs at most $2(200)^2\,180/h$, the undoing factor is at most $(9/8)^2$, and the remaining term costs at most $360/h$ on a positive cell. The angular derivative costs at most $200\cdot180$ by the trigonometric Bernstein inequality. On the central cell first apply that inequality to the radial derivative, then integrate from the pole where the Cartesian Hessian is independent of angle. Thus even after division by $r$ the angular derivative there costs at most $2\cdot10^{10}/h$. The stated norm bound follows by rotation and summation, including the one-sided bounds at cell edges.
* For physical arclength derivatives, material speed is at most 5. Thus $\|\dot U\|\le900$, $\|\dot U^\dagger\|\le2(5)^2\,900$ by differentiation of $(U^TU)^{-1}U^T$. The surface Hessian of distance is the ambient tensor
$$
 S=-(U^\dagger)^T(n_1\cdot H)U^\dagger .
$$
This follows by differentiating $\rho_1(A_1)=0$ twice and using $Sn_1=0$. Since $\|\dot n_1\|\le3.024$, the bound on the derivative of $S$ is $10^{16}/h$. The bound integrates across chart and cell boundaries. Explicitly, in a smooth local surface graph each incident piece has the same continuous boundary values. The one-sided upper slope along a $C^1$ arc is bounded by the maximum of the incident derivative bounds times its speed, by taking subsequences in one piece. At the pole use the radial integral estimate to the pole. Apply the scalar upper derivative inequality to all unit contractions.

For offsets $u$ from a footpoint $y$ the Hessian is $S(y)(I+uS(y))^{-1}$. Along one of the six short radii the projected length is at most $2\epsilon$ and $|u|\le\epsilon$. Each row of $DB$ therefore differs from the corresponding row of $S(x)$ by at most $3\cdot10^{16}\epsilon/h$. Differentiate the normalization using $n_1^TS=0$ to obtain the claim. The small step is a definition over the reals. A direct floating implementation needs guard digits for the distance differences.

**Signed directional estimate.** Use the scalar root and material map $\psi_s$ of R3030 with this $N$. Let $\alpha=1-s$, $d=3.532\cdot10^{-9}$ and let $v$ be a unit tangent at $x$, identified with its $g_1$-unit material vector. Put
$$
 T(p,v)=-2\cdot10^9(n_1\cdot W)v^TS(x)v .
$$
Then
$$
 \left|10^9\big[(\psi_s^*g_s)(v,v)-1\big]-\alpha T(p,v)\right|<.0001 .
$$
Indeed R2818 and the triangle inequality give $\|dW\|_{g_s}<1.01\cdot10^{-7}$ and so $|n_s(p)-n_1(p)|\le1.01\cdot10^{-7}\alpha$. On the search segment of R3030 the normal differs from $N$ by at most $1.34\cdot10^{-7}\alpha+10\epsilon$, using $3.024(3d)$ for spatial variation. The normal dot product exceeds $1-10^{-13}$. Taylor expansion from $A_s(p)$ to $x$ now gives
$$
 |\nu-\alpha n_1\cdot W|
 \le\alpha(1.512d^2+1.01\cdot10^{-7}d+2\cdot10^{-13}d)<5\cdot10^{-16}\alpha .
$$
The output differential is $w-\beta N$ where $w=v-\nu DNv$, $\beta=(n_s'\cdot w)/(n_s'\cdot N)$ and $n_s'$ is the normal at the output. Since $|w\cdot N|\le10\epsilon$, one has $|\beta|<1.4\cdot10^{-7}$. The error in the squared length after retaining the claimed linear term is bounded by
$$
 2(3.024)(5\cdot10^{-16})+4d\,10^{-9}
 +(2d\cdot3.025)^2+(1.4\cdot10^{-7})^2+20\epsilon(1.4\cdot10^{-7})<10^{-13}.
$$
The same nonsingularity and covering argument applies as in R3030.

In particular $|T|\le 2(3.532)(3.02378)$ by R2830 and R3054, giving total transport cost below $21.37$ ppb. If $l\le T\le u$ (intersect with this symmetric range), multiply the transported position at each time by
$$
 (1+\alpha(l+u)10^{-9}/2)^{-1/2}.
$$
Dividing the metric factors shows the resulting transport cost is at most $\alpha(u-l)/2+.0002$ ppb before composition with the residual of the moving map. All prescribed maps with $s=1$ stay fixed. Where R3022 gives a $.3307$ tube, scaling leaves at least $.3307(1-2\cdot10^{-8})>.1D'_0$. This isolates the signed field to enclose. It does not yet establish solver accuracy on the complementary times.
