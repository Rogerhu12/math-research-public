# A sign-changing waist with a prescribed two-dimensional metric and a uniform analytic continuation

**Proved.** We give an exact motion on an annulus with positive width through the five waist curves of the free-curvature disks. Its initial diameter is below $2.98$, reach including the two boundary circles is at least $.29869$ at every time, and at $t_*=1-1/8192$ the material displacement exceeds $.897$ for arbitrary orthogonal alignments and the unmarked displacement is positive. The metric on the whole annulus can be prescribed from the central disk, including its nonconstant sign-changing waist curvature and every higher radial coefficient. This provides common inner data for the two cap problems. It does not supply the missing closed complements.

## Actual data and the curvature adjustment

Use $C=1.0477$, $R=.29869$ and arclength $s=C\phi$. Divide every integer below by $2^{60}$. The arrays give the waist data from pivot-1.npz in [the smooth five-position calculation](https://github.com/Rogerhu12/math-research-public/blob/e00865c870442c850c60ad517aefaffe3323ab84/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/e00865c870442c850c60ad517aefaffe3323ab84/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48903501550, archive 16586360028 SHA-256 901d38a1916471c5334e2ed4c0c51e1440e27cf3ed04ba65f0d60a38cb251e65, file SHA-256 735f6a3d2f238b3a062204ec4e6a5f5ac472de3418ef29ed5556bdb2817221ee. Only the listed numbers are needed for the explicit annulus with the simple metric below.

```text
A = [1464148383738904320, 585816924598622336, 423994175383060480, 414196549063780352, 157639331811585504, -84463802222951952, -125340108296775312, -45743179503363104]
B = [1036643464289892864, -464874969087340864, -810871219838442624, -730245680610867328, -530224704296417920, 6005889820572259, 301718853726677824, 140505177482917984]
M = [0, -1155680974020682496, 0, 96649237341017328, 0, -122360130978682112, 0, 188981885571887520]
k = [411935131806820160, -612076394901111296, 474484406441760640, 192128349755316320, -174905541895974752, 31843353952943024]
```

Interpolate $w$ linearly between $A,B,M$ at $0,1/4,1/2$. Put $w_i(t)=(-1)^i w_i(1-t)$ on the second half, starting subscripts at one. Define
$$
 a=\phi+\sum_{i=1}^8 w_i\sin(2i\phi)/(2i),\quad q=\partial_\phi a,\quad
 J=\sum_{j=0}^5 k_j\cos(4j\phi),\quad K_*=.948 J.
$$
Let $O_t$ be the centrally symmetric primitive with $\partial_s O_t=T=(-\sin a,\cos a,0)$. Its outer normal in the plane is $n=(\cos a,\sin a,0)$ and $T_s=-(q/C)n$. The closed curve is strictly convex. Indeed $q>0$ below, the tangent has winding one and opposite tangents at opposite parameters, and the height along any fixed direction has just one maximum and one minimum. We use the following strict bounds throughout:
$$
 q>.08,\qquad C-Rq>.02,\qquad q\pm RC K_*>.004. \tag{1}
$$
The last condition is significant for physical disks. With the original $J$ at $A$ and $\phi=.995$ one has $R C|J|/q>1.027$. Thus the original transverse curvature is above the allowed value for this radius. The evaluation follows by the degree-113 Taylor polynomial for sine and cosine at zero with absolute remainder at most $20^{114}/114!$ on the arguments here. To realize the change in any of the three quintic disks, on the first span $0\le v\le h=.008$ add to its horizontal position
$$
 .052 L^2 h^2 \frac{(v/h)^2(1-v/h)^3}{2}\frac{C J}{q}\,n,\qquad L=2.285732426255858.
$$
Keep every later span unchanged. This preserves the two-jet at the right edge and the one-jet at the waist. In $r=Lv$ the new second derivative at zero is $-C K_* n/q$. This operation alone makes no claim about curvatures away from zero.

For reproducibility, (1) uses only rational tests. By affinity in $w$ and quarter-shift symmetry it suffices to check three rows. With $u=(1+\cos(2\phi))/2$ put $P_0=1,P_1=2u-1,P_{i+1}=2P_1 P_i-P_{i-1}$. Substitute $P_i$ in $q$ and $P_{2j}$ in $J$. For each degree-at-most-ten power series $f=\sum f_j u^j$ initialize the eleven entries
$$
 b_i=\sum_{j\le i} f_j \binom ij/\binom {10}j.
$$
Accept when every entry is positive. Otherwise use the two side columns of the successive adjacent averages (the second in reverse order), recursively. The accepted leaf counts and maximum depths are as follows. The smallest accepted entry over the table exceeds $.00020$. Bernstein positivity proves the assertions on closed cells.

|row|$q-.08$|$C-Rq-.02$|$q+RCK_*-.004$|$q-RCK_*-.004$|
|---|---:|---:|---:|---:|
|A|3 / 2|1 / 0|4 / 3|5 / 4|
|B|4 / 3|5 / 4|5 / 4|3 / 2|
|M|10 / 5|2 / 1|6 / 3|8 / 4|

In particular $K_*(0)>.26$ while $K_*(\pi/8)<-.19$.

## Fix the metric before extending any position

In coordinates $(s,r)$ choose any one-sided real analytic positive metric $g$ near the waist with the following initial metric data, as realized by a disk having
$$
 X(s,0)=O_M,\qquad X_r(s,0)=e_z,\qquad X_{rr}(s,0)=-C K_*n/q_M .
$$
More precisely only $g=I$, $\partial_r g=0$ and $\partial_r^2g_{ss}=-2K_*$ at zero are needed. These identities follow directly by differentiating the disk. Two choices are the first form of the adjusted central disk on its first span, or the explicit metric $dr^2+(1-K_*(s)r^2/2)^2 ds^2$. The first choice is analytic from above by the finite trigonometric terms, the positive denominator and the quintic on that span.

For each $O_t$ impose $X(s,0)=O_t$, $X_r(s,0)=e_z$ and solve for the vector $X_{rr}$ by
$$
\begin{aligned}
 X_r\cdot X_{rr}&=\tfrac12\partial_r g_{rr},\\
 X_s\cdot X_{rr}&=\partial_r g_{sr}-\tfrac12\partial_s g_{rr},\\
 X_{ss}\cdot X_{rr}&=|X_{sr}|^2+\partial_{sr}g_{sr}
       -\tfrac12(\partial_{ss}g_{rr}+\partial_{rr}g_{ss}).
\end{aligned} \tag{2}
$$
The determinant has absolute value $q/C$ on the waist. In particular the equation at zero gives $X_{rr}=-C K_* n/q$, with no division by $K_*$. Write $E=X^*e-g$. The first equation forces $\partial_r E_{rr}=0$, the second then gives $\partial_r E_{sr}=0$, and the last gives $\partial_{rr} E_{ss}=0$ by the product rule. The initial errors and $\partial_rE_{ss}$ vanish, proving exact equality. In the central-disk choice uniqueness gives precisely the adjusted disk at the middle time. Reflect across the horizontal plane for $r<0$, using the reflected metric there. The jets give $C^2$ across zero.

## Convergent recursion at fixed inputs

Put $U=X_s,V=X_r$. Use $U_r=V_s$ and $V_r$ from the row inverse in (2). In the $r$ series, the coefficient of order $j+1$ is the order $j$ on the right divided by $j+1$. Reconstruct $X$ by integrating $V$ with the prescribed initial curve. This gives $X_s=U$ by the first equation.

Here are details ensuring a common width and fixed-input convergence. Subtract the initial functions from $(U,V)$ and denote the six unknowns by $z$. Near each base point use $x=s-s_0$. The resulting right sides are analytic in $(x,r,z,z_x)$ at zero. All have a common coefficient majorant
$$
 \frac{D}{1-B(x+r+\sum_{i=1}^6(z_i+p_i))},\qquad p=z_x, \qquad B,D\ge1.
$$
Indeed on a sufficiently small complex polydisk the determinant stays nonzero, and boundedness and Cauchy estimates suffice. One can take $D$ at least the largest modulus on that polydisk and $1/B$ at most its radius. Compactness in the real base point and time makes these choices uniform, since all the initial curves have common complex neighborhoods with continuously varying analytic data. For the given finitely many formulas one may also halve the polydisk until interval bounds exclude zero in the determinant and all denominators.

Take $\lambda=96BD$ and $w=W(x+\lambda r)$ with $W(0)=0$ and
$$
 W'=P(y,W),\qquad P=\frac{D/\lambda}{1-B(y+6W+6P)}.
$$
On $|y|\le1/(8B),\ |W|,|P|\le1/(48B)$ the denominator has modulus at least $5/8$. Iteration from zero stays in the $P$ disk and its derivative in $P$ has modulus at most $.16$. It gives a holomorphic function with nonnegative coefficients and Lipschitz bound $.16/(1-.16)$ in $W$. Integration from zero on this $y$ disk is then also a contraction on the indicated $W$ ball, preserving coefficient nonnegativity. Thus
$$
 w_r=\frac{D}{1-B(x+\lambda r+6w+6w_x)}
$$
dominates the six majorants after substitution. Its initial coefficients dominate the zero data. Induction on the $r$ order, using coefficientwise domination also after $x$ differentiation, proves convergence where $|x|+\lambda |r|<1/(8B)$. Uniqueness patches the periodic germs. On smaller closed domains the series and the required derivatives converge uniformly with geometric tails by Cauchy estimates. In particular the maps depend continuously on $t$ in $C^2$ and truncation gives vanishing Gram error at the same prescribed metric, waist and time interval. This convergence is for the collar alone.

## Reach including the boundary

At $r=0$ the two principal curvatures in absolute value are $q/C$ and $C|K_*|/q$. By (1) both are uniformly below $1/R$. For some $R'>R$ every planar waist has curvature less than $1/R'$. It has an interior tangent disk of radius $R'$ at each point. Indeed parameterize by normal angle $a$. The curve $O-R'n$ has derivative $(C/q-R')T$ in that angle and so bounds a convex body. Adding the radius-$R'$ disk to that body restores the original supporting points. In particular for any two points on the waist
$$
 |n(p)\cdot(q'-p)|\le |q'-p|^2/(2R').
$$

The strips $|r|\le h$ are embedded for all sufficiently small fixed $h>0$, by local immersion and compactness. More explicitly any double points for widths tending to zero must limit to the same waist parameter, whereas projection onto the limiting tangent plane is uniformly injective nearby by closeness of its derivative to an invertible constant. For a nearest point $p$ of an exterior point, the unit vector $\nu$ from $p$ toward that point is normal at interior parameters. At an edge it is a combination of the normal and the outward unit conormal with nonnegative conormal coefficient. We claim uniformly for small $h$ that
$$
 2\nu\cdot(q'-p)\le |q'-p|^2/R\qquad(q'\text{ on the strip}).
$$
Otherwise take a violating sequence with widths tending to zero and convergent parameters, times and unit vectors. Distinct limiting waist points contradict the stronger planar bound since the limiting conormal is vertical. At coincident limiting parameters, expand to second order at the first point. The first order dot product is nonpositive, including at the boundary. In the limit the metric is the identity, the conormal component pairs to zero with every second derivative, and the normal component gives a quadratic form of norm strictly below $1/R$. Uniform $C^2$ continuity supplies the little-oh remainder, again a contradiction. Two different nearest points at distance $d<R$ would give equality with $1/d$ instead of $1/R$, proving the reach claim.

## Simultaneous displacements

Let $p_0,q_0$ be the initial positive axial radii at $\phi=0,\pi/2$. By symmetry these are $C$ times the integrals of $\sin a,\cos a$ on the first quadrant, respectively. One obtains
$$
 1.41989<p_0<1.41991,\qquad .52209<q_0<.52211 .
$$
A short rational check is to sum the midpoint values with 1024 equal panels. With $\pi$ replaced by $3.14159265358979323846264338327950$ and each trigonometric function replaced by its Taylor polynomial through degree 113, the two weighted sums lie respectively in $(1.4198965,1.4198966)$ and $(.5221006,.5221007)$. The inner arguments are below $25.14$ in absolute value, so Taylor errors are bounded by $25.14^{114}/114!$ each, with the inner errors propagated by the unit derivative bound. The change from rounding $\pi$ is below $10^{-27}$. The second derivatives of the weighted integrands have absolute value below 32 by $C(\max q^2+\sum 2i|A_i|)<32$, giving midpoint errors below $.000005$.

For $0\le\phi\le.2$ the vertical coordinate in the planar quadrant is at most $.2C$. For $\phi\ge.2$ the first coordinate is at most $p_0-.038$, since on $[0,.2]$ one has $q>2$ and $\sin a>.91a$ off zero. For the turn bound use $\cos x\ge1-x^2/2$ on the first four terms and take negative absolute values for the rest. For the sine bound use $a\le .2\cdot3.45$. Consequently the initial waist lies strictly inside the ball of radius $1.49$ and a sufficiently thin closed strip retains this bound.

At the terminal time the axial radii interchange. At $t_*$ the shift from the terminal axial point is bounded by
$$
 \frac{C\pi}{2}\frac4{8192}\sum_{i=1}^8\frac{|A_i-B_i|}{2i}<.00066 .
$$
The two opposite points therefore witness a half-chord change exceeding $.897$. The waist curves at $0,t_*$ are incongruent. A congruence must identify their arclengths up to translation and reversal, preserving the modulus of the second Fourier harmonic of the unsigned planar curvature, whereas $|w_1|$ has strictly decreased. The two compact curves have strictly positive Hausdorff distance modulo rigid motions by compactness of the orthogonal group and boundedness of relevant translations. The closed strips converge to their waist curves in Hausdorff distance as the width decreases. They thus have positive unmarked distance at the very same time for all sufficiently small widths. All width restrictions are simultaneous and one width is fixed before truncating the series.

The extension changes the interior Cauchy data available for a closed cap. To complete the surface one still needs matching positions and derivatives through order two at the two free circles, the same full metric on the remaining disks, and the global reach and diameter inequalities after attaching them.
