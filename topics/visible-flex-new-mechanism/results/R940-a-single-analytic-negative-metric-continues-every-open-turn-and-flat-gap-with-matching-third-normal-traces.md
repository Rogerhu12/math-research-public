# One negative metric on open turns and gaps, with matching third normal traces at the knots

The [series obstruction](./R940-an-end-of-a-turn-sweeping-a-seam-kills-the-curvature-series-in-a-class-of-radial-extensions.md) suggests allowing a loss of one tangential derivative in the first transverse trace. This can be done by actual local immersions. In coordinates $x$ along the seam and $y$ into the free side, use
$$
 g=J(y)^2dx^2+dy^2,\qquad J=1+y_+^6/30,\qquad K=-y_+^4/J .
$$
The old side is flat. On any open straight gap of length $L$ with old second form zero there exists an exact new-side immersion up to **every interior label** of the gap, with a positive continuation height locally on compact subintervals. The same $g$ admits new-side immersions over all open nonzero analytic cylindrical subintervals. Heights in these statements need not stay positive at the endpoints. Only on the seam do the following trace comparisons identify data from different subintervals.

## Solving across the gap in the tangential direction

Take $0<x<L$ on the gap. Write the shape matrix in the orthonormal frame $J^{-1}\partial_x,\partial_y$ as
$$
 a=y^3 A,\qquad b=y^2 B,\qquad c=y C .
$$
Use $J=1+y^6/30$ for the one-sided analytic calculation. The Gauss and Codazzi equations on $y>0$ become
$$
 \begin{aligned}
 A&=(B^2-1/J)/C,\\
 B_x&=J(3A+yA_y)-(J'/y) C+yJ'A,\\
 C_x&=J(2B+yB_y)+2yJ' B .
 \end{aligned}
$$
Indeed these follow by substitution into $ac-b^2=K$, $Ja_y=b_x+J'(c-a)$ and $Jb_y=c_x-2J'b$. In particular $J'/y$ is analytic. Eliminating $A$ gives an analytic first-order system solved for the **$x$ derivatives** of $B,C$ where $C\ne0$. The $y$ derivatives occur only in the form $yB_y,yC_y$.

Start at $x=L/2$ with $B=0$ and $C=M$, constant as functions of $y$, where
$$
 I=\int_0^1\frac{dt}{\sqrt{1-t^3}},\qquad M=L/I .
$$
The integral is finite and positive. The analytic Cauchy-Kowalevski theorem gives a local solution. On $y=0$ the system restricts to
$$
 C_x=2B,\qquad B_x=3(B^2-1)/C .
$$
For these data $B^2=1-(C/M)^3$ by differentiation. The left half has $B>0$, the right $B<0$. The length to $C=0$ on either side is $MI/2=L/2$. Hence the positive trace $C(x,0)$ exists on the open gap, tends to zero at the two endpoints and has one-sided derivatives $2,-2$ there. Changing the signs of all three entries supplies the opposite choice.

Here is the continuation detail needed to use the full open interval. On any compact horizontal segment from $L/2$ inside the gap, the trace stays in a compact subset of $C\ne0$. At a point already reached substitute $y=\varepsilon z$ in the Cauchy data, with $\varepsilon>0$ so small that the data are holomorphic on $|z|\le1$ and uniformly close there to their center values. The Euler derivative $y\partial_y=z\partial_z$ is unchanged. All analytic coefficient functions, including $J'/y$ evaluated at $\varepsilon z$, are bounded on fixed complex neighborhoods of this compact trace, independently of sufficiently small $\varepsilon$. There is a common positive step in $x$ for the analytic local theorem in these rescaled variables. To see uniformity directly, subtract the initial data as functions of $z$. Their derivatives are bounded on $|z|\le1/2$ by Cauchy's estimate. The two equations for the differences have right sides affine in their first $z$ derivatives, with all analytic coefficients bounded on a polydisk of fixed radius about zero in $z$ and the two differences. By the Cauchy coefficient bounds, both series are dominated by a scalar majorant
$$
 U_s=\frac{D(1+2U_z)}{(1-z/r)(1-U/r)^2},\qquad U(0,z)=0
$$
for common $D,r>0$ and forward or backward step $s$. This scalar analytic initial problem has positive local radii and nonnegative coefficients by recursion. Thus one can advance a common smaller horizontal step, even though the physical $y$ radius can shrink on each step. Finitely many advances suffice on any such compact segment. Overlap agrees by uniqueness of the analytic germs. No uniform claim at $C=0$ is used.

Integrate the compatible frame and position equations, with the given initial position and frame at one seam point. One can use a simply connected variable-height subgraph under the analytic neighborhoods. At $y=0$ the second form vanishes and $J=1,J'=0$, so the seam data are the old straight isometry with its full second jet. This gives the $C^2$ join. All these are actual local solutions, not just the leading terms of the determinant equation.

## Curved pieces and endpoint traces

On any open analytic piece with old nonzero shape $f(x)(1,q)^T(1,q)$ solve for $c=(K+b^2)/a$ and apply the analytic Cauchy theorem in $y$ to $a,b$. Their initial values are $f,qf$. This is noncharacteristic since $a\ne0$. Cover compact subintervals by the unique analytic germs, then integrate the frame with the old data. In both constructions one may shrink the added height on compact subintervals to preserve any strict local curvature margin of the initial data.

Consider a true cylinder end with $f,f'$ tending to zero through its quintic taper. On the cylindrical side at the seam, $a_y=f'q$, $b_y=f'q^2$, $c_y=f'q^3$, since $K_y=J'=0$ there. All three have zero endpoint limits. On the gap side $a_y=b_y=0$, $c_y=C(x,0)$, also tending to zero at both ends. Thus the first transverse traces of the second form match continuously. In contrast the first transverse derivative of $c$ in the ruling direction has a nonzero limiting tangential derivative at each end of the gap and is identically zero on the neighboring cylinder. This is exactly a failure of the matching assumption in the series obstruction.

## A common subgraph for finitely many phases

Here is a consequence for any finite selection of the [closed rolling phases](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md). Take a compact longitudinal seam interval within the constant-width return, for instance inside $5<u<6$ at the upper rim. At each phase make cuts at the finitely many gap ends and changes of analytic formulas including plateau joins; coalesce any contiguous straight pieces. Use the union of all cuts, along with the interval endpoints. On the complementary open intervals the constructions above supply the **same** metric. On a straight piece use the full straight interval for the gap construction before restricting to a smaller interval cut by another phase. The zero or nonzero cases are taken separately. One may always restrict the chosen seam interval away from a longer straight piece's end.

There exists a common smooth nonnegative added height $\sigma(x)$ vanishing at the cuts and positive at every other label in this interval. The new material domain is the old one with its seam moved by this height. The maps can be chosen $C^2$ up to that whole boundary, including at the isolated zero heights. To justify this point, at each phase take as a comparison the polynomial
$$
 P(x,y)=X(x,0)+yX_y(x,0)+\tfrac12y^2 X_{yy}(x,0).
$$
Its coefficients are at least $C^2$ in $x$ by the original cylindrical tapers, including across the gap ends. It matches the given second jets at zero. On an open cut interval the new solution $X$ and $P$ agree through order two along the seam. On compact subintervals their difference satisfies
$$
 |D^j(X-P)|\le \epsilon y^{2-j},\qquad 0\le j\le2,
$$
for sufficiently small positive height by continuity and integration in $y$. Choose a continuous positive height minorant so these inequalities hold at twice the chosen height and below, simultaneously at the finitely many phases, with $\epsilon$ tending to zero at the cuts. A smooth $\sigma$ below this minorant exists: use smooth nonnegative compact bumps covering the open intervals, scale the $j$-th one below $2^{-j}$ times the minorant with derivatives through order $j$ below $2^{-j}$, and sum. All jets vanish at the cuts.

For an ambient chart extension on the new side use $P+\chi(y/\sigma)(X-P)$, equal to $X$ through height $\sigma$ and equal to $P$ at and above $2\sigma$, with $\chi$ a smooth cutoff. At a zero height use $P$. On the transition the first and second derivatives of the cutoff are bounded by constants times $1/\sigma,1/\sigma^2$ respectively since $\sigma$ has bounded derivatives through order two. The difference from $P$ thus has derivatives through order two tending to zero at the cuts. This proves the claimed boundary regularity. The auxiliary transition lies outside the retained domain.

For any $R<.92$ sufficiently small common heights also preserve the ordered normal balls of radius $R$ on the enlarged domains. Indeed use the $C^2$ chart extensions just obtained and restrict further to heights $\lambda\sigma$, $\lambda\downarrow0$. Failure would give, after choosing a single phase and taking subsequences, two limiting old labels. Distinct limits are impossible by the strict slack from the [original $.92$ test](./R940-both-orders-of-the-radius-point-nine-two-normal-ball-hold-on-the-actual-whole-time-rolling-annulus.md) and old injectivity. For equal limits, Taylor expansion in the extension chart bounds the limiting two-foot quotient by the old maximum absolute normal curvature, below $1.059<1/R$. Local regularity similarly prevents a new coincident pair. Compactness and finiteness of the phases justify the common restriction.

This produces a positive area of exact negatively curved added material for arbitrary **finite** phase sets. It does not imply a common positive height through an interval swept out by moving knots. As phases become dense, the common subgraphs can lose the whole added region at those labels. A full motion needs a different treatment through the swept endpoints.
