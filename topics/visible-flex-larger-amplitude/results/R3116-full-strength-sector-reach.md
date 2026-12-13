# R3116. Full strength on all 392 intervals of the original marked sphere

**Computer-assisted proof.** Keep $F$, the actual R2151 movie, its initial map $X$, induced metric $g_*$, material labels and entire clock. The complete 393-position correction $C$ and seven-stamp polynomial $Q_6F$ are those of R2300. For either
$$
 P_0=F+C,\qquad P_1=Q_6F+C ,
$$
all the paths $(1-s)F+sP_i$ with arbitrary continuous $0\le s(t)\le1$ are motions of embedded spheres, continuous in spatial $C^2$, starting at $X$, with reach $>.33066>D_0/10$. Their terminal estimates are $\delta_{\rm mat}>.6636544>.2D_0$ and $\delta_{\rm E}>.0653544$.

In particular the full $P_1$ and its R2300 positively scaled version $\widehat P_1$ now have the tube **throughout the movie**. In ppb,
$$
 E(P_1)<2.03454379,\qquad E(\widehat P_1)<2.01889939,\qquad
 E(F)-E(\widehat P_1)>.60124 .
$$
The scaled version has the same reach and displacement lower bounds just stated. These are whole-sphere and whole-time relative Gram estimates. The $.01$ ppb requirement is still open. The stronger unscaled position $P_1$ can directly replace $Y$ in the thirteen independent tests of R3104 and in R3112.

## The denominator from the metric

Write $a=F_t^*e$, $V=P_i-F$. Test a vector $v$ with $a(v,v)=1$. R2300 and R3104 give
$$
 |dP_i v|^2\ge1-\mu,\qquad \mu=10^{-8}.
$$
Indeed the $g_*$-relative errors of $F$ and $P_1$ are at most $4.33733415$ and $2.03454379$ ppb. For $P_0$ replacing $Q_6F$ by $F$ costs less than $.000166$ ppb by the $8.289\cdot10^{-14}$ differential bound of R3104. For $\nu\ge\|dV\|_a$ the exact chord identity gives
$$
 |d(F+sV)v|^2\ge 1-s\mu-\nu^2/4 . \tag{1}
$$
This keeps the already enclosed Gram at both ends of the blend. In particular there is no first-order cost in $\nu$ in the denominator of the curvature estimate.

On each native material and time root use R2253's bounds $\sigma,\Gamma,k$ for minimum stretch, connection difference and old curvature. The eight geometric reports of [run 48985324151](https://github.com/Rogerhu12/math-research-public/actions/runs/48985324151) give the flat first and second bounds $D,H$ for $C$ on every refined radial cell. For $P_1$ only, include R3104's physical remainder for $Q_6F-F$. Write $D_q,H_q$ for its flat differential and Hessian bounds, using $2.4500000001$ and $3.4650000001$ times the respective component bounds, and take both zero for $P_0$. Use
$$
 \nu=(D+D_q)/\sigma,\qquad
 B=(H+\Gamma D)/\sigma^2,\qquad B_q=(H_q+\Gamma D_q)/\sigma^2
$$
with the upward reserves of the program. The full covariant Hessian of $C$ on $v,v$ has norm at most $B$. If $J$ bounds its absolute projection on the **new** unit normal, the absolute normal curvatures of the blend are at most
$$
 \frac{k+s(J+B_q)}{1-s\mu-\nu^2/4} . \tag{2}
$$
Here the connection subtraction is immaterial in the final contraction, and the old covariant Hessian is normal to $F$. The expression increases with $s$. First try $J=B$. This suffices on the whole disk. On the shoulder some tests require the actual angular dependence and normal direction.

## Simultaneous signed Cartesian sectors

Take the eight normal archives in [run 48916814913](https://github.com/Rogerhu12/math-research-public/actions/runs/48916814913). Each key specifies the chart, native radial cell and its half, half-angle sector and its half, and time quarter of one of the three original slabs. The stored columns 8 through 13, numbered from zero, are a Cartesian box for the unnormalized cross product of the old tangents. The earlier program uses the positive old joint vertices after the two spatial bisections and two time bisections, with $8\cdot10^{-8}$ allowance, adds the enclosed R2237 tangent correction and takes the interval cross product. All sixteen descendants per root are present. The code intersects the closed radial cells with the native halves, and each physical time interval with every quarter it meets. Endpoints of every intersecting interval are included when bounding the correction.

Normalize the midpoint of the cross-product box to $n_0$. A positive lower bound $c_0$ for its cosine with all eight vertices gives that same bound with every nonzero vector of the box by convexity of the circular cone. Use chord radius $\rho=\sqrt{2(1-c_0)}$ with outward reserves, reverting to 2 for an uncertified cap. The homotopy of tangent planes and $|dVv|\le\nu$ put every new normal within $\rho+2\nu/(1-\nu)$ of $n_0$.

On the shoulder the program reconstructs the Cartesian value, two derivatives and three Hessian rows of the genuine correction at **all** necessary clock endpoints. It uses the same waist terms and three spline spaces as the eight geometric reports. Each refined radial interval stays inside all spline and cutoff pieces. In the radius the words have degree at most eight, from the quintic cutoff and cubic splines. Use 31 Lobatto nodes and the factor $\sec(8\pi/60)$ for a scalar projection, then take the supremum over unit test vectors. In longitude each half-sector extends from $2\arctan((2j+h)/24)$ to $2\arctan((2j+h+1)/24)$, $0\le j<12$, $h=0,1$. Use 32 equal subintervals. For Fourier coefficients $a_m$ in a given Cartesian component the linear interpolation charge is at most
$$
 (\Delta q)^2\sum_m m^2|a_m|/8 .
$$
The vector rows use common nodes. Stack first derivatives, or stack second derivatives counting the mixed one twice. Convexity of the Euclidean norm bounds the interpolant at intermediate angles. Do this for the full stack and also after projecting each ambient vector on $n_0$. Add the respective connection costs using the first derivative stacks, divide by $\sigma^2$ and take the larger adjacent endpoint value. The latter step uses the exact linear interpolation of the complete correction in physical time. This yields bounds $M,L$ for the full and projected directional covariant Hessians, with $M$ also clipped at $B$.

Let $c=\max(0,1-(\rho+2\nu/(1-\nu))^2/2)$ with the program's downward allowance, $p=\min(L,cM)$. A valid choice in (2) is
$$
 J=cp+\sqrt{(1-c^2)(M^2-p^2)}
$$
with the indicated reserve, clipped at $M$. For $L\ge cM$ this gives $M$. Otherwise a vector of length at most $M$ whose axial component has modulus at most $L$ projects most on a direction of cosine at least $c$ by using the limiting cosine and axial component $L$. Both curvature signs are covered.

The program evaluates the radial and trigonometric factors with 320-bit Arb, requiring conversion error below $2^{-52}|x|+2^{-135}$. For the shoulder each non-waist radial combination has four entries and the waist combination two. The allowance $10^{-13}$ times the summed absolute products plus $10^{-28}$ per family covers the short contractions, angular multipliers and additions. The length-129 Fourier sums and unit projections use $2\cdot10^{-12}(1+\sum|a_m|)$ per component in addition to the coefficient reserves. The radial factor has $2\cdot10^{-12}$ relative enlargement. The code adds $10^{-11}$ at the stack bounds and $10^{-10}$ at the final cap evaluation, with $2\cdot10^{-10}$ added to each old curvature cap. The test uses $3.024239$ as its ceiling. In particular no projected estimate on a polar denominator is needed.

## Support, similarity and reproduction

The [geometric reduction](https://github.com/Rogerhu12/math-research-public/actions/runs/48985324151/job/150709973675) gives $|C|<9.054\cdot10^{-8}$ and $D<4.247\cdot10^{-6}$. The time remainder has norm below $10^{-10}$ by integration to the reflected label as in R3104, and vanishes at the terminal knot. R2159 gives a normal chord below $.00006$ throughout the blend. The loss in R2151's weighted support at $.3308$ is less than
$$
 .000003+.00006(1.989+2\cdot.3308)<.11476 .
$$
The two-sided offset proof now gives the embedding and reach at least $\min(.3308,1/3.024239)$. Both terminal displacement witnesses lose less than $10^{-7}$. For $\widehat P_1$ take the R2300 positive squared similarity, which is one at both ends. Its squared factor differs from one by less than $4.1\cdot10^{-9}$ by dividing the two certified relative squared lengths at any point. Multiplying the reach by at least $1-4.1\cdot10^{-9}$ still gives more than $.33066$. Finally use $E(F)>2.6201420158$ for the decrease.

[Full program](https://github.com/Rogerhu12/math-research-public/commit/cac53b2692575b55d4ff8164b287f6138699d18e), [run 49052028769](https://github.com/Rogerhu12/math-research-public/actions/runs/49052028769). Both geometry columns take the full step on all 392 intervals. The following bounds include a rounding margin on the output. Only 504 angular refinements are needed on the shoulder.

Chart | Job | Artifact | Curvature upper bound | SHA-256 of the chart report
---|---|---|---|---
Shoulder | 150883109634 | 16651899233 | 3.024229 | `1b07ae9ebcc8be6c454ab5c5aae5f6ce7c13584a99278a82b02830fbff28eccf`
Disk | 150883109847 | 16652312415 | 3.022824 | `e8170f07e35c10b9a3a1a4dddec8db4bd512a225f57f29dd0fe0a13068077138`
