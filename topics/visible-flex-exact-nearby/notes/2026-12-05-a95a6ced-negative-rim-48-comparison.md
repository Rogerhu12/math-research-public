# Whole negative rim versus the 48 prescribed material harmonics

This companion to the [all-slab verification](2026-12-05-a95a6ced-negative-jet-verification.md) describes the second independent endpoint computation. For its numerical conclusions one must concatenate every time slab, include the paired-transform ledger, and propagate the five R400 errors on the identical frozen R395 body.

Let \(b(\theta)=\sum_{k=1}^{48}b_{2k}\sin(2k\theta)\), with exactly the signed decimal rationals from the R399 integer checker. Write \(T_j=\sum(2k)^j|b_{2k}|\), \(j=0,1,2\), and \(a_*^2<1.323\). The target positive primitive of R399/R405 has derivative \(-a_*^2 b\). The true negative primitive has derivative \(-a_*^2 B\). On the final dyadic field write \(\bar B=\bar u/\bar v\), \(r\in[0,\pi]\) for the raw angle, \(\theta(r)=\int_0^r F\), and \(\theta_m(r)=\int_0^r F_M\). Then \(|\theta-\theta_m|\le \pi\,\delta F_0\). The bounds \(B_0,B_r,B_{rr}\) for the finite \(\bar B\) and its first two raw derivatives follow from the quotient formula and the strictly positive modulus of \(\bar v\) on the entire rim. The previous rim check supplies these, \(e_B=\|B-\bar B\|_\infty\), and \(e_{B,\theta}=\|B_\theta-\bar B_r/F\|_\infty\).

The C++ endpoint kernel uses \(N'=4N\) equidistant nodes and the already-verified long-double radix-two table. The nonconstant coefficient of \(\theta_m-r\) at positive mode \(k\) is \(F_{M,k}/(2ki)\). Include the mean correction \((F_{M,0}-1)r\). It evaluates \(\exp(2i(\theta_m-r))\) by its degree-28 Taylor polynomial, checking that the argument has modulus at most .75. The tail is less than \(e^{.75}(.75)^{29}/29!<6\cdot10^{-35}\). Multiply by the node root of unity and then take successive products through \(k=48\) to evaluate both \(b(\theta_m)\) and \(b'(\theta_m)\). The two reflected components, their first derivatives, the clock and its antiderivative use the full two-component FFT error. The Python wrapper charges \(81\epsilon_L(1+\log_2 N')^2\) times \(1+W_0(u)+W_1(u)+W_0(v)+W_1(v)+W_0(F)+W_1(F)\) to each transformed value and calls the resulting bound \(e\). The integral uses \(W_0((\theta_m-r)_{\rm periodic})\le W_0(F_M)/2\). Arithmetic in the mean term and rotation costs less than \(150\epsilon_L(1+\log_2N')+2\cdot10^{-18}\) per base evaluation, in addition to \(3e\) for the clock-angle argument. The 48 products accumulate at most 50 such costs, including the geometric series factor since each computed rotation is within \(10^{-12}\) of unit modulus. Decimal to binary64 conversion and the evaluation of the 48-term weighted sum cost less than \(3\cdot10^{-16}(1+T_0+T_1)\) in addition. For the quotients, use the standard two quotient differences with denominators \(v_{\min}-e,f_m-e\), which the wrapper checks. For the primitive sums, summing at most \(N'\) terms costs at most \(\pi(N'+20)\epsilon_L(B_0+T_0+1)(\|F_M\|_\infty+1)\), in addition to their uniform individual errors integrated over \(\pi\). The same wrapper takes the maximum of these separate errors and adds \(2\cdot 10^{-10}\) before its outgoing bounds.

Put \(f=.65,f_m=f-\delta F_0\), and let \(K_j\) enclose the \(j\)-th raw derivative norms of both clocks. The complete difference in mixed field is bounded by the nodal maximum of \(|\bar B-b(\theta_m)|\), the separate arithmetic allowance, and
\[
  e_B+T_1\pi\delta F_0+\tfrac{\pi}{2N'}(B_r+T_1K_0).
\]
For the signed difference of material derivatives enlarge each end of the nodal interval of \(\bar B_r/F_M-b'(\theta_m)\) by the arithmetic allowance and
\[
  e_{B,\theta}+B_r\delta F_0/(ff_m)+T_2\pi\delta F_0+
     \tfrac{\pi}{2N'}[B_{rr}/f+B_rK_1/f^2+T_2K_0].
\]
Here the mesh derivative is taken in the true clock for the first term after paying the nodal clock displacement. The other term can use either of the two clocks, which satisfy the same derivative envelopes. Multiplication by \(-a_*^2\) reverses the two ends. The code checks the sign crossing before using the single upper factor 1.323.

For the primitive use \(G_m=(\bar B-b(\theta_m))F_M\). Its absolute second derivative is at most
\[
 [B_{rr}+T_2K_0^2+T_1K_1]K_0+
 2[B_r+T_1K_0]K_1+(B_0+T_0)K_2 .
\]
The composite trapezoid approximation for every nodal prefix of length at most \(\pi\) thus has error \(\pi(\pi/N')^2\|G_m''\|_\infty/12\). Include one rectangle \((\pi/N')\|G_m\|_\infty\) at continuous extrema, a possible endpoint value correction \((\pi/(2N'))T_1\pi |F_{M,0}-1|K_0\), and the floating allowance. Each of these costs twice when taking the oscillation. The oscillation of the true primitive difference replacing \(G_m\) costs in addition at most
\[
 \pi[e_B K_0+\delta F_0(B_0+T_0)+T_1(\pi\delta F_0)K_0]
\]
by integration along the interval between an arbitrary pair of extrema. Multiply the result by \(a_*^2\). At the two symmetry axes \(r=0,\pi/2\), the corresponding true material angles are \(0,\pi/2\) because the true clock is even, \(\pi\)-periodic and normalized. The last two axis values of \(\bar v\) enclose the true positive-orientation circular curvature \(-1/v\) by the propagated unscaled \(v\) error and the outward evaluation allowance. This yields separate intervals at the two physical axes.

The executable pair is [the endpoint kernel](2026-12-05-a95a6ced-negative-rim-48-comparison.cpp) and [the continuous comparison](2026-12-05-a95a6ced-negative-rim-48-comparison.py).
