# R3207 and R3255. Numerical fits on two long windows on the B material sphere

**Held-grid evidence.** On $[5/12,.622]$ and $[.735,.856]$ start from $Y_R$ with its initial $g_B$. Solve for actual positions and their first two time derivatives at 82 distinct clocks. The following are upper roundings in ppb of sampled maxima over two spatial grids, both charts and all tangent directions at each tested time and material point. The four columns retain the same metric.

Piece | Original | Cubic spline | Cubic Hermite | Quintic Hermite
---|---:|---:|---:|---:
9 | 1.1910 | .4905 | .2665 | .1641
10 | .3744 | .0855 | .0855 | .0855
11 | .3744 | .1101 | .0978 | .0960
12 | .2619 | .0924 | .0922 | .0922
17 | .2875 | .0932 | .0932 | .0932
18 | .3256 | .0960 | .0959 | .0959
19 | .3256 | .1182 | .1000 | .1000
20 | .1713 | .0950 | .0951 | .0950

On 9, the quintic peaks at $.164063,.140438$ after upward rounding on the two checks. They occur at local times $.4304117647058824,.40370588235294114$, neither a fitting time. A further cubic correction using a common eight-dimensional initial solve lowers the unregularized linearized training **sum** of weighted squares by a factor near $.89793$ relative to a correction with fixed initial surface. Yet its cubic interpolant on 9 has peaks $.77050,.90920$ after upward rounding, compared to $1.46389,1.64041$ for the extra fixed-reference cubic step. For the lowest observed maximum on these intervals one can keep the original metric and use the velocity and acceleration data.

**B time jets.** Consider pieces $9,10,11,12$ and $17,18,19,20$ of $Y_R$ with the B metric. In each window take the order-10 cosine grid of each piece in normalized time $u$, counting a shared end once. Use the R2546 band with 77 angular slots and the $(249,143)$ mesh obtained by bisecting old cells with midpoint in the first or last four percent of each radius, also those on the shoulder with midpoint in $(.84,1.92)$. Use four midpoint radii and 227 midpoint angles plus boundaries for training. Flatten an orthonormal Gram error as $r=(a,\sqrt2 b,c)$ and denote its differential at the old position by $J$. Write $Q$ for the quadratic error of an increment, $B$ for twice its polarization. Set
$$
 \beta=\min\left(15,\left(1+\frac{|r|^2}{\operatorname{mean}|r|^2+10^{-27}}\right)^{.295}\right).
$$
Use $T(f)$ from R3099 with damping $2\cdot10^{-11}$ and free waist. Take $z=T(r)$ and replace it twice by $T(r+Q(z))$. Copy the position increment at shared ends. Compute $P',P'',r',r''$ for the old tangents and errors by differentiating order-20 cosine interpolation. With $L(f)$ formed by $y=T(f)$ followed twice by $y=T(f+B(z,y))$, use
$$
 z'=L(r'+B(P',z)),\qquad z''=L(r''+B(P'',z)+2B(P',z')+2Q(z')).
$$
Compare cubic splines with not-a-knot boundary conditions and piecewise Hermite cubics and quintics using these data. Only continuity of position at an interface is imposed.

**Changing the common reference.** Keep the resulting moving fields and form $\bar r_j$, the mean of the eleven actual nodal errors in piece $j$, and $\bar r$, the mean over the 82 distinct clocks. First shift only the initial position to fit $\bar r$ by the same three-step rule on $-\bar r$ with exponent $.28$ and cap 20. Also form eight trial initial fields $x_j=T_0(-\bar r_j)$, sharing the initial factor from $\bar r$.

Next take one differential $J_i$ at each corrected clock and form nine residual columns $f=(r_i,-J_0x_1,\ldots,-J_0x_8)$ with $J_0$ on the B initial surface. Use $y_{ik}=T_i(f_k)$ with exponent $.34$, cap 30 and damping $7\cdot10^{-13}$, reverting to $10^{-11}$ if factorization fails. Minimize
$$
 \sum_i\left\|\sum_{k=0}^8 a_k\beta_i(f_k+J_i y_{ik})\right\|^2+
 .00015\sum_{i,k>0}a_k^2\|\beta_i f_k\|^2,
 \qquad a_0=1.
$$
Rescale the last eight coefficients together if their absolute sum exceeds 15. Add $\sum_{k>0}a_k x_k$ to the B initial surface and $\sum_k a_k y_{ik}$ to the corresponding moving poses. Fit the resulting increments by the same cubic splines and compare with $a=(1,0,\ldots,0)$. In each test evaluate the nonlinear Grams relative to the actual initial surface in that column.

Use $(4,.317,257)$ and $(5,.863,281)$ shifted spatial checks on this partition with the R3099 boundary convention and all times of cosine orders 30 and 10 plus $(i+\mathrm{shift})/17$, $0\le i<17$. The two windows have no common boundary. Neither their connections to the rest of the movie nor continuum error or reach are tested here.

[Position and derivative solve](https://github.com/Rogerhu12/math-research-public/actions/runs/49067954791), [source](https://github.com/Rogerhu12/math-research-public/commit/6e335c090a4228a6353a550e9ca89f94b843e2b5). Use only the two completed training states from artifacts 16660706126 and 16659960189. The original check stopped after saving these arrays. [Independent evaluation and reference solve](https://github.com/Rogerhu12/math-research-public/actions/runs/49076746503), [source](https://github.com/Rogerhu12/math-research-public/commit/321bc9ea1510c5026f9a601d6907bcdb04739d6d), artifact 16664821858. SHA-256 in order of training states, reference solve and held report

    015b5ff8bcc4bb95b0e9231d79df89668b08090401f4077039f9b023d69b3564
    2509b51fa12df57dd829befcb30612415e3f7edace69cfd890db8b46697e8062
    5b2e3623e541d5e8d337400ee2a020f1b5933ba128d538cd56c2e35ba66222d8
    e269f8ad3e9b24fbcec6e3c432e212ad8964c65595baf9b42cd9affc2e8c713f
