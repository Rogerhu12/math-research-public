# R201. True radial transfer under mesh refinement on the fixed physical metric

Fix the original a253 metric `25b77868…` and its rotational interior solution. On original log-radial cell 81, the relative induced-infinity-norm errors of the physical first-variation transfer lie in the following intervals. Each printed value is a center with radius one unit in its last displayed decimal. The entries use the binary64 midpoint abscissas of the original collocation code, with the physical coefficient there evaluated in exact real arithmetic. The first three partitions come from the 977-, 4693- and 9012-node annulus meshes. The remaining three are further local bisections of this cell.

| physical frequency | 1 step | 16 steps | 32 steps | 64 steps | 128 steps | 256 steps |
|---:|---:|---:|---:|---:|---:|---:|
| 66 | 1.048593857 | .217500500 | .015455035 | .000997338 | .000062839 | .000003935 |
| 96 | .982030578 | 1.609177460 | .143967678 | .009828750 | .000625298 | .000039244 |

The same enclosures at the displayed precision apply on the three actual meshes with exact mathematical midpoints. Frequency 96 has larger error at 16 steps than at one step, and strictly smaller error at each subsequent displayed refinement. With the metric and either frequency fixed, exact-real uniform refinement of this cell converges to its continuous transfer with error of order four. The theorem concerns the rotational interior first variation. The nonzero a253 annular field has different linearized coefficients and prescribed outer height. Its original angular boundary equations and cap seam still require separate solutions.

## Derivation of the physical equation

Let the nonzero cosine coefficients of normalized height and normalized slope be $u,p$, and let $x$ be the original log-radius. At the rotational interior state all angular perturbation variables vanish, including the zeroth slope perturbation. The undivided physical kinematic and Darboux equations reduce to zero. In their first variation for angular frequency $n>0$, the product of the perturbation of `S` and the zero background radial slope derivative drops out. The kinematic equation gives $u'=p-(1+A)u$. The undivided determinant gives $p'=-2Ap+n^2 A u$, since $u_{\theta\theta}=-n^2u$. Thus, in the same normalization at both endpoints, $Y=(u,p/n)$ satisfies
$$
 Y'=M(x)Y,\qquad M=\begin{pmatrix}-(1+A)&n\\nA&-2A\end{pmatrix}.
$$
The actual endpoints are $3594686837447543/2^{48}$ and $3645316229524269/2^{48}$. They belong to the single original Bernstein piece $[603/50,653/50]$. It lies below the last micro endpoint and hence has material radius below $11\cdot 10^{-6}$ by R194. All thirteen macro windows start at material radius at least .018. The exact positive quintic $a$ therefore gives $w=ra$ and $A=rw_r/w=1+a_x/a$ throughout the cell. Frequency 66 is the first added physical mode of M40 relative to M32, and 96 is the largest of M48. No coefficient extrapolation in angular order is used.

## Exact endpoint enclosure of the variable-coefficient flow

Split the cell into 256 equal rational reference panels. On each, write $x=x_0+hs$, $0\le s\le1$. After multiplying by a positive common integer denominator the exact equation becomes $D(s)Y_s=B(s)Y$, where $D=La(x)$ and $B=Lh a(x)M(x)$ have integer coefficients of degree at most five. Write their coefficients as $D_j,B_j$. The program checks, on every panel,
$$
 d_* = D_0-\sum_{j>0}|D_j| > b_* = \sum_j\|B_j\|_\infty.
$$
The maximal certified $b_*/d_*$ is below .263 for frequency 66 and .379 for frequency 96.

Choose $Q=2^{300}$ and a matrix polynomial $P(s)=Q^{-1}\sum_{k=0}^{32}Y_k s^k$, with integer coefficients and $Y_0=QI$. The integer recurrence rounds the coefficient equation for the Taylor series at each order. The proof uses the independently recomputed full polynomial residual $R=B\sum Y_k s^k-D\sum kY_k s^{k-1}$, including all terms above the candidate degree. For the true fundamental matrix initialized by $I$, variation of constants bounds the endpoint error in $P(1)$ by
$$
 Q^{-1}\frac{\sum_k\|R_k\|_\infty}{d_*-b_*}.
$$
Indeed, the coefficient norm is at most $b_*/d_*<1$, and the propagator over any subinterval of the unit panel is bounded by $e^{b_*/d_*}\le 1/(1-b_*/d_*)$. The local defect norm has bound $Q^{-1}\sum\|R_k\|_\infty/d_*$.

For matrix centers $T/Q,Z/Q$ with induced norm radii $\epsilon/Q,e/Q$, the exact product differs from $TZ/Q^2$ by at most $((\|T\|_\infty+\epsilon)e+\epsilon\|Z\|_\infty)/Q^2$. Round the new center entrywise down to the $1/Q$ lattice and add $2/Q$ to its outward-rounded radius to cover the two entries in a row. Starting with the identity gives an enclosure of the continuous physical transfer $\Phi$ over the entire cell, with radii below $3.068\cdot10^{-43}$ and $3.919\cdot10^{-30}$, respectively.

## Collocation on the actual partitions

Write $L,C,U$ for the exact physical matrix evaluated at the two ends and midpoint, in the order left, midpoint, right. Put $h=x_{j+1}-x_j$. Set the endpoint derivatives equal to $LY_0,UY_1$ and impose the original cubic Hermite derivative equation at the midpoint. After elimination the step matrix is $D_c^{-1}N_c$, where
$$
 D_c=I-h(U/6+C/3)+h^2CU/12,\qquad
 N_c=I+h(L/6+C/3)+h^2CL/12.
$$
The checker uses exact rational substitutions, verifies every $D_c$ is invertible, and encloses each product by rounding its center to the same lattice, propagating its error with the exact step norm. It evaluates both the exact mathematical midpoint and the original binary64 midpoint formula on the actual knots. In the latter comparison it also verifies the binary64 interval length equals the exact endpoint difference. The floating assembly's remaining arithmetic and its rounded spectral table are outside this comparison.

If $(Z,e)$ encloses the true transfer and $(T,f)$ the collocation transfer in induced norm, their true relative error lies between
$$
 \frac{(\|T-Z\|_\infty-e-f)_+}{\|Z\|_\infty+e}
 \quad\hbox{and}\quad
 \frac{\|T-Z\|_\infty+e+f}{\|Z\|_\infty-e}.
$$
The denominator is verified positive. The receipt records outward integer numerators over $10^{18}$ for the numerical comparisons. Their decimal display fields carry no proof obligations.

For completeness, on exact-real meshes tending uniformly to zero the same equation converges at fourth order. The positive quintic makes $M$ smooth with bounded derivatives on the compact fixed cell. For any true solution with unit initial data, its derivatives through order five are bounded there uniformly in the initial vector. Inserting exact endpoint values into $D_cY_1-N_cY_0$ gives the residual of Simpson quadrature for $Y'$, plus $2hC/3$ times the signed error of cubic Hermite interpolation for the true midpoint value. The two terms are $O(h^5)$, by fourth-order Simpson quadrature and fourth-order midpoint-value interpolation. For small $h$, $D_c=I+O(h)$ has uniformly bounded inverse, and $\|D_c^{-1}N_c\|_\infty\le1+Ch$. Propagating local defects over the fixed cell gives $O((\max h)^4)$ in operator norm. The fundamental matrix is invertible, so the relative error obeys the same estimate.

The deterministic verifier is `scripts/resume_a1252693/geometry/fixed_native_radial_transfer.py`. Its [small receipt](../scripts/resume_980f70e5/parameters/fixed-angular/true_radial_linear_cell81.json) binds the source, literal geometry, small grid registry, and regenerated grid bytes `75e57516…`. The latter are reconstructed from the two original high-angular nonlinear return fields by `fixed_native_phase_grid.py`. The additional 64-, 128- and 256-subcell partitions used only for this local theorem are constructed by bisection in the verifier.


根独立运行全部256个参考分片、两物理频率、准确/原浮点中点及全部六档传递，整份回执逐字同4a5fe55f3780bbe3012247cf9c530eb8049b14676bfd96c38d31d3e4a6f246cc；并逐式审原矩阵、整数残差/乘积半径和固定连续问题的四阶极限。对非零高环实际输入的局部Cauchy诊断另记，不能把本定理搬成该非零全边值问题已收敛。
