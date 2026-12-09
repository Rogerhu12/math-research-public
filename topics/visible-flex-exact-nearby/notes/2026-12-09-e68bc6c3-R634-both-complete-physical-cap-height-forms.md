# The two complete positive-wing forms on the first five physical turning heights

At the actual R607 lock let \(\Lambda_e\) denote the outward natural conormal on the turning circle of the whole positive wing. The operator is the R614/R615 type-fixed cap, with the actual \(\chi F/C\) correction and the measured R607 raw residual. Use \(e_0=1,\ e_j=\sqrt2\cos(3j\theta)\), with angular measure \(d\theta/(2\pi)\). The real symmetric matrix \(\{\langle e_i,\Lambda_e e_j\rangle:0\le i,j\le4\}\) has four positive and one negative eigenvalues on either wing. The least singular values exceed **.649291 south and .768770 north**. The constant-column diagonal satisfies
\[
 -1.095051<\langle1,\Lambda_S1\rangle<-.649291,\qquad
 -.978610<\langle1,\Lambda_N1\rangle<-.768770 .
\]
The four-dimensional restriction to \(e_1,\ldots,e_4\) exceeds \(1.562431I\) south and \(.770321I\) north. South \(\langle e_j,\Lambda_S1\rangle<0\) for \(j=2,3,4\). North \(\langle e_1,\Lambda_N1\rangle<0\). Other angular modes remain in the true boundary response. The opposite signs of the two increasing-\(\tau\) conormals enter at the later stage of wave matching.

## Admissible trials and the squared zero-trace remainder

Extend each original 208-element P4 meridian field \(H_i\) by the **true regular polar Dirichlet solution** of its complete outer-cut value. Across the short interval from the fixed interior face to the actual turning time, keep \(e_i\) constant in \(\tau\). These trials lie in the true trace class through the poles. The saved meridian fields use 64 angular orders, two linear endpoint functions and the three bubbles \((P_k-P_{k-2})/(2k-1),\ k=2,3,4\). Their adjacent traces agree exactly.

Let \(U_i\) be the true harmonic extension and \(a_e\) the actual signed form. The [Dirichlet coercivity theorem](../results/R614-complete-positive-cap-coercivity-at-the-explicit-rotation-lock.md) and weak stationarity give
\[
 \langle e_i,\Lambda_e e_j\rangle=a_e(H_i,H_j)-a_e(E_i,E_j),
 \quad E_i=H_i-U_i,\quad (a_e(E_i,E_j))\succeq0,\quad
 |a_e(E_i,E_j)|\le r_i r_j .
\]
The zero-turn energy bounds for these five directions are

| Wing | \(r_0\) | \(r_1\) | \(r_2\) | \(r_3\) | \(r_4\) |
|---|---:|---:|---:|---:|---:|
| South | .002931 | .000619 | .000457 | .000341 | .000283 |
| North | .001028 | .000444 | .000427 | .000479 | .000516 |

For a singleton input the reader takes the corresponding diagonal of the original signed and absolute-error Grams, retaining the original unadjusted model pressure. If \(P\) is its enclosed fixed-face endpoint norm, set \(d=P+.451(3j)\), \(d_t=3(771)P+3\,10^5(3j)+.451(3j)^2\). The true-turn pad costs
\[
 \sqrt{\Delta/.05}\,d+1.2\Delta\sqrt{\Delta/.05}\,
 [3\,10^5(3j)+3(3j)^2+10d_t+2\,10^4d+66+\zeta d].
\]
Here \(\Delta=4\,10^{-13},4\,10^{-12}\) and \(\zeta=1.276,3.043\) south/north. Add the true-wing change from the diagonal of the sum of its first three Gram slots, the root angular slot, the maximum weak residual on this one input, and both polar pieces including mean. Every singleton square root includes the original rounding and the reader's outward factor. The input and residual files appear below.

## Signed energy computation

Let \(D,S,G,V\) denote the stored native half-Fourier coefficients. Put \(d=|i-j|,\ s=i+j,\ b_0=1/\sqrt2,\ b_i=1\) otherwise. The meridian block of the [trial producer](r508_physical_material_integral/r623_north_material_turn_basis.py) is \(b_i b_j\) times
\[
 -(D_d+D_s)+X+X^* -9ij(G_d-G_s)-(V_d+V_s),
 \qquad X=3j(S_s+\operatorname{sgn}(j-i)S_d).
\]
The temporal factors are the two differentiated shapes in the first term, the differentiated left and ordinary right shape in \(X\), and the two ordinary shapes in the last two terms. With the five specified fields the highest required input coefficient in this bilinear evaluation is 126. On each P4 element the reader contracts its nine physical Legendre moments and its actual meridian width. The model polar contribution is \(\sum_j3a_ej\,c_{ij}c_{kj}\) on the two cut traces, \(a_S=.225620999,a_N=.143429934\). The full true cut difference costs \(.00015\) or \(.00012\) times the product of the actual cut \(H^{1/2}\) norms, including mean. The short true pad costs at most \(\Delta(3.3(3i)(3j)+66)\).

The four coefficient prices on each P4 element include the largest overlapping native header fees \(11h_l\), twice the physical tail and the actual geometry change. The discarded coefficient tails are below \(10^{-15}\) per channel by the original \(2(157,12.3,36.3,130)e^{-709(.07158)}/(1-e^{-.07158})\) bounds with a further factor two. The complete geometric estimate uses the same real-geometry formula as the [remote positive test](r508_physical_material_integral/r623_remote_positive_ports.py), with the complete-wing \(w\le2.4\) reserve in both radial curvature and potential prices from the southern weak-coefficient reader, the \(3w^2F/W^{5/2}\) potential and \(\chi F/C\). Multiply these four prices by \(T_iT_j,\ T_i A_j+A_iT_j,\ A_iA_j,\ Y_iY_j\) where \(T,A,Y\) are local space-time \(L^2\) norms of the meridian derivative, angular derivative and field. Exact Legendre orthogonality and physical Parseval give each norm directly.

For the stored binary moments write \(C_l\) for the maximum native sum of absolute coefficients of the four radial powers in channel \(l\), counting both nonzero angular signs. On a P4 element of length \(h\), the angular \(\ell^1\) error per Legendre order is below \(2\,10^{-8}h C_l\). The original eight Gauss nodes and weights, read as exact binary rationals, pass the reader's exact monomial moment checks through degree eleven with error \(<10^{-14}\). The monomial coefficient sum of each \(P_k,\ k\le8\), is below 1000. The two affine local variables on each native intersection satisfy \(|x_0|+|x_1|\le1\), so the same bound applies after composition and multiplication by a unit native monomial. Their binary local formulas use differences within each parent interval and have absolute coordinate error below \(2\,10^{-14}\). The polynomials have \(\|P_k'\|\le36\), and a unit cubic monomial has derivative at most three. On these arguments the floating recurrence for \(P_k\) admits \(E_{k+1}\le2.01E_k+1.01E_{k-1}+2\,10^{-14}\), giving \(<10^{-10}\) through degree eight. Accumulating four powers, eight nodes, and at most 5159 original intersections contributes less than \(10^{-10}h C_l\). These expenses fit inside the stated moment bound. Since \(\sum_{k=0}^8(2k+1)=81\), the product of two temporal shapes has absolute Legendre coefficient sum at most \(81h^{-1}\int|\mathrm{product}|\). Angular absolute convolution and Cauchy–Schwarz therefore permit the reader to add \(81(2\,10^{-8}) C_l\) to the physical coefficient price.

The signed matrix construction adds a separate \(10^{-8} C_l\) arithmetic term against the norm envelopes computed **before** cancellation of signed endpoint differences. Legendre products \(P_iP_j\) have nonnegative linearization coefficients summing to one. A degree-four temporal coefficient \(\ell^1\) envelope costs at most five times its normalized coefficient \(L^2\) norm, hence both factors cost at most 25. The direct and reflected angular convolution each cost the absolute native \(\ell^1\) envelope. The two field contractions of length at most 320, 208 element additions, nine moments and five shape coefficients have accumulated binary arithmetic factor less than \(3000(2^{-52})\) before these factors 25 and 4. This yields less than the applied arithmetic budget. An additional relative \(10^{-5}\) enlargement and absolute floor are included. The independently saved five-by-five *model* pressure and directly integrated trial form differ by at most \(6.86\,10^{-11}\) south and \(1.67\,10^{-11}\) north.

The four row bounds, after subtracting the three nonmean off-diagonal absolute bounds and the complete radii, are \(1.562431,3.313060,4.902951,8.013349\) south and \(.770321,1.424386,1.813911,2.197011\) north. Testing the true matrix on the mean bounds its bottom eigenvalue. Interlacing with the positive nonmean restriction gives the asserted least singular values.

## Full pressure centers and matching scope

The program also integrates, for each trial, the model conservative pressure on every order \(0,\ldots,771=63+708\). Test by a mode constant in \(\tau\) on the finite meridian and install its natural continuation at the distant cut. The model volume now has precisely the left-time mixed term \(X\), the angular and the potential terms. The outer boundary term is \(3a_e j\,c_j\). These are signed pressure centers. Converting them to true free-trace rows on propagated heights requires a residual price in the corresponding trace norm.

The computed inertia is that of each physical cap compression. In the [eight-group reduction](2026-12-09-e68bc6c3-R634-complete-eight-group-midpoint-exterior.md) both complete cap graphs have already been attached. The dimension remains **61970**, consisting of 61967 slow traces and three original controls. For a new physical subspace to be eliminated from that system, its two propagated cap states must be paired on the common section including the complementary Wronskian, with both exterior Schur arms and all original control and phase couplings retained. The true mean [Frobenius rows](2026-12-09-e68bc6c3-R634-both-original-mean-frobenius-rows.md) supply endpoint data in this construction.

## Reproduction from the original artifacts

Place the following ten ZIPs in one directory. Run the [reader](r508_physical_material_integral/r634_cap_trial_forms.py) with that input directory followed by an output directory; OpenBLAS may use one thread. It verifies the original signed bank archive, geometry archive, individual field and residual hashes, every moment hash referenced by the actual fields, complete temporal support and conforming traces. The two output NPZ files contain signed model pressures and the form and radius matrices. The JSON contains the full numeric table.

| Input | South | North |
|---|---|---|
| First three P4 batches, member 00 | south.zip / run 48284810513 / art 16274230874 | north.zip / run 48275196914 / art 16270050610 |
| Nine Legendre moments | smom.zip / same run / 16272817948 | nmom.zip / same run / 16269690664 |
| Original model error Gram 00 | s_nom.zip / run 48286208025 / 16274575745 | n_nom.zip / run 48278780640 / 16271575954 |
| Same-field change and true polar | s_weak.zip / 16274387284 | n_weak.zip / 16272491103 |
| Common 24 angular banks | banks.zip / run 48218474371 / 16244027785 | same |
| R614 physical change | r614.zip / 16175171032 | same |
