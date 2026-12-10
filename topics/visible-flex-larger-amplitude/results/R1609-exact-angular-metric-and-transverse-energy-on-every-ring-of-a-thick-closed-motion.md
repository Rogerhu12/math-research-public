# R1609. Exact angular metric and transverse energy on every ring of a thick closed motion

**Proved.** With the actual initial sphere and fixed $g$ of [R1600](R1600-a-thick-dihedral-sphere-with-a-macroscopic-material-relabelling.md), there is a continuous spatial-$C^2$ movie of closed embeddings with reach $\ge .329>D_0/10$, material distance $\ge .664>.20243 D_0$ modulo all rigid motions and a noncongruent image. It has **simultaneously**:

* the full fixed metric on one open waist belt and two open polar disks throughout;
* at every finite latitude, the exact material coefficient $G_*=g_{qq}$ pointwise;
* on each such ring, the exact arclength mean of $E-F^2/G_*$, where $E,F$ are the current $xx,xq$ entries, and zero arclength mean of $F$ as for the initial metric.

The last two scalar functions still needed pointwise on two compact annuli are $F-g_{xq}$ and $E-F^2/G_*-(g_{xx}-g_{xq}^2/G_*)$. Both have zero arclength mean. This result supplies no ppm bound on those functions. See the [physical annulus and ring experiments](../notes/2026-12-10-r1609-dihedral-rings-and-the-finite-cap-annulus.md).

## The movable ring and the height equation

Use $r,h,a,b,z,u,P,B,L,e$ of R1600, prime denoting $x$ derivative. Work on $x\ge0$ and reflect in the equator. Use plain angular average $\langle\cdot\rangle$ and set
$$
 y=\sin^22q,\quad w=\tfrac94h^2+4b^2/r^2,\qquad
 M(t)=\langle\sqrt{1+ty}\rangle,\quad J_j(t)=\langle y^j/\sqrt{1+ty}\rangle .
$$
For $\alpha:e\to0$ take
$$
 \lambda=M(e^2w)/M(\alpha^2 w),\quad (R,A,D)=\lambda(r,\alpha a,\alpha b),\qquad
 Y=(R\cos q+A\cos^3q,\ R\sin q-A\sin^3q,\ Z+D\cos2q).
$$
Its angular speed is $R\sqrt{1+\alpha^2wy}$, so total length is already exact. Match arclength from $q=0$ increasingly to the original material labels. This matches the angular entry, preserves the two coordinate mirrors, commutes with a quarter turn in the angle map and leaves the arclength mean of squared transverse speed invariant: the added angular velocity disappears upon projection perpendicular to $Y_q$. The mixed entry is odd by reflection.

At $t=\alpha^2w$ put $V=(J_1+tJ_2)/M,\ U=J_1/M,\ H=(J_1-J_2)/M$. Then the arclength mean of squared transverse speed equals
$$
 R'^2+(1-\tfrac34V)A'^2+(1-V)D'^2+Z'^2
 -U\left(\frac{3A R'}{2R}+\frac{A'}2+\frac{2D}RZ'\right)^2
 -H\left(\frac{3A A'/2+2D D'}R\right)^2. \tag{1}
$$
Indeed in the cylindrical frame the derivatives in $x,q$ are
$$
 (R'+A'\cos2q,-A'\sin2q/2,Z'+D'\cos2q),\quad
 (-3A\sin2q/2,R,-2D\sin2q).
$$
Square and subtract the tangential component squared. Terms linear in $\cos2q$ times a function of $y$ integrate to zero. Equate (1) to its value for $\alpha=e,Z'=Lr^2$, choosing the larger root and $Z(0)=0$.

## Directed proof on the full interval of shapes

The [interval program](../scripts/r1609/rings.py) verifies the following for the unrelabelled family, including the infinite ray. The quadratic coefficient, discriminant and chosen $Z'/r^2$ are strictly positive. With $I,II$ the actual forms and $n$ the outward unit normal,
$$
 -3.035 I<II<3.035 I,\qquad
 (Y_1,Y_2,.12Y_3)\cdot n>.329(n_1^2+n_2^2+.12n_3^2). \tag{2}
$$
At $\alpha=e$ the prescribed positive derivative is indeed the larger root: at $x=0$ it is $L$ and the two roots never meet. The program checks the following regularized equations.

1. Use the R1600 directed Taylor propagation with step $1/512$ up to $12$. For $s=r^2,k=h/s,d=b/s$ put $W=9sk^2/4+4d^2$, so $w=sW$. Use $b'/s=d_1=-ku(u+2P)/L$, $w'/s=-9sk^2P+8d(d_1+ud)$. Differentiate with $u'=P^2-P'/2-u^2,\ k'=2(u-P)k$. The program uses value and first-derivative pairs. On the exterior, the barrier $.56\le u\le.58$ follows from $u'= -Q-u^2$ and the enclosed $-Q$. The R1600 comparison uses $J=\max(G(12),G'(12)/B)$ with $G=1/r$: $G(12+v)e^{-Bv}$ lies between $\min(G(12),G'(12)/B)-J(10B+5)e^{-24}$ and $J$. Indeed $0\le B^2+Q\le(40B^2+20B)e^{-2x}$ there by the enclosed polynomial derivative and monotonicity. Integrate against the constant coefficient hyperbolic sine kernel, multiplying by $e^{-Bv}$. Use $0\le B-P\le20Be^{-2x}$ for the corresponding enclosure of $k$.

2. All moment arguments satisfy $0\le t<1$ by the defining squares and the directed upper test. The 24 nodes $\sin^2((2j+1)\pi/96)$, $0\le j<24$, with equal weights integrate polynomials in $y$ through degree 47 by cosine summation. In $(1+ty)^\nu$ factor out $(1+t/2)^\nu$ and expand in $t\cos(4q)/(2+t)$ for $\nu=1/2,-1/2,-3/2$. Absolute coefficients are at most $j+1$. Even multiplied by $y^m$, $m\le3$, terms through index 44 are exact. The error in replacing the integral by this sum is bounded by $4\sum_{j\ge45}(j+1)3^{-j}<10^{-16}$. Include this radius on each raw moment, including those for differentiation.

3. Write $\lambda'/\lambda=sT$ via logarithmic differentiation of $M$, and $D_*=(\lambda^2-1)/s$. Subtract the $R'^2$ term before dividing (1) by $s^2$, using
$$
 (r'^2-R'^2)/s^2=-D_*u^2+\lambda^2(2uT-sT^2).
$$
Near $s=0$ use the mean-value slope of the concave $M$ between the two arguments, and $D_*'=2\lambda^2T+2uD_*$. Integrate $Z'=s v$ by enclosing $v$ from this quadratic throughout each step, accumulating intervals for height. On the entire tail the possible further increment is at most $s(12)\sup v$ by the lower bound on $u$.

4. In (2) divide each first and second derivative by $r$ horizontally and $s$ vertically. If the scaled cross product (angular by longitudinal) is $(i,j,m)$, the normal is $(ri,rj,m)$ divided by its length. Check the support condition by clearing that length squared and both positive-definiteness tests on the forms divided by $s$. The two mirrors cover all angles from $0\le2q\le\pi$. The [native enclosures](https://github.com/Rogerhu12/math-research-public/actions/runs/48582171805) use Python 3.12, python-flint 0.8.0, 128 bits. FULL_FAMILY=$j$ covers $[ej/16,e(j+1)/16]$. Each row counts accepted meridian-amplitude pieces including the final unbounded piece(s); the third column counts angle tests including subdivisions. Output verified.json is regenerated by the script.

|$j$|pieces|tests|SHA-256|
|---:|---:|---:|---|
|0|6145|6145|cc214b6f48cc2839e67ac744b6b063886eba4ec162f1a817608ae8231739e547|
|1|6145|6145|bd2a9d3d6131fa72c5e6ab98f039c4a48cdf3b7c5aecebe868e3fbb7d85e91a2|
|2|6145|6145|5ef184847ce61e9f3efc38fc66caad125a3bbc1a075d9db8f721a946872d9930|
|3|6145|6145|c04bf79d83a3dcdec1d0de1f3b01c6e4cb5df21a7abfa0dd7108268bcb9b8d17|
|4|6145|6497|b764b51119771f864d750439ee5bd55386788374e4cee6ac05225c70c30f537e|
|5|6145|7159|fc03f4a8f29becf33db2c871257f5d9e5ba1c43250c943ad583aa064c775c40d|
|6|6145|8063|ed139299d12f00fd3ad01d7100de1803b087b9b696a0cc428bad393c9ae32135|
|7|6145|9811|bf788995b724dc44299ed609dfff939f5d216423fba2a93207586c1d0de064b4|
|8|6145|10889|5384ac50888c52f7619062377239094d750113fa23dc0f6356e754a2a6fd69ba|
|9|6145|12843|bbcf50dda01f9fb28bcd74749b5ccf4ca7a6b0c550f3a9091c9199b09e7f7f07|
|10|6145|14959|adbc5ee53e8e7c908bf8181a0875e094217bbb2e4b0ff79a6078d475e5431b0b|
|11|6145|17321|4ac31044a7e29584f89341a69e72fc2511ad926e63fe1db8da6bdf88ddece75b|
|12|6145|19989|f268d8ba63334aef549a4ff60f6738d9dc8ee6209a0f85665e908aa91d9ed2c8|
|13|6196|25487|aed8af616a6a6717b6c8088b5f943a1a35737e2b76473bb793e629e4759ef2ef|
|14|6319|34304|c4b56d4b13bc060a592c0d835112ab666c28c895fcce0366947330c2766d38e7|
|15|6610|53515|80c11bd46dd20db352fb4b1a19292d1d38e9794cf3189cb4e484ce1838364d9a|

## Pole expansion forced by the mean, and the waist

Use $r$ as a local radial coordinate and set $d_\infty=3Bk_\infty/(2L)$ with $k_\infty$ as in the [R1600 supplement](R1600-supplement-a-whole-thick-motion-with-an-exact-finite-dihedral-waist-belt.md). Before matching angles,
$$
 \lambda=1+(e^2-\alpha^2)d_\infty^2r^2+O(r^4),\quad A=O(r^3),\quad D=\alpha d_\infty r^2+O(r^4).
$$
In radial coordinates (1) for the initial surface is
$1+[(L/B)^2+2e^2d_\infty^2]r^2+O(r^4)$.
For the new one it is
$1+[6(e^2-\alpha^2)+2\alpha^2]d_\infty^2r^2+Z_r^2+O(r^4)$
since $Z_r=O(r)$ by the regularized formula. Thus
$$
 Z_r=-c_\alpha r+O(r^3),\quad
 c_\alpha=\sqrt{K_p+4\alpha^2d_\infty^2},\quad
 K_p=(L/B)^2-4e^2d_\infty^2 .
$$
The differentiated expansions used here follow from R1600: all regularized inputs have convergent expansions in the two tail powers and the square root and moment functions are analytic near the limiting values. Matching angles changes $q$ by $O(r^2)$ with scaled derivatives. In $y_0=r(\cos q,\sin q)$ the horizontal map is $y_0+O(r^3)$ and the height, less its pole value, is $\tfrac12 y_0^\mathsf{T} S_\alpha y_0+O(r^4)$ with
$$
 S_\alpha=\operatorname{diag}(-c_\alpha+2\alpha d_\infty,-c_\alpha-2\alpha d_\infty).
$$
This gives uniform $C^2$ closure with the correct determinant $K_p$ for every $\alpha$. Both entries are negative with magnitude below $.510$ by the initial bounds and monotonicity. Denote the matched surface by $B_\alpha$. At $x=0$, $B_\alpha$ has exactly the supplement's waist $\gamma_\alpha$, $B_x=Le_z$, $B_{xx}=B_{xq}=0$ by $r=1+O(x^4),h=1+O(x^4), b=O(x^7)$, evenness of the root and the angular lift.

## Insert the exact pieces while preserving both global constraints

Use the supplement's unique analytic Cauchy belt and its small Darboux disks with the **new** $S_\alpha$ above. The same compact definite Dirichlet argument applies since the determinant is exactly $K_p$, the initial matrix is unchanged and $S_0$ is scalar. Use the vertical origins of $B_\alpha$ at the poles. The material symmetries and agreement at $\alpha=e$ hold as in that proof. First interpolate as maps to $B_\alpha$ with fixed smooth cutoffs in $x/\epsilon$ at the waist and in $r/\delta$ on $1/3\le r/\delta\le2/3$ for disks of radius $\delta$, keeping the exact inner pieces.

On the north side write the interpolant as $(U,Z_{\rm old}+\zeta)$, where $\langle\zeta\rangle=0$ in the current material labels. Multiply $(U,\zeta)$ by the ratio of initial to current ring perimeter. Reintegrate the center height from zero at the waist by equating the arclength mean of transverse speed squared to the initial one. This is again a scalar quadratic: project the $x$ derivative plus the unknown center velocity times $e_z$ perpendicular to the scaled ring tangent, square and average. Use the higher root in $x$. Finally match arclength to the initial labels from $q=0$. The resulting map has the two exact ring properties by construction. On $B_\alpha$ this operation is the identity (the height oscillation has zero plain mean by the quarter shift of its argument). On a fully isometric piece only a constant vertical translation is possible provided the original derivative is on the specified branch. We verify this and stability at both cutoffs.

At the waist the Cauchy solution and $B_\alpha$ agree through two spatial derivatives along the whole circle. By analyticity this agreement in $x$ jets persists after any fixed number of angular differentiations of the respective jet identities. The interpolated difference is $O(\epsilon^{3-j})$ for $j\le2$ longitudinal derivatives, also after one or more fixed angular derivatives. Thus the perimeter multiplier tends to one in $C^2$. The equation has simple larger root $L$ on the waist; nearby the center derivative on the exact piece is this branch. The root varies by $o(1)$ in $C^1$ and the arclength map by $o(1)$ in $C^2$. Outside this transition the possible constant shift accumulated in the center is $o(1)$.

At the pole use scaled derivatives on the fixed transition annulus in $(r/\delta,q)$. Relative to $B_\alpha$ the interpolant differs horizontally by $O(\delta^3)$ and vertically by $o(\delta^2)$ through order three in these coordinates. Indeed the height divided by $\delta^2$ converges in $C^{2,\gamma}$ after subtracting the center, and in $C^3$ on this annulus by interior elliptic regularity: in scaled variables the metric coefficients converge smoothly there by the differentiated polar powers, and the linearized height equation is uniformly elliptic. Differentiating the planar development equation gives the horizontal bound, using the metric $I+O(\delta^2)$ in the scaled chart after division by $\delta^2$. The perimeter multiplier is $1+O(\delta^2)$ through two derivatives; this keeps the stated orders through two derivatives and also for one additional angular differentiation.

After this multiplication put $U=r e_r+J$, $e_r=(\cos q,\sin q)$. Perimeter equality implies that
$$
 r+\langle e_r\cdot J\rangle+\frac1{2r}\langle\zeta_q^2\rangle+O(\delta^5)
$$
is the same prescribed length divided by $2\pi$ as for $B_\alpha$, by expanding the norm and integrating by parts. The remainder estimate holds with two scaled radial derivatives. Thus **the difference in $\langle e_r\cdot J\rangle$ is $o(\delta^3)$**, although the whole horizontal difference need only be $O(\delta^3)$.

Test a center derivative $Z_r=\delta v$ with bounded $v$. The arclength mean transverse square in radial coordinates is
$$
 1+2\partial_r\langle e_r\cdot J\rangle+
 \langle\zeta_r^2\rangle+\delta^2v^2+O(\delta^4),
$$
with one scaled derivative: the projection costs $O(\delta^4)$, the normalized weight is $1+O(\delta^2)$ and $\langle\zeta_r\rangle=0$. Subtract the prescribed value computed on $B_\alpha$ and divide by $\delta^2$. This yields $v^2-c_\alpha^2(r/\delta)^2+o(1)$ in $C^1$ on bounded $v$ sets. The negative branch is uniformly simple on this annulus and corresponds to the larger $x$ root. It changes the center derivative relative to $B_\alpha$ by $o(\delta)$ in scaled $C^1$. On the exact inner disk the same sign follows uniformly down to $r=0$ by the Hessian estimate: $Z_r=-c_\alpha r+o(r)$ uniformly as the disk size shrinks, and the linear coefficient of the radial quadratic is $O(r^3)$ by the zero mean and the bounds $J=O(r^3),J_r=O(r^2),J_q=O(r^3),\zeta_r=O(r),\zeta_q=O(r^2)$. There the chosen derivative is precisely the old one. Finally the matching angle changes by $O(\delta^2)$ in scaled $C^2$ on the transition and is the identity off it. Hence the total perturbation is uniformly $o(1)$ in ordinary spatial $C^2$, including the inner disks. Every operation is continuous in $\alpha$.

Choose and fix small positive widths. The strict inequalities (2) survive by compactness, giving the full normal tube by the orbit projection argument of R1600. At $\alpha=e$ every step returns the actual initial map. The unpatched $\alpha=0$ image is rotational, hence separated modulo rigid motions from the initial image by finiteness of its intrinsic symmetry group as in the supplement. The inserted pieces preserve this separation for sufficiently small widths. All terminal maps are equivariant under $\sigma_1:q\mapsto-q-\pi/2$: in particular the arclength correction fixes each quadrant endpoint because the four quadrant lengths agree by the axis mirrors. Thus the reflected reverse path of R1600 applies. Reflection preserves every claimed ring property and gives the material bound from the very same two waist labels. This proves the assertions.
