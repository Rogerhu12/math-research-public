# The full midpoint angular remainder and the true signed single-arm maps

Use the same R607 field, the same physical time convention, the same
65 angular midpoint coordinates, both canonical launches per coordinate
and the exact same trajectories as in the [signed midpoint
action](2026-12-09-e68bc6c3-R634-the-signed-physical-midpoint-action.md).
The material cutoff is \(K=32\). In particular \(P_K\) has the physical
mean. All statements about the middle projection refer to this fixed
projection; the final angular multipliers below have no Fourier cutoff.

## A one-dimensional norm on the true physical middle circle

At the common \(m\) put \(w_0=-D_c=(-C)W^{-3/2}\), \(a=1/w_0\),
\(T=G_c-S_c^2/D_c\) and \(d=1/(Qw_{\rm metric}W)\). The fixed-type
principal identity gives \(T=z_m^2d>0\). The part of the physical
energy needed here consists of \(\|\sqrt d\,y_\theta\|^2\) and
\(\|\sqrt a\,p/z_m\|^2\). Write \(Q_K=I-P_K\). In normalized
material measure, exactly
\[
 \langle Q_K y,Q_K p\rangle=-\langle y_\theta,
                        \partial_\theta^{-1}Q_Kp\rangle .
\]
The inverse derivative is the Fourier multiplier \(1/(3in)\) at
material order \(n\ne0\), and vanishes at zero. Both terms of the
omitted Wronskian therefore have one common two-slot operator bound
\[
  \kappa_K=z_m^2\left\|T^{-1/2}\partial_\theta^{-1}Q_K\sqrt{w_0}\right\| .
                                                               \tag{1}
\]
Indeed the skew-adjoint two-by-two matrix has off-diagonals \(B,-B^*\)
and has norm \(\|B\|\). No second triangle factor is required.

The [reader](r508_physical_material_integral/r634_whole_midpoint_weights_and_physical_arms.py)
encloses all three actual \(D_c,S_c,G_c\) at the exact decimal \(m\) using
the same complete 4119-cell geometry, native cubic, all omitted Fourier
orders and both true scalar/metric corrections as the signed midpoint
certificate. The typed angular correction is included. At the 65536 equally
spaced \(X=3\theta\) nodes, the nearest-cell radius is at most \(\pi/65536\).
Bound the angular derivative of the nominal cubic by its full Fourier
first absolute moment. The genuine uniform physical coefficient discrepancy
already holds throughout that cell. Combining the intervals gives real
enclosures of \(w_0\) and \(T=G_c+S_c^2/w_0\), using the square of the
distance of the \(S_c\) interval from zero for the lower endpoint.

For \(p=\sqrt{w_0}\), \(v=T^{-1/2}\), form real Laurent trial polynomials
of degrees \(d_p,d_v\) in \(\{8,16,32,64,96\}\). They are exact dyadic
coefficient arrays. The FFT is used to choose the coefficients.
Reconstruct them with the fixed-order butterfly, verify the difference
from every complete angular cell and pay their own first absolute
derivative moments over the same half-cell. This supplies uniform errors
\(\epsilon_v,\epsilon_p\) with no angular interpolation assumed for the
true field. Transferring to the polynomials costs at most
\[
 [\epsilon_v\|p\|_\infty+\|\widehat v\|_\infty\epsilon_p]/[3(K+1)].
                                                               \tag{2}
\]

For each row the finite convolution is evaluated with its sign:
\[
 c_{ij}=\sum_{|n|>32}{\widehat v_{i-n}\widehat p_{n-j}\over3n}.
\]
The irrelevant factor \(1/i\) is common. For \(|i|\le640\) sum
\(|c_{ij}|\) over the whole possible output range
\(i-d_p-d_v\le j\le i+d_p+d_v\). For \(|i|>640\), the full row sum costs
at most \(\|\widehat v\|_{\ell^1}\|\widehat p\|_{\ell^1}/
[3\max(33,641-d_v)]\). Evaluate the columns by exchanging the two
polynomials and using \(d_p\) in this last denominator. Thus even a
row or column at zero is included, and signed negative intermediate
orders appear in the sum with their own denominators. The Schur norm is
at most the square root of the full maximum row and column sums multiplied
together. The directed convolution allowance \(2\,10^{-11}\) times the
two absolute Laurent sums divided by \(3(33)\) covers fewer than 194
products in any entry and fewer than 386 absolute terms in its row. The
continuous-cell, positive-root and final multiplications are outward.
Use \(z_m<.3951\) in (1) only after adding (2). The minimum over the 25
complete bounds is valid.

## True single-arm maps without a middle cutoff error

Use the original named \(\sigma_I\) of the [material action](2026-12-09-e68bc6c3-R634-the-signed-physical-midpoint-action.md)
and the normalized material Fourier basis on both physical half-intervals.
The two matrices on half \(e\) have columns
\[
 {\cal A}_e e_j=\int_{I_e}\sigma(t)y_{(e_j,0)}(t)\,dt,\qquad
 {\cal B}_e e_j=\int_{I_e}\sigma(t)y_{(0,e_j)}(t)\,dt.
\]
They map their 65-dimensional **actual** initial coordinate space into
the whole physical angular \(L^2\). For either matrix the central
columns use the stored 257 physical coefficients in their own parity.
Their Fourier complements are priced in the true error.
With \(I_j(t)\) the outward cumulative three-slot canonical defect,
the \(j\)-th full column error is bounded by
\[
  b_e\sum_{I:\sigma_I>0}|I|\,I_j(\text{outward end of }I).
\]
The load is zero on the two true root pads. This estimate follows by
inward Wronskian duality with arbitrary unit physical angular data. In
particular the observation can have any parity or any angular Fourier
tail. The Hilbert--Schmidt sum of the selected column radii encloses their
whole joint operator error. There is no discarded Wronskian for this
single arm: the specified leg at \(m\) is exactly a retained canonical
coordinate. The formulas give the transpose measurements of a half-interval
material load at \(m\), with height and pressure paired in their true
positions.

The new program integrates each literal cubic by its four Bernstein
controls. It reports the original complex-free real \(0,\ldots,r\) cosine
and \(1,\ldots,r\) sine restrictions, \(r\in\{0,1,2,4,8,12,16,24,32\}\).
For the named inertia read it compares the symmetric part to an explicitly
computed orthogonal eigensystem, certifying the Gram and reconstruction
residuals first. If \(U^*U-I\) has norm \(d<1\), the distance to its
orthogonal polar factor is at most \(d/(1+\sqrt{1-d})\).
For a smallest singular value it instead certifies both orthogonal
factors and their rectangular reconstruction; if \(d_1,d_2<1\), then
\(\sigma_{\min}\) of the decomposition is at least
\(\sqrt{(1-d_1)(1-d_2)}\min s_i\). The full column uncertainty and the
true arithmetic residual are then subtracted. No SVD or eigensolver exit
code is used as a numerical proof.


## The full angular result and signed physical reads

Native cell 1667 contains the exact common latitude. On its whole angular
circle the verified lower bounds on \(-D_c\) and \(T\) are .3423718
and .0278066. The three original coefficient transfer errors are below
\(2.7980\,10^{-9},8.5483\,10^{-10},5.7958\,10^{-8}\), respectively.
The best certified pair has \(d_v=96,d_p=32\). Its complete row and column
sums are below .058951309 and .059739588, and the uniform contribution
to the unsquared Fourier factor is below .000028513. The joint
midpoint Wronskian factor is below **.009268311**.

| Ordered observation and source | Full omitted \(Q_{32}\) contribution | Including the two projected field errors |
|---|---:|---:|
| South from south | .104729376 | .127987065 |
| North from south | .066119373 | .083951754 |
| North from north | .010435877 | .013509240 |
| South from north | 0 | 0 |

The fourth row is the causal zero. The three others apply on the same
entire time-dependent piecewise constant physical input and output tests
specified in the previous receipt. The complete two-arm signed matrices
are unchanged. None of the six two-arm symmetric parts becomes definite
under this bound. The two **single** arms admit the following stricter
readings, since an exactly specified physical midpoint seed needs no
spatial truncation at the midpoint. The dimension counts the mean and
both real angular parities. Each entry is a strict lower bound for the
smallest singular value of the indicated actual finite measurement.

| Outer half and midpoint seed | \(j=0\) | \(|j|\le1\), dimension 3 | \(|j|\le2\), dimension 5 | \(|j|\le4\), dimension 9 |
|---|---:|---:|---:|---:|
| South, height | .13198597 | .08055976 | .00619988 | .00589782 |
| South, pressure | .10934652 | .06070782 | .02972541 | .00099475 |
| North, height | .04644546 | .03896317 | .02369683 | .00104879 |
| North, pressure | .03202320 | .02178561 | .01786022 | .00931299 |

For \(|j|\le8\) the two pressure measurements retain lower bounds
.00012137 south and .00026415 north. These are signed real matrices,
with increasing-\(\tau\) pressure on both halves. Their mean-to-mean
values lie in \((.1319860,.1327462),(-.1097336,-.1093465)\)
south and \((.0464454,.0468688),(.0320232,.0323374)\) north in
height/pressure order. The signed matrices and whole angular column
radii remain available for all 65 original material modes in each
of the two slots.

The largest measured single-cell residual increment in the highest
cosine packet occurs on \([5.231017141606271,5.23564092859212]\)
south and \([5.653993780110168,5.664433794038434]\) north. The last
16 out of 257 literal Fourier coefficients carry a relative state
norm below \(1.024\,10^{-6}\) and \(5.57\,10^{-12}\) respectively in
those packets, even at the worst recorded endpoint for this separate
diagnostic. These center diagnostics do not estimate a true Fourier
tail. The preceding operator estimates already include all Fourier
components and both end pads by the certified weak residual.

## Reproduction

The reader `r508_physical_material_integral/r634_whole_midpoint_weights_and_physical_arms.py`
was committed at `26a96bca71735caa489eb158c60e4d9caaf54b1c`
(blob `2df3d15d31d81a477ba9c167175c6d7d3a406557`). The workflow
`.github/workflows/exact-nearby-e68-r634-physical-transport-arms.yml`
was committed at `025d44d35ea36edf1f331a688387b16d0fba7be0`.
Run `48372981785`, job `148549978540`, succeeded. Its actual
`git pull --rebase` read at 2026-12-09 18:22:24.819959 UTC was
`025d44d35ea36edf1f331a688387b16d0fba7be0`. Both README blobs were
`b9484a599d60e395cafa7258690df32bca330fc2` and
`7e2b93d66ee7dc61b0962cd6f2545dceb01daf12`. The complete prices
and four signed archives are in artifact `16317979954`, archive
SHA256 `490df7d0b9b96dcedfafc36961b5e6bdc999e55637dc9d99487e9cce9d69c06d`.

| New physical single-arm archive | SHA256 |
|---|---|
| `single-north-0.npz` | `baadbd1773cf2e04a2f98efd6e610a6cd4046797d174a4ce071424e87bae5cce` |
| `single-north-1.npz` | `bd2f2ff94fea3e17b9d9251cf67acccafae1da78e7780d7ea138df6664752a58` |
| `single-south-0.npz` | `35fc358686794ba47e08f2a0918b354b936f14f4ef24eea74ba0622e19f99c34` |
| `single-south-1.npz` | `89c975604dbeafd9f245f9866853e3f3c377079faf0cd3e6927b82f33dd13205` |

The remaining 61970-dimensional physical matching matrix includes its original
root-normalized free columns, the two cap graphs and three physical parameter
coordinates. Applying this particular material observation to the new seed
columns does not replace those exterior maps.
