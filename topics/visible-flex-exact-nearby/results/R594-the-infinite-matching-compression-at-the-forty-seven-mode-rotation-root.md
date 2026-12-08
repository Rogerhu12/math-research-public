# The infinite matching compression at the forty-seven-mode rotation root

Use the one physical field of [R590](../notes/2026-12-08-e68bc6c3-R590-full-angular-crossing.md), its R591 phase \(b\in(.69252788056,.70718570481)\), its [R592 labels](R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md), and its [complete R593 southern and northern caps](R593-complete-physical-caps-at-the-forty-seven-mode-root.md). Put \(\alpha=(-1114+3\sqrt3)/1693\). For \(j\ne0\) set \(d(j)=|j|\operatorname{dist}(|j|\alpha+b/|j|,\mathbb Z+\tfrac12)\). Retain the ordinary modes \(|j|\ge L,\ d(j)>T\) and the exceptional modes \(|j|\ge H,\ d(j)\le T\). The complementary slow and fast traces are kept as independent finite border variables before eliminating any cap block. The compression of the full normalized R518 matching row on the retained modes is invertible with the bounds below. Both signs, the physical northern adjoint and all interior intermediate angular orders are included.

| \(L\) | \(H\) | \(T\) | Upper bound on the inverse norm | Additional absolute frequencies in the border above \(L-1\) |
|---:|---:|---:|---:|---:|
| \(2^{30}\) | \(2^{42}\) | 4 | 3.919066 | 68 |
| \(2^{30}\) | \(2^{42}\) | 8 | 2.588386 | 141 |
| \(2^{30}\) | \(2^{42}\) | 16 | 2.256314 | 269 |
| \(2^{30}\) | \(2^{46}\) | 8 | 2.341650 | 184 |

The first \(L\) nonnegative magnitudes, including the constant, also belong to the border. For example the second row leaves 1,073,741,965 absolute angular frequencies. A single lower cutoff \(L=H=2^{34}\) already gives an inverse norm below 20.805. These are starting bounds. The material Galerkin equations at orders \(0,\ldots,46\) test entire meridional functions. Their inverse needs an explicit conversion and the full remaining Schur feedback to solve this finite border.

## Ordinary and exceptional rows

Use the [actual curved-graph wave](../notes/2026-12-08-e68bc6c3-R590-complete-negative-wave.md), its [different-foot and waveform estimate](../notes/2026-12-08-e68bc6c3-R590-first-wave-variation.md) \(F(J)\), [signed same-foot estimate](../notes/2026-12-08-e68bc6c3-R590-real-first-direction.md) \(B<6.593767,\ s<8.408215\), and all-order remainder \(R(J)\). The R593 endpoint cap form sums \(e_J\) for \(J=2^{30},2^{32},2^{42},2^{46}\) are less than .278131804, .174836808, .017336910, .006880150. In the R518 double-halfweighted row the pure reference variation on the two graphs costs \(2e_L/\sqrt3\) on a general square, and \((1/\sqrt3+\pi(T+.708)/H)e_H\) on the exceptional square. The full two-port wave variation has norm below \(V=12000\) on these compressions. Indeed its first term costs \((2.312\sqrt3/3)1.21583^2(2107)\), and all later orders add at most \(3R(L)\). In the cap products telescope the full wave, using the ordinary input graph and the actual adjoint test graph. Both linear products and the quadratic product together cost at most
\[
 p=.817e_LV/L+e_L^2(1+V/L)/L .
\]
These identities are the [complete cap expansion and fractional row rearrangement](R584-an-effective-mixed-frequency-inverse-at-the-twenty-five-mode-rotation-root.md) with the present physical entries. Define
\[
 c_O=F(L)+R(L)+2e_L/\sqrt3+p,\qquad
 c_E=F(H)+R(L)+(1/\sqrt3+\pi(T+.708)/H)e_H+p .
\]
The ordinary phase factorization of the actual single-leg mean and the associated fractional correction cost no more than
\[
 x={2s c_O+(s+\beta)B+2s\beta\over L-s}
     +{2\beta^3\over3L^2}+1.1\,10^{-9},\qquad \beta=2.23 .
\]
Here \(\beta>\pi b\); the last summand includes the integral signed Fourier tails of radius \(K=870000\) on both Hardy signs. Each full repeated-wave norm uses the R518 row factor \(2/3\).

The ordinary diagonal is bounded below by \(d_0=2L(t-t^3/6)\) with \(t=\pi T/L\). The exact R591 exceptional diagonal is bounded below by .5714555. For \(1\le |k|\le K\), the verified minimum of \(\|k\alpha\|\) exceeds \(m=.00000025059780\). Since \(2(T+.708)/H<m\), no two exceptional magnitudes differ by a nonzero \(k\) from this head. Opposite Hardy signs cost at least the sum of their magnitudes. Any ordinary output reached by the nonconstant head from this exceptional input, or vice versa, has diagonal modulus at least
\[
 d_*=4\big[(H-K)(m-(T+.708)/H)-.708\big].
\]
This follows by applying the triangle inequality to the unshifted fractional rotation, then restoring the \(b/j\) term and using \(2\sin(\pi v)\ge4v\), \(0\le v\le\tfrac12\). Thus dividing the ordinary block on both sides by the square root of its absolute diagonal leaves its perturbation at most \(u=(B+c_O+x)/d_0\), and either oriented mixed block at most \(v=B/\sqrt{d_*}+(c_O+x)/\sqrt{d_0}\). Its inverse costs at most \(1/(1-u)\) in this normalization. After eliminating this entire ordinary block, the exceptional margin is at least
\[
 m_E=.5714555-c_E-x-v^2/(1-u).
\]
The two triangular reconstruction factors give the full inverse bound
\[
 {1\over d_0(1-u)}+
 { (1+v/[\sqrt{d_0}(1-u)])^2\over m_E}.
\]
All four rows have positive \(m_E\). The directed values for the margins exceed .31555431, .42311255, .46247815 and .46779602.

## Counting the finite complement

The [Q160 source](../notes/2026-12-08-e68bc6c3-R594-complete-matching.mjs) computes the bounds and counts on the entire R591 \(b\)-interval. For each dyadic \([M,2M)\) use a reduced convergent \(p/q\) to \(a=1+\alpha\) with \(q\le M\). Any candidate has an odd integer \(k\) for which \(|j(ja-k/2)+b|\le T\). Its integer \(r=2pj-qk\) is bounded by \(2q(T+.708)/M+4M|qa-p|\). The parity and residue \(pj=(q+r)/2\bmod q\) enumerate all candidates. The last directed test uses the exact quadratic interval for \(a\) and the full phase interval. This count keeps the complete finite feedback open. The original nonlinear problem also requires an inverse or degree argument whose image contains the actual remaining source and preserves the required gauges and grip geometry.


## Five ordinary groups and 36,657 retained magnitudes

At this same physical solution the full two-ended matching compression has inverse norm **below 4.979874**, leaving **36,657 nonnegative angular magnitudes** for the finite problem. The border includes all 20,480 magnitudes below the first ordinary cut and at most 16,177 further magnitudes. This count includes zero. It applies to the R501 type-fixed differential in the R518 normalization, using the [complete physical cap graphs on both ends](R593-complete-physical-caps-at-the-forty-seven-mode-root.md). Independent boundary data and the feedback through the eliminated space remain in the finite Schur problem.

| Ordinary group | Cuts | Thresholds \(T\) for \(d(j)\) |
|---|---|---|
| 1 | 20480, 24576 | 5258, 3421 |
| 2 | 32768, 65536 | 1081, 1079 |
| 3 | 131072, 262144, 524288 | 777, 777, 777 |
| 4 | 1048576, 2097152 | 1552, 800 |
| 5 | 8388608, 67108864, 536870912 | 88, 60, 60 |

The last ordinary band continues to infinity. The complementary exceptional set with \(d(j)\le60\) is included from \(H=2^{42}\). Apply the algebra of the [weighted comparison for oriented matching rectangles](../notes/2026-12-07-e68bc6c3-R580-layered-comparison.md) to the following **R590 inputs**. For general cut pairs \(a,b\) use the complete repeated cost \(R(a,b)\) supplied by the [centered contour, free edge and unrestricted interior Green operator](../notes/2026-12-08-e68bc6c3-R590-centered-wave.md). The true R593 cap sums at \(16384,24576,32768,49152,65536,131072,2^{20},2^{23},2^{26}\) are less than \(411.159127,176.190587,85.416513,29.334650,21.016389,11.306165,3.199739,1.485495,.711693\). Their two-way R593 cap sums against \(H\) are less than \(1.755490,1.234960,.936996,.630958,.545192,.412578,.226082,.157297,.110290\). Between listed cutoffs use a smaller certified cutoff, with the same input and test coordinate. At the exceptional square use \(e_H<.017336910\).

For a bounded group with upper endpoint \(U\) and an opposite group with lower endpoint \(A\), declare the pair separated only when \(.0014683 A-.004085 U>600\). The actual R590 complete remote two-port bound of [the central wave](../notes/2026-12-08-e68bc6c3-R590-complete-negative-wave.md) has entry prefactor \(e^{230}(1+j)^3(1+k)^3\). At these endpoints the full two geometric sums including those powers and both signs cost less than \(e^{500}\); the infinite tail on the higher side is summed against \(e^{-.0014683(j-A)}\). The complete first insertion separately obeys the centered exponent with \(\min(.70635A-1.29365U,.932A-1.068U)\) and spatial ordinate .0028746. Thus the complete remote wave, and its repeated part after subtraction of the free and first terms, each cost below \(10^{-10}\) on a separated pair. The free diagonal is disjoint there. The checker charges \(10^{-8}\) on every pair for these terms and Fourier tails. On all other pairs the two-component wave variation costs \(12000+3R(a,b)\).

For the remaining first term on an ordinary square use the smaller of 2106 and the signed first-variation bound at its lower cut, with same-foot Hankel allowance 32 when \(2a\le870000\), \(10^{-9}\) otherwise. The crude 2106 bounds the absolute first insertion and its subtractions by \((2/3)1.000001^2(1.21582)^2(2107)+2(s+\beta)+B\). Three disjoint unions of ordinary groups start at \(20480,2^{20},2^{23}\). Each union pays its first square **once** in the real form, weighted by the individual group norms. Cross-union blocks retain both orientations. If the higher side starts at \(A\ge2^{21}\), split the opposite side at \(A/4\); below that split the separation just proved applies and the directional terms cost at most 32. Above it use the signed first estimate at \(A/4\) or the smaller directly available estimate. For exceptional-to-ordinary use the split at \(H/8\). Below \(H/8\) even the subtracted directional Fourier head vanishes by its support and its remaining tail costs \(<10^{-12}\). Above \(H/8\), \(F(2^{39})<.124051\) gives a total first remainder \(<.124052\). On the exceptional square use .061722. The signed mean-zero head has norm \(B\) in the whole ordinary space. Its direct exceptional square vanishes and its mixed norm after ordinary normalization costs at most \(B/\sqrt{d_*}\).

Let \(e_{ip}\) be the appropriate two-way cap bound and \(V_{pj}\) the complete oriented two-port bound above. On each pair sum the two cap-wave products \(.409(e_{ip}V_{pj}+V_{ip}e_{pj})/J_p\), the diagonal reference product \(e_{ip}e_{pj}/J_p\) and the full \(e_{ip}V_{pq}e_{qj}/(J_pJ_q)\) over the **five whole ordinary groups and the exceptional group**. The leading cap term costs \(1.155e_{ij}\), or \(.578e_{HH}\) on the exceptional square. Apply the fractional correction as an oriented column sum, retaining the two single-leg terms as above. Within each group use positive differences of successive weights \(w_a=d_a^{-1/2}\), where \(d_a\) is the running minimum of \(\lfloor6.28318T_a(1-(3.14160T_a/a)^2/6)\rfloor\). This expands the full ordinary normalization into nested projections and diagonal contractions. Only the exterior slots have been cut; the underlying Green and cap bounds retain all intermediate orders.

Subtract the symmetric real-form majorants from the normalized ordinary identity to obtain the comparison matrix \(M\). Its five directed pivots exceed .72137940, .51321246, .46845138, .53156294 and .14852546. In the finite positive form \(M^{-1}\) let \(l,r\) be the ordinary norms of the two oriented exceptional couplings and \(p\) the five maximum ordinary weights. The exceptional feedback is at most \(\sqrt{(l^TM^{-1}l)(r^TM^{-1}r)}\); after subtracting all errors the exceptional margin exceeds **.26252399**. Writing \(o=p^TM^{-1}p\), the complete reconstruction costs \(o+(1+\sqrt{o\,l^TM^{-1}l})(1+\sqrt{o\,r^TM^{-1}r})/\mathrm{margin}\). The [Q160 comparison and exact interval sieve](../notes/2026-12-08-e68bc6c3-R594-layered-comparison.mjs) give the numbers above on the whole R591 phase interval. The complete material residual bound \(1.800\,10^{-11}\) and the nonlinear image radius have different norms; the former alone does not settle the finite or nonlinear problem.


The [material-to-optical volume and two-trace estimates](../notes/2026-12-08-e68bc6c3-R594-material-optical-bridge.md) give a same-field interface with the material Galerkin tests. For example, a unit high optical wave at either end with \(|j|\ge262144\) has physical \(H^1\) projection on the **whole negative band** at \(|k|\le354\) below \(1.86\,10^{-37}\), including both turning layers. At the first retained ordinary cut \(J=20480\), the two physical root trace orientations against \(K=354\) cost less than \(2.75\,10^{-21}\) and \(5.23\,10^{-28}\) in the stated trace-pair norms. Adjacent frequencies and the two positive-body contributions still enter the finite Schur map.


Using the complete .07 angular field strip and the signed R592 characteristic densities, the same [whole negative-volume bridge](../notes/2026-12-08-e68bc6c3-R594-material-optical-bridge.md) reaches the actual first ordinary cutoff. At \(J=20480\) the full incident wave in the \(H^1\) material projection \(K=46\) costs below \(3.00\,10^{-6}\), and its transpose acts on any weak radial forcing in these angular modes. At \(J=24576,K=354\) the corresponding fee is below \(2.13\,10^{-9}\). At \(J=65536,K=4119\) it is below \(2.70\,10^{-10}\). All three physical norm slots and both root layers are included.
