# R4043. Certifying the carrier for a material wave on 36

On the full shoulder of the R3524 initial surface and arc 36, before adding the wave or material shift, the carrier meets
$$
 s_{\min}(dY)>.205,\quad |dY|<3,\quad |D^2Y|<8,\quad
 \operatorname{Lip}D^2Y<10^4,\quad |dN|<10.
$$
This verifies the carrier hypotheses for R3995 on this whole arc, including both endpoints. It gives no price for the wave itself.

Use R3719 at time zero and on 36 before the physical displacement. The initial shoulder stretch is at least $.22$ as in R3522 and R3530. The R3719 Gram bound gives $.2199$ also on 36. The R3524 physical displacement changes the differential in norm by less than $7\cdot10^{-7}$. Since the curvature cap for the resulting surface is $3.0238$ by R3524, the last estimate follows from the second.

For the middle three bounds, [compute](https://github.com/Rogerhu12/math-research-public/actions/runs/49223695131) the masses of the six Cartesian tangent entries and their derivatives in the order
$$
 1,\ \partial_x,\ \partial_q,\ \partial_x^2,\ \partial_x\partial_q,\ \partial_q^2 .
$$
Sum absolute coefficients within each entry and take the Euclidean norm over entries. Use local powers on each unit radial cell for the native and correcting terms and global Chebyshev coefficients on the full radial interval for the spectral terms. For angular derivatives use the corresponding integer frequencies. The union has 1234 radial strips. The reported upper bounds before enlargement are

| Layer | $1$ | $x$ | $q$ | $xx$ | $xq$ | $qq$ |
|---|---:|---:|---:|---:|---:|---:|
| Native | $2.356$ | $2.821$ | $4.091$ | $137$ | $14.69$ | $15.20$ |
| Spectral | $.01305$ | $.165$ | $.147$ | $12.65$ | $1.932$ | $2.234$ |
| Correcting | $.00243$ | $.165$ | $.082$ | $212$ | $6.77$ | $3.34$ |

For native fields take the maximum over 27 inputs. Rational Bernstein weights are positive and normalized. For the other two layers take maxima over zero and $385$ cosine clocks. For corrections, use the sum of the individual masses weighted by the absolute cardinal coefficients, separating the individual pieces within each of the first three fields. Include both short and high interpolants with the endpoints as in R3719. Use R2558 to extend each bound to continuous time, with factors $1.117,1.009$ for the spectral and correcting layers respectively. The spectral time law is the sum of the two rational cardinal families of R2570 and R2618. Both denominators are positive, each with maximum/minimum at most $1.000001$. After clearing their product the degree is at most $16+96=112$, and
$$
 (1.000001)^2\sec(112\pi/768)<1.117.
$$
The correcting layer is polynomial of degree at most $32$. Each mass to be bounded is a convex positively homogeneous function of the coefficient vector, so the estimate applies to every linear functional in its polar after clearing the positive denominators.

As in R3530, the ball conversions have error at most $2^{-52}|a|+2^{-142}$ per stored coefficient $a$. The spectral individual and combined masses per entry are below $1.75,.03$. Apply the long-double clock contraction first. Each Chebyshev differentiation costs at most $2(119)^2/3.2$ on coefficient sums. The recurrence propagates absolute input errors with this same norm bound since the contributions from each Chebyshev mode to lower modes are nonnegative. For derivatives up to order two allow
$$
 3\,(2(119)^2/3.2)^2 2^{-53}(12\cdot1.75+10^5\cdot.03)<.0001
$$
in tensor norm, using $12$ for conversions, rounded products, and fewer than $230$ long-double operations per sum, then $10^5$ for both recurrences and absolute mass sums. The same bound with the multiplier to power zero or one covers the corresponding lower orders. The additive floors on this layer cost less than $10^{-20}$ using the spectral clock sum $21$ of R3459.

In native and correcting coefficients differentiation only scales and reindexes. A relative enlargement $10^{-9}$ absorbs the sums, norms, weights and inverse cell widths, since each accumulation per entry has fewer than $10^5$ operations and there is no cancellation after export. For the floors take the **smallest** union width $>2.4\cdot10^{-20}$, including nearly coincident subdivisions. Each correcting input uses at most seven pieces, absolute clock sums are below $49$, and there are at most $184$ angular slots with radial powers zero to five per entry. For two radial differentiations allow the additional
$$
 \sqrt6\,(1+7\cdot49)\,184\cdot40\,
 \frac{2^{-142}}{(2.4\cdot10^{-20})^2}<2100
$$
before extension, since $\sum_{i=0}^5 i(i-1)=40$. Other columns need less than $10^{-10}$ extra, even with one inverse width and the angular multiplier $183$. Combining the six columns after extension gives below $2.38,5.5,3000$ for the first three spatial orders, using the Euclidean sum of columns two and three, then of four through six with column five counted twice in the squared sum.

Finally the displacement of R3524 has degree at most six in each variable on each physical rectangle. The two mesh widths exceed $.00399,.0218$. By R3524 its Hessian columns have norms below $.000431,.000057,.0000171$. Markov's inequality on the radial interval for the first two and the angular interval for the last two gives third derivative norms below $3.46,.715,.131,.0252$ in order, using degrees $4,5,5,4$. This adds less than $4$ to the third derivative bound. The piecewise bounds imply global Lipschitz control by continuity of the Hessian and integration along each straight segment, including across reflected cells.

SHA-256 of the carrier mass report

    0ef8a1b8866909d4542ea74df7f44ccb4e09a7b14845bbf0624f4c7bfc2a0a8a
