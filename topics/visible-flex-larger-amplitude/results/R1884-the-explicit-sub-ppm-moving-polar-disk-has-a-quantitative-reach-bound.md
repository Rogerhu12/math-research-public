# The explicit sub-ppm moving polar disk has reach greater than .33178

**Status: proved.** For the fixed strong $C^2$ family $\widehat P_t$ in R1876, at every real time $0\le t\le1$ the whole closed disk, including its rim, has Euclidean reach at least $1/3.014>.33178$. On this same family the three relative Gram errors with respect to its own initial metric are below $2.904\,10^{-8},4.862\,10^{-7},2.274\,10^{-7}$, respectively. This applies at the finite representative $d_0=2.9430145053315812\,10^{-6}$ and $b=.004$. The two annuli from the waist to the moving rims remain to be constructed with controlled metric and normal balls. R1958 separately treats the exactly balanced elliptic cap.

## Cartesian two-jets from the actual position

Use precisely the R1876 interpolant of the high R1872 position array, with its ideal time and radius Lobatto nodes and periodic angular nodes. Its center correction projects the linear polar jet onto frequency one and the quadratic polar jet onto frequencies zero and two. In the moving Cartesian orthonormal polar basis write
$$
 U=\widehat P_y,\quad V=\widehat P_q/y,\quad W=\widehat P_{yy},\quad
 S=(\widehat P_{yq}-\widehat P_q/y)/y,\quad
 T=(\widehat P_{qq}+y\widehat P_y)/y^2 .
$$
The last three are the Euclidean Cartesian Hessian of the three position components evaluated on radial-radial, radial-angular and angular-angular unit vectors. The extra terms differentiate the rotating frame. With $B=(\widehat P-\widehat P(0))/y$ and $C=(B-B(0))/y$, exact polynomial cancellation gives
$$
 V=B_q,\qquad S=B_{yq},\qquad T=C_{qq}+C+B_y .
$$
Here $B_{qq}(0)=-B(0)$ for every angle. These identities evaluate all five jets at the pole by polynomial continuation. R1876 gives continuity of the corresponding Cartesian tensor and preserves the entire original rim two-jet.

Put $N=(U\times V)/|U\times V|$. With the upward choice of normal define
$$
 g=\begin{pmatrix}U\cdot U&U\cdot V\\U\cdot V&V\cdot V\end{pmatrix},
 \qquad H=-\begin{pmatrix}N\cdot W&N\cdot S\\N\cdot S&N\cdot T\end{pmatrix}.
$$
The chart has positive horizontal Jacobian by R1876. The certificate below proves $H>0$ and $3.014g-H>0$ everywhere. Thus its two principal curvature magnitudes are strictly below $3.014$ and its height as a function of the horizontal position is strictly concave.

## Enclosing the finite input and the entire time interval

The producer first computes the DCT-I in time and the normalized radial variable $z=1-2y$ and the real Fourier transform in angle. It takes the binary input entries as exact. Each transform row coefficient is enclosed using 240-bit Arb, scaled by $2^{160}$, checked to have radius below $.01$ and reduced to the integer floor of the midpoint. The resulting error is at most $2\cdot2^{-160}$ per entry. Every binary input is rounded down at scale $2^{160}$ with error below one unit. The three matrix products use exact integer dot products and a single floor per output. Each normalized DCT or Fourier row has absolute sum at most two. Successively using lengths $25,145,257$ and initial magnitude below four gives component coefficient error below $30000\cdot2^{-160}$. Its sum over all $25\cdot145\cdot257$ coefficients bounds the raw position sup error.

For the finite-precision polynomial one may discard the angle-dependent roundoff at $y=0$ and replace that row by the true angle-independent center. This changes the raw position error bound by at most a factor two. It leaves its radial derivatives and the divided differences used in the kernel invariant. Division by $y$ always means subtracting the endpoint constant before dividing. For Chebyshev coefficients $a_k$ of the dividend and $b_k$ of its quotient this gives
$$
 b_{k-1}=2b_k-b_{k+1}-4a_k\quad(k\ge2),\qquad b_0=b_1-b_2/2-2a_1 .
$$
The integer divisions here and in differentiation are exact by the factor four in the recurrence and the even coefficients of the derivative formula. The R1876 cutoff is obtained by polynomial multiplication using denominator $2^{280}$, which pays all halvings through degree 132. Apply both center projections before forming the second divided difference. Markov's bound on $[0,1]$ gives $2n^2$ for one derivative of a degree-$n$ polynomial and $4n^4$ for two. For a raw error of norm $\epsilon$, the value of its first divided difference at zero is at most $2n^2\epsilon$ and the derivative there is at most $2n^4\epsilon$. The sup-norms of the projector differences are at most three and four. As $0\le\chi\le1$, a bound $10n^4\epsilon$ covers the center-corrected position error at $n=144$. For the corrected field the second divided difference is at most $2n^4$ times its position sup-norm, by the Taylor integral remainder. Applying the one- or two-angular-derivative bounds $128,128^2$ to the identities above makes the propagated error of each of the five jets less than $5\cdot10^{-12}$.

All derivatives are obtained before truncation. The retained degrees are 23, 60 and 48 in time, radius and angle. The sum of the moduli of every omitted coefficient is included in each component error. The largest omitted bound including transform errors is $.012134$ in the axial $T$ component. The certificate covers 144 time intervals and 768 radial intervals in their cosine angles and 1024 periodic angular intervals. In one interval of length $\delta$, linear interpolation incurs at most $\delta^2\|p''\|_\infty/8$. Tensor multilinear interpolation has norm one at each stage, so the three errors add. For each retained scalar polynomial its actual absolute coefficients weighted by the corresponding squared frequencies bound each second derivative. At the rim the radial interpolation error is zero. Errors in converting the retained coefficients, evaluating the three contractions and constructing cell enclosures are included. In particular the evaluation allowance $2\cdot10^{-12}(1+\|a\|_1)$ exceeds the roundoff for dot products of lengths 24, 61 and 97 and the 240-bit trigonometric entries converted to binary64. Each full-cell enclosure contains the convex hull of its eight vertex values enlarged by these errors and its discarded tail. All non-finite result bounds and nonpositive divisor lower bounds fail the certificate.

On each box the lower eigenvalue of a real symmetric matrix with lower diagonal bounds $a,c$ and absolute off-diagonal upper bound $b$ is at least $(a+c-\operatorname{hypot}(a-c,2b))/2$. The computation separately encloses $H$ and $3.014g-H$. At $y=1$, set $D=(V\cdot V)U-(U\cdot V)V$ and $A=T-U=\widehat P_{qq}$. The planar orientation numerator is $e_z\cdot(V\times A)$. The inward geodesic curvature numerator is $-D\cdot A$, since $D$ points out of the disk and is orthogonal to the rim tangent. The table rounds all lower bounds down.

| Time cells in cosine order | $H$ | $3.014g-H$ | Planar rim numerator | Inward rim numerator |
|---|---:|---:|---:|---:|
| 0–23 | .48965 | 2.93363 | 1.21315 | 1.85683 |
| 24–47 | .50192 | 2.95300 | 1.24641 | 1.84894 |
| 48–71 | .53860 | 3.01579 | 1.33046 | 1.84816 |
| 72–95 | .53860 | 3.01130 | 1.32995 | 1.84924 |
| 96–119 | .50192 | 2.94655 | 1.24621 | 1.85022 |
| 120–143 | .48965 | 2.92686 | 1.21316 | 1.85841 |

## The closed disk and its boundary normal cones

The R1876 horizontal map is injective on the closed material disk. The projected rim is therefore simple. Its positive curvature makes it the boundary of a convex planar domain. The inward geodesic curvature is strictly positive, and the graph incidence and shape tests give strictly concave height. These are the geometry hypotheses of the reach identity in R1890.

For clarity the present finite map is $C^2$ at its pole and smooth on a full rim collar. This regularity suffices in the proof of that identity. The local extension and convex normal neighborhood used to exclude a shortest path touching the boundary in its interior are required only on the smooth collar. At an interior point the metric is positive and $C^1$. A constant-speed length minimizer is locally Lipschitz in any regular material chart and minimizes energy. The weak Euler–Lagrange equation gives locally bounded derivative of its momentum $g_{ij}\dot x^j$. Inverting the metric first gives continuous velocity and then continuous acceleration from the same equation. Its ambient acceleration is normal and bounded by the maximal absolute principal curvature $C_{\max}$. This argument includes geodesics through the pole.

For an intrinsic minimizing arc of length $\ell\le\pi/C_{\max}$, projection on its midpoint tangent gives chord length at least $2\sin(C_{\max}\ell/2)/C_{\max}$. Above a convex planar base, moving the lower endpoint towards the higher along their projected chord on a concave graph strictly decreases their squared distance. Hence any shortest extrinsic chord among pairs with intrinsic distance at least $\pi/C_{\max}$ is attained at equality and has length at least $2/C_{\max}$. The closed-set metric-distortion criterion applied in R1890 now gives reach at least $1/C_{\max}$, including one-sided boundary conormals. Interior principal directions give the reverse inequality, including rim curvatures by continuity. The four directed tests above prove the asserted lower bound for the whole family.
