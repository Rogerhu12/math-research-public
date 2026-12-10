# R1548. One frozen S4 receiving strip pays its finite curvature and initial spatial budgets

**Status: proved within the stated scope.** The specific word0/order9 initial graph has a complete directed spatial certificate, and its central open rectangle has an explicit finite family with one exact metric. On the entire initial graph,
$$
 \|S\|<5.1,\qquad X\cdot N>.494640560355,\qquad
 z-z_b<.001461996556.
$$
On the central rectangle, for every $1\le\lambda\le8.5$, the exact common-metric family has $\|S_\lambda\|<3.90$. Its two endpoint shape operators satisfy
$$
 \int \det(S_{8.5}-S_1)\,dA>.0426.
$$
The graph's entire initial image lies in $B(0,.76)$. Adding these receiving graphs to the R1545 finite initial support union leaves its diameter below $1.868269$. This pays actual initial geometry and finite receiving capacity. It does not establish a common metric on the whole cap, the cap's all-time normal tube, or the finite-width Cauchy matching to the true S4 band.

## 1. The exact physical input

The original optimization ran once in native run 48463361077, trigger 2f577b1571d8f07f3ba17aec5d3a2553632497c2. Its word0/order9 file is the input to the present proof. The original artifact 16362331491 has ZIP SHA-256 65e82bee520d8fbb3ac5c585f86810b8ce8782d57d818d21af0fa2d87032eab2. The member named shape-word0-order9.npz has SHA-256 3f1709979264fe07dc6f473cbe0358813dcca705ea271128da8d347190fea230. Its 45 binary64 coefficients, stored in original order as little-endian bytes, have SHA-256 7ea64999754daf4fbe485d1162c08d5f80af9cc703ea9560629e1aaa46e93a72.

All displayed input literals and archived coefficients denote their exact binary64 values. Polynomial, square-root, and integral formulas below are interpreted over the reals. In particular the balanced Hermite constructor defines an exact $C^2$ function; numerical library rounding does not redefine its endpoint jets. No coefficients were optimized or altered in the directed verification.

Let $R=.197$, $d=.00013$, $H=.5325$, and
$$
 (a_x,b_x,a_y,b_y)=(.075,.016,.29,.00016),\qquad c=H-R-b_x-b_y.
$$
In a horizontal orthonormal frame define the support function on upward nonunit normals by
$$
 \mathcal H(t_x,t_y)=c+R\sqrt{1+t_x^2+t_y^2}
 +\sqrt{a_x^2t_x^2+d^2t_y^2+b_x^2}
 +\sqrt{d^2t_x^2+a_y^2t_y^2+b_y^2}.
$$
Its graph is the Legendre inverse
$$
 (x,y)=\nabla\mathcal H(t),\qquad z_b(x,y)=\mathcal H(t)-t_xx-t_yy.
$$
This is the actual sum of the ball and the two ellipsoids used by the original word. The frame's rotation about the world vertical axis is the original top-chord angle plus $\pi/2+.045$. The spatial bounds below are invariant under this rotation.

The outer and inner half-widths and curvature inputs are
$$
 (o_x,o_y)=(.13,.27),\quad(i_x,i_y)=(.027,.084),\quad
 (k_x,k_y)=(3.55,.43).
$$
Let $c_x(x)$ equal one for $|x|\le i_x$, zero for $|x|\ge o_x$, and
$1-10v^3+15v^4-6v^5$, $v=(|x|-i_x)/(o_x-i_x)$, in between; define $c_y$ likewise.

The even function $h=h_{i,o,k}$ has $h'(0)=0$, $h(o)=0$. Its second derivative is the cubic Hermite interpolation with zero first derivatives at the five knots
$$
 0,\ i,\ m_1=i+.17(o-i),\ m_2=o-.17(o-i),\ o,
$$
and values $k,k,-d_0,-d_0,0$, where
$$
 d_0=\frac{k(i+(m_1-i)/2)}
 {(m_1-i)/2+(m_2-m_1)+(o-m_2)/2}.
$$
The total integral of $h''$ is zero. Thus $h(o)=h'(o)=h''(o)=0$ exactly, and continuation by zero is $C^2$. Write $h_x=h_{i_x,o_x,k_x}$ and $h_y=h_{i_y,o_y,k_y}$.

For the centered cardinal cubic
$$
 \beta(v)=\big((2-|v|)_+^3-4(1-|v|)_+^3\big)/6
$$
use the even folded basis $B_0(x)=\beta(x/(o_x/9))$ and
$B_j(x)=\beta(x/(o_x/9)-j)+\beta(x/(o_x/9)+j)$ for $j>0$; the $y$ basis uses $o_y/9$. The 44 retained pairs and their coefficients are exactly the archived centers and first 44 coefficients. Their supports avoid the inner open rectangle, and their outer jets through order two vanish. Write $v_0$ for the last coefficient and
$$
 E(x,y)=z_b(x,0)+z_b(0,y)-H-z_b(x,y).
$$
The complete initial graph is
$$
 z=z_b+c_xc_y(E+v_0)+h_xc_y-c_xh_y+
             \sum_{(i,j)}c_{ij}B_i(x)B_j(y).                 \tag{1}
$$
This identifies one whole graph on the closed rectangle $[-o_x,o_x]\times[-o_y,o_y]$, including all four seams, the spline knots, and the central patch. It agrees with the parent graph through two derivatives on the outer boundary.

## 2. The central exact finite metric

On the inner open rectangle the last sum vanishes and the cutoffs equal one. After absorbing the constant central height, (1) is
$$
 z=H_c+f(y)+g(x),
$$
where
$$
 f(y)=z_b(0,y)-H-k_yy^2/2,\qquad
 g(x)=z_b(x,0)-H+k_xx^2/2.
$$
Put $u=f'(y)$, $v=g'(x)$ and $W^2=1+u^2+v^2$. The material map
$$
 F_\lambda(x,y)=\left(
 \int_0^x\sqrt{1+(1-\lambda^{-2})g'(s)^2}\,ds,\
 \int_0^y\sqrt{1+(1-\lambda^2)f'(s)^2}\,ds,\
 H_c+\lambda f(y)+\lambda^{-1}g(x)\right)                \tag{2}
$$
has exactly the same three first-form entries as $F_1$ wherever its square roots are positive. Direct differentiation proves this, including the mixed entry $uv$. Define
$$
 a_\lambda=\sqrt{1+(1-\lambda^2)u^2},\quad
 b_\lambda=\sqrt{1+(1-\lambda^{-2})v^2},\quad
 p_\lambda=\lambda b_\lambda/a_\lambda.
$$
In the material $(y,x)$ order its second form is diagonal with entries
$p_\lambda f''/W$ and $g''/(p_\lambda W)$; its mixed second form is zero. A simultaneous reversal of normal signs leaves the determinant below unchanged. Therefore
$$
 K=\frac{f''g''}{W^4}<0,\qquad
 \det(S_\lambda-S_1)=(-K)\frac{(p_\lambda-1)^2}{p_\lambda}.       \tag{3}
$$

Here are deliberately loose rational bounds, leaving ample room for the dyadic-literal convention. On the positive axes write $X(t)=\mathcal H_{t_x}(t,0)$ and $Y(t)=\mathcal H_{t_y}(0,t)$. Direct square comparisons in the three square-root terms give
$$
 X(.051)>.027,\quad X'(t)>.50\quad(0\le t\le.051),
$$
$$
 Y(.00017)>.084,\quad Y'(t)>450\quad(0\le t\le.00017).
$$
For example the transverse derivative contains the lower bounds
$R/(1+.051^2)^{3/2}$ and
$a_x^2b_x^2/(b_x^2+a_x^2(.051)^2)^{3/2}$, whose sum exceeds $.50$; the longitudinal ellipsoid term alone exceeds $450$. These monotone positive derivatives imply
$$
 1.55<g''<3.55,\qquad -.43223<f''<0,\qquad
 .03611<U=|f'(i_y)|<.03630,\qquad
 .04484<V=g'(i_x)<.09586.
$$
Thus all square roots in (2) are positive for $1\le\lambda\le8.5$, and
$$
 1\le p_\lambda\le
 \frac{8.5\sqrt{1+.09586^2}}{\sqrt{1-71.25(.03630)^2}}<9.
$$
Since the first form dominates the identity, (2) has shape norm below
$\max(9\cdot.43223,3.55)<3.90$ on this entire closed time interval.

The Gauss-map rectangle has an elementary exact area:
$$
 \int(-K)\,dA=
 \int_{-U}^{U}\int_{-V}^{V}\frac{du\,dv}{(1+u^2+v^2)^{3/2}}
 =4\arctan\frac{UV}{\sqrt{1+U^2+V^2}}.
$$
At $\lambda=8.5$, $p_\lambda\ge8.5$ and $(p-1)^2/p$ is increasing for $p\ge1$. Substituting the strict lower bounds for $U,V$ in (3), and using $\arctan t\ge t-t^3/3$, gives
$$
 \int\det(S_{8.5}-S_1)\,dA
 \ \ge\ \frac{7.5^2}{8.5}\,
 4\arctan\frac{UV}{\sqrt{1+U^2+V^2}}
 \ >.0426.                                                   \tag{4}
$$
This is an actual finite pair with a single metric throughout (2), not a bound obtained by assigning unrelated endpoint shape operators.

## 3. The full initial graph: directed coverage

The complete verifier is [directed_frozen_shoulder.py](../scripts/r1548/directed_frozen_shoulder.py), Git blob aa97d972a378418c8d50db24ff55e46d8a0bc0db, SHA-256 7f875658fe2e6866e159761d49fc0a90339b7d819b06e0cfbaa2349845a024cf. Its original four-part budget is run 48465810624, trigger 571525ccc2ffabe7cb076452d8fcdd989231c16f. The verifier reads the original NPZ and checks both its artifact hash and the exact input word before doing any spatial calculation.

For completeness, the Legendre inverse exists uniquely on the entire positive physical rectangle. The support is strictly convex. At $(t_x,t_y)=(.4,.002)$, $\mathcal H_{t_x}>.138$ and $\mathcal H_{t_y}>.277$; each corresponding component decreases with the other positive coordinate. On the zero sides the corresponding gradient component is zero. Hence the minimum of $\mathcal H(t)-xt_x-yt_y$ over $[0,.4]\times[0,.002]$ occurs at a solution of its gradient equation, with boundary equality permitted at $x=0$ or $y=0$. Strict convexity makes this solution unique. Its Hessian is at least
$R(1+.4^2+.002^2)^{-3/2}I>.1576 I$.

Each physical cell is enclosed using a preconditioned interval Newton map. If $t_0$ is a floating trial, $A$ an exactly enclosed invertible numerical inverse, and $T$ the proposed interval box, the checked inclusion is
$$
 t_0-A(\nabla\mathcal H(t_0)-[x,y])
       +(I-A\,\mathcal H''(T))(T-t_0)\subset\operatorname{int}T .
$$
Brouwer's fixed-point theorem gives an inverse for every physical point in that cell; strict convexity identifies it with the real graph's unique inverse. The predictor's floating residual is not accepted as a certificate. Failed inclusions cause a subdivision.

The verifier obtains the exact graph height in the more stable homogeneous form
$c+\sum m z/\sqrt{z+A t_x^2+B t_y^2}$, its first derivatives $-t$, and its Hessian $-(\mathcal H'')^{-1}$. It splits at every cutoff, curvature-interpolation and cardinal-spline knot. All 44 spline terms, both integrated curvature corrections, and the free central height are combined into one polynomial of degree at most five in each coordinate on each cell. Conversion to tensor Bernstein coefficients encloses the value and all first and second derivatives. This avoids incorrectly treating cancellations between large separate spline Hessians as numerical evidence.

For a graph gradient $(p,q)$, Hessian $H_g$, and $w=1+p^2+q^2$, the verifier proves positive definiteness of both matrices
$$
 5.1\sqrt w
 \begin{pmatrix}1+p^2&pq\\pq&1+q^2\end{pmatrix}\pm H_g .
$$
Its interval tests check both diagonal entries and the determinant. They therefore bound both principal curvatures everywhere on each whole cell. The support is enclosed directly as $(z-xp-yq)/\sqrt w$. All arithmetic enclosing these quantities uses 128-bit Arb balls; the accepted inequalities are strict.

| Partition | Initial closed cells | Final accepted cells | Largest subdivision depth | Directed support lower bound | Directed outward upper bound |
|---|---:|---:|---:|---:|---:|
| 0 | 36 | 715 | 9 | $.506922845728$ | $.001461996556$ |
| 1 | 36 | 357 | 6 | $.513966882601$ | $.001436812474$ |
| 2 | 36 | 528 | 8 | $.498490792699$ | $.000354707505$ |
| 3 | 36 | 845 | 9 | $.494640560355$ | $.000718682999$ |

All four parts finished with no pending or unresolved cell. The 144 root rectangles cover the whole closed positive rectangle, and the 2,445 accepted closed descendants cover those roots. Evenness gives the other three quadrants without changing curvature, centered support, or outward height. $C^2$ agreement across every partition boundary includes the axes and outer seams.

## 4. These initial points consume no extra diameter allowance

The derivative bound above gives $.502<z_b\le.533$ on the whole rectangle. Consequently $|E|<.062$. For each balanced curvature depression, its first derivative is nonnegative and at most $k(i+.17(o-i))$: the positive part of $h''$ occurs only before the first transition has ended, and the negative remaining integral returns $h'$ to zero. Therefore
$$
 |h_x|<.021,\qquad |h_y|<.014.
$$
The folded cubic functions are nonnegative subsets of a partition of unity. The retained tensor subset consequently has sum at most one. The archived coefficient bounds give
$|\sum c_{ij}B_iB_j|<.02401$ and $|v_0|<.03501$.
Equation (1) now gives $0<z<.69$. Together with $|x|\le.13$, $|y|\le.27$, this proves
$$
 |X|^2<.13^2+.27^2+.69^2=.5659<.76^2.
$$
The reflected lower receiving graph has the same bound.

R1545 already proves that its entire finite initial support union and exact hard band can be enlarged by arbitrary points of $B(0,.85)$ without increasing the bound $D<1.868268358354$. Thus these graphs, or any subsets of them used as replacements, keep $D<1.868269$ for that positional union. No appeal to the outer-height allowance is needed for these particular graph points. This statement does not assert that the union is already a closed joined surface.

## 5. What remains

The whole initial graph now has a verified spatial budget and its actual central finite family supplies positive endpoint curvature integral above the previously required numerical screen. The four original whole-cap fits on this frozen word still failed the full metric: the 176-plus-260 basis at the first $1/4096$ step had maximum Gram error about $.0022054$. The later finite rotation-field development also left a nonzero global compatibility error. Those failures are not removed by (4).

The common metric must still extend through the complete shoulder, the true finite-width Cauchy bands must match the actual finite cap construction, and one entire connected closed time family must pay all three Gram errors, the normal tube, the original refinement precision, and the requested witnesses. Source, input, exact README reads, original jobs, and artifact identities are recorded in [the R1548 ledger](../notes/2026-12-10-r1548-frozen-shoulder-budgets.md). This proof does not combine its initial graph with the reach of a different body.
