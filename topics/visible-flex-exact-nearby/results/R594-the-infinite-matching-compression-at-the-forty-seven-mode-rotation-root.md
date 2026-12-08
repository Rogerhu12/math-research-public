# The infinite matching compression at the forty-seven-mode rotation root

Use the one physical field of [R590](../notes/2026-12-08-e68bc6c3-R590-full-angular-crossing.md), its R591 phase \(b\in(.69252788056,.70718570481)\), its [R592 labels](R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md), and its complete R593 southern and northern caps. Put \(\alpha=(-1114+3\sqrt3)/1693\). For \(j\ne0\) set \(d(j)=|j|\operatorname{dist}(|j|\alpha+b/|j|,\mathbb Z+\tfrac12)\). Retain the ordinary modes \(|j|\ge L,\ d(j)>T\) and the exceptional modes \(|j|\ge H,\ d(j)\le T\). The complementary slow and fast traces are kept as independent finite border variables before eliminating any cap block. The compression of the full normalized R518 matching row on the retained modes is invertible with the bounds below. Both signs, the physical northern adjoint and all interior intermediate angular orders are included.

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
