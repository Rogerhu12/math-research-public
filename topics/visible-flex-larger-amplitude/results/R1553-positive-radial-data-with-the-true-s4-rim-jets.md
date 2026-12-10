# R1553. Positive radial data on both full disks with the true quarter-screw rim jets at every time

**Status: proved within the stated scope.** Fix $r=.19$, $h_0=3/16$ and $h_1=7/8$. Use the original oblique R1524 hard annulus, its material labels, its actual screw center at each time, and one actual closed initial surface from R1537. For its one fixed initial metric $g=X_0^*e$, there exists a family of $C^2$ scalar fields $\phi_h$ on the entire closed material surface, continuous in the spatial $C^2$ norm, such that
$$
\phi_{h_0}=|X_0|^2/2,\qquad
\phi_h=|X_h|^2/2\ \text{on the true hard annulus},\qquad
2\phi_h-|d\phi_h|_g^2>r^2 .
$$
The true hard two-jets match at each rim. The constant $r$ is independent of the material point and time. The complete scalar Darboux equation and a resulting common-metric moving closed embedding are open. R1412 and R1438 give the underlying radial identities. This result supplies global admissible trial fields with the **actual** moving boundary conditions, including the full initial state, for this S4 input.

## Directed estimates on the two material rims

Write $X_h=\Gamma_h-O_h+sB_h$ in R1524 and $s=\ell(q)+.08$ on the fixed northern boundary as in R1537. Define
$$
a_h(q)=\sqrt{|X_h(q)|^2-r^2}.
$$
The other rim is a quarter image. Orthogonality preserves the scalar values and chord lengths, with the actual quarter relabeling at both times. The following upper bounds apply uniformly for every $h\in[h_0,h_1]$.
 
| Quantity | Certified bound |
|---|---:|
| Pointwise range of $a_h$ | $.6635438<a_h<1.048367$ |
| Oscillation within any one time | $<.271714$ |
| Angular derivative on the rim | $|\partial_q a_h|<.499740$ |
| Full two-dimensional hard material gradient | $|da_h|_g<.963572$ |
| Ratio $|a_h(q)-a_h(q')|/|X_0(q)-X_0(q')|$ over all distinct points of one rim | $<.758003$ |

The initial rim is compared in its single fixed ambient placement. At time node $h=i/256$ and angular node $q=j\pi/512$ on the first quarter, use R1524's validated root derivative greater than $1/25$. A cubic guess rounded to a dyadic center lies within $.002$ of the old interpolated center. Its directed residual times 25 encloses the actual root error inside the selected tube. R1534's 16384-step midpoint/quaternion and position enclosures give both vectors
$$
X=P-O+(\ell\pm.08)B,\qquad V=T-(\ell\pm.08)\tau H+\ell' B .
$$
Both signs suffice on the first quarter because the scalar pair $(|X|,X\cdot V)$ is invariant under the actual orthogonal quarter. In the time variation of these invariants no variation of an aligning frame is needed. Put $M=4.73$, $L=\pi/2$, $d_h=1/512$, $d_q=L/512$. The R1534 center speed is at most $o=(ML^2/2+ML^2/\sqrt2)/\sqrt2$. R1537 gives $|V|\le1.2$, $|V'|\le14$ and $|\ell\pm.08|<1/8$. The frame speed at fixed first-quarter parameter is at most $ML$. The coefficients of $V$ in the Frenet frame are independent of time. Thus each node covers a true cell with vector errors
$$
e_X=(ML^2/2+o+ML/8)d_h+1.2d_q,\qquad e_V=1.2MLd_h+14d_q .
$$
Inflate the two norm endpoints by $e_X$ before taking the square root defining $a$. For its angular derivative inflate the node value of $|X\cdot V|$ by $1.2e_X+|X_{\rm node}|e_V$ and divide by the enclosed positive lower endpoint of $a$. The norm code squares nonnegative point endpoints and requires finiteness. The 177 time nodes in the four disjoint index blocks cover the full time interval by adjoining half-cells. Taking an oscillation separately on each node's whole time cell gives the stated single-time bound. On the actual hard strip the outward support $p=-X\cdot N>.3387$ is certified in R1537, and
$$
|da_h|_g^2=\frac{|X_h|^2-p^2}{|X_h|^2-r^2}.
$$
The directed upper enclosure $|X_h|<1.065446$ on the rims gives the full transverse-and-tangential derivative bound in the table.

For shortest angular separation $\delta\le.12$, the true initial curve has speed at least one and unit tangent derivative of norm at most 14. Project its chord on the midpoint tangent, integrate $\cos(14|u|)\ge1-98u^2$ and use positivity on this interval. The chord is at least $\delta[1-(7\delta)^2/6]$. Even with the predeclared upper derivative $.65$ the resulting ratio is below $.736628$. For the complementary pairs, 32768 midpoint steps enclose the 4096 initial full-rim nodes in one fixed ambient frame. The genuine quarter monodromy acts on the centered point and reverses the ruling at each successive quarter. Round each vector on the $2^{-22}$ lattice and enclose its Euclidean error by $.002811$. For index separation $k$ and angular step $\Delta=2\pi/4096$, take the minimum integer squared chord over all starting indices. Its square root in physical units, minus two point errors and $1.2\Delta$, is a lower bound on the corresponding true chords. Both orderings occur by symmetry of distance. The numerator is at most $\min(.65(k+1)\Delta,.33)$. Enumeration of all cells meeting $\delta\ge.12$ gives an upper ratio $.758002157$ and strictly positive minimum lower chord $.11119968$. All vector integer squared sums lie below $2^{63}$.

## Relative extension of the true two-jets

On one rim at $h_0$ extend the original ruled analytic chart across the cut. Let $\pi$ denote nearest projection to this extended initial surface in a small three-dimensional tubular neighborhood of the compact rim. Read the two original material coordinates of $\pi(y)$ and set $b_h(y)=\sqrt{|X_h(\pi(y))|^2-r^2}$ using the matching analytic hard continuation at time $h$. Here the notation $X_h(\pi(y))$ uses those material coordinates. This is a smooth ambient germ, strongly continuous with all its spatial derivatives in $h$. At the rim the operator norm of its ambient gradient is the full hard material norm in the table, since the two hard surfaces have the same metric. Choose a fixed ambient neighborhood with $|\nabla b_h|<.97$ by compactness. In a narrower closed tube, pairs of sufficiently close points have their Euclidean segment in that larger neighborhood. The remaining pairs have a fixed positive separation. As the narrower tube shrinks to the rim their quotients have uniform limsup at most $.758003$, by compactness, continuity and the fixed positive separation. Hence a single closed tube with nonempty interior carries the full germs with ambient Lipschitz constant at most $.98$ for all $h$.

On this closed tube $E$ let $B_h(y)=\inf_{z\in E}[b_h(z)+.98|y-z|]$. It agrees with $b_h$ there, has Lipschitz constant $.98$ on all of Euclidean space and varies uniformly continuously in $h$ on every compact set. Convolve in space with a single small smooth mollifier. On two nested smaller tubes use a smooth relative cutoff, keeping $b_h$ on the inner tube and the convolution outside the outer one. The entire cutoff transition lies in the interior of $E$ where $B_h=b_h$. There convolution converges in $C^1$ uniformly in $h$, so the cutoff derivative error can be made below $.01$. The resulting smooth functions have gradient strictly below one. They depend continuously in spatial $C^2$ on $h$ because the mollification scale is fixed and the unchanged family of germs is smooth. If needed, compose with a smooth lower truncation to a positive constant which is the identity on the range near the rim and has derivative between zero and one. Restrict to the actual fixed initial cap in Euclidean space. On the common seam the original cap and the extended initial ruled chart have the same complete two-jet in material coordinates; the composed scalar therefore has the true moving hard two-jet. The southern disk uses its own reflected material germ. Their compact rims are disjoint.

For the full initial value, choose the R1537 initial body with outward support at least $.196$; this is its actual constructed roll/smoothing body at $h_0$, including its fixed positive physical sleeves. On that **same** initial body set $a_0^*=\sqrt{|X_0|^2-r^2}$. The support bound gives $|da_0^*|_g<1$ uniformly and $a_0^*>0$. For a short initial time interval add to $a_0^*$ a fixed spatially cut off $b_h-b_{h_0}$ near each rim. Its $C^1$ norm tends to zero, and its material seam two-jet is exactly the difference of the prescribed jets. Sufficiently near $h_0$ this trial remains positive with gradient strictly below one. A time cutoff convexly interpolates it to the preceding all-time field on that interval, preserving the bound and jets. Use the true data on the entire hard annulus throughout. This construction only prescribes the jets at the original ruled edges; the open initial sleeves are part of the fixed material disks and need not carry their previously chosen moving scalar data. Strong spatial $C^2$ continuity follows on the compact glued surface. Finally set $\phi=(r^2+a^2)/2$. The identity
$$
2\phi-|d\phi|_g^2=r^2+a^2(1-|da|_g^2)
$$
gives a strict uniform positive margin by compactness. This is a positive branch for the global scalar boundary problem. The condition $\det_g(g-\operatorname{Hess}_g\phi)=K_g(2\phi-|d\phi|_g^2)$ remains a distinct equation. The 57-by-192 frozen spline/shoulder is a separate reference with sampled margins and supplies none of the global initial-support proof here.

The directed source is Git blob 07d054f039dcfc350e4e6dd6b3c35d4cf2ee9271 (5434 bytes). Original Actions run 48477884140 at trigger 2a7227c78f7ae5134e26aefadd519c5d9a4cc894, workflow ae4256fdc8f4694dc67528f5119e4744c94ee7a4, completed all five original words. Its compact return 2f29c2ffb81f40a1c8d505c28bda476bb90815db (7877 bytes) names every job, all original scalar output and the five native archive digests. The earlier floating screens and unsuccessful physical-Darboux budgets have independent identities in the accompanying ledger.
