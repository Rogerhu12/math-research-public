# Complete physical cap graphs between separated angular bands

At the original R607 field, the complete southern and northern physical cap graphs have exponentially small interaction between separated optical Fourier bands. The estimate below retains the genuine full positive wings, both polar maps, all intermediate angular orders, and the actual constant channel. It applies in both directions and does not require symmetry of the raw cap graph.

Let \(E_e\), \(e=S,N\), be the exact normalized physical graph in [R530, equation (17)](../results/R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md):
\[
 C_e=I+E_e
   =R_*^{-1/2}R_{{\rm phys},e}R_*^{-1/2}.
\]
Put \(D_j=\max(1,|j|)\). For integers \(0\le m\le M<J\), \(J\ge667\), write
\[
 P_J=\mathbf1_{\{|j|\ge J\}},\qquad
 B_{m,M}=\mathbf1_{\{m\le|j|\le M\}} .
\]
Both angular signs are present in each projection. Define the real numbers \(r_j,c_{e,j}\) and \(C_e(J,m)\) below. Then
\[
 \boxed{\quad
 \max\{\|P_JD^{1/2}E_eD^{1/2}B_{m,M}\|,
        \|B_{m,M}D^{1/2}E_eD^{1/2}P_J\|\}
 \le
 \sqrt{2J\max(1,M)}\,C_e(J,m)
            e^{-.00075(J-M)} .\quad}                    \tag{1}
\]
The second norm is an independently valid reverse read, not an assumption that the raw cap map is symmetric. The same estimate holds after restricting either external projection to any subset. No projection is introduced in the positive Dirichlet solve.

Here are selected strict outward evaluations of (1).

| \(J\) | Input magnitudes \([m,M]\) | South | North |
|---:|:---|---:|---:|
| 68000 | [0,1023] | \(1.337\,10^{-13}\) | \(5.293\,10^{-13}\) |
| 68000 | [1024,16383] | \(2.582\,10^{-9}\) | \(1.203\,10^{-8}\) |
| 68000 | [16384,24575] | .000001157 | .000006075 |
| 68000 | [24576,32767] | .000617259 | .003256976 |
| 68000 | [32768,40959] | .320208 | 1.693605 |
| 71000 | [32768,40959] | .03447349 | .18237418 |
| 71000 | [40960,49151] | 17.54848 | 92.97868 |

These are bounds on the fully sandwiched graph error in the units of the actual matching equation. In particular the zero-containing first row is not a bound for a modified cap whose mean has been removed.

## 1. The complete translated physical Dirichlet form

Use the existing [same-label translated-cap proof](2026-12-08-e68bc6c3-R619-four-derivatives-on-the-physical-source.md). Both optical arguments are translated by a common signed ordinate of modulus at most .00075. The corresponding physical label shift is \(s=.000250\). The far side of the .005999 collar remains fixed, with the actual whole positive wing and regular polar graph. The existing zero-turn coercivity and full Dirichlet solve supply a bounded complex bilinear form on incident and test lifts. Its price is \({\rm MU}_e\). The canonical multiplier and its angular derivative are bounded by \(m_e,d_e\).

These quantities are obtained from the original [four-head conjugacy and positive-port source](2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.mjs), with only its collar translation set to .000250, exactly as in the preceding translated-cap proof. The original physical boxes, drift, potential, contour Jacobians and full polar energy remain in that calculation.

| Quantity, outward upper | South | North |
|---|---:|---:|
| \({\rm MU}_e\) | 397.983782 | 1033.077519 |
| \(m_e\) | 1.390923 | 1.729800 |
| \(d_e\) | 2030.480387 | 1216.673645 |
| \(k_{t,e}\), exact installed upper | 25 | 60 |
| Collar length \(l_*\), exact | .005999 | .005999 |

The source uses the unrounded directed values. Its complex Dirichlet estimate is an estimate for arbitrary finite superpositions of boundary data, with unrestricted actual Poisson solutions. The argument is not a mode-by-mode replacement of those solutions. The earlier high-frequency restriction was used for the trace-lift estimate, not for this zero-turn inverse. We now supply those lifts on every angular order, including zero.

## 2. The original reference normalization at every order

The exact reference from R530 is
\[
 R_*(n)=\omega^{2/3}r_c
      \frac{\Gamma(\mu+5/6)}{\Gamma(\mu+1/6)},
 \qquad \mu=|n|/\omega,\qquad
 r_c=(3/2)^{2/3}r_A .
\]
At the actual lock \(3<\omega<6\). The independently enclosed universal Airy slope satisfies
\(r_A>.72901113294712\), by [the directed Airy-slope calculation](2026-12-07-e68bc6c3-R556-raw-radial-airy.md). The [complete trace proof](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) gives the log-convexity bound
\[
 \frac{\Gamma(\mu+5/6)}{\Gamma(\mu+1/6)}
 \ge \frac{\mu+1/6}{(\mu+5/6)^{1/3}}.                    \tag{2}
\]
For every \(\mu>0\),
\[
 125(\mu+1/6)^3-108\mu^2(\mu+5/6)
 =(\mu-5/6)^2(17\mu+5/6)\ge0.
\]
Thus
\[
 R_*(n)\ge r_c(108/125)^{1/3}|n|^{2/3},
 \qquad R_*(n)^{-1/2}<1.05|n|^{-1/3}\quad(n\ne0).         \tag{3}
\]
This verifies the normalization uniformly, without imposing the former \(n\ge510000\) restriction. The exact upper calculation before rounding is less than 1.048375532.

At zero, (2) and \(\omega>3\) give
\[
 R_*(0)\ge
 3^{2/3}r_c\,\frac{1/6}{(5/6)^{1/3}},
 \qquad R_*(0)^{-1/2}<1.69.                              \tag{4}
\]
The last unrounded upper is below 1.685676243. This is the original positive constant-channel definition of \(R_*\), not a regularized \(|n|\) substitution.

For the normalized optical magnitude \(j\), put \(n=3j\) and
\[
 r_j=
 \begin{cases}1.69,&j=0,\\1.05(3j)^{-1/3},&j\ge1.\end{cases}
\]
Equations (3)–(4) justify this bound for the exact physical reference trace.

## 3. Actual lifts and their monotonic band bounds

For each side take
\[
 l_{e,j}=
 \begin{cases}
 l_*,&j=0,\\
 \min\{l_*,(6/[k_{t,e}(3j)^2])^{1/3}\},&j\ge1,
 \end{cases}
\]
and the linear tent \(1-t/l_{e,j}\) on \(0\le t\le l_{e,j}\), zero thereafter. Its boundary height is the original reference-normalized height. It belongs to the complete weak Dirichlet energy space and leaves the original distant polar boundary untouched.

Before multiplying by the displaced canonical height factor, Fourier orthogonality gives
\[
 \int |\partial_t u|^2=\frac1l,\qquad
 \int|u|^2=\frac l3,\qquad
 \int k_{t,e}t\,|\partial_\theta u|^2
      \le\frac{k_{t,e}n^2l^2}{12}.
\]
The derivative of the canonical multiplier costs its full \(d_e\), using
\(\int_0^l t(1-t/l)^2dt=l^2/12\).
Consequently an upper lift norm for a unit reference-normalized coefficient is
\[
 c_{e,j}
 =
 r_j\left[
 m_e\sqrt{\frac1{l_{e,j}}+\frac{l_{e,j}}3+
                    \frac{k_{t,e}(3j)^2l_{e,j}^2}{12}}
 +d_e l_{e,j}\sqrt{\frac{k_{t,e}}{12}}\right].             \tag{5}
\]
The full complex density and form comparison are already included in \({\rm MU}_e\). Formula (5) is the same two-component lift estimate used in the original translated-cap proof, with the optimal length clipped only when necessary.

For \(j\ge1\), both \(r_j\) and \(c_{e,j}\) decrease. Here is a direct check for the only nontrivial clipped case. Apart from a positive constant, the square of the first summand at fixed \(l_*\) is
\[
 (1/l_*+l_*/3)n^{-2/3}
          +(k_{t,e}l_*^2/12)n^{4/3}.
\]
Its derivative has the sign of
\[
 (k_{t,e}l_*^2/6)n^2-(1/l_*+l_*/3)<0
\]
while \(n^2\le6/(k_{t,e}l_*^3)\). The second summand decreases as \(n^{-1/3}\). In the optimal-length range the first square is a constant plus a decreasing \(n^{-4/3}\) term, and the second summand decreases as \(n^{-1}\). The expressions agree at the change of length.

For a band beginning at \(m\), define
\[
 c_e^{\rm low}(m)=
 \begin{cases}
 \max(c_{e,0},c_{e,1}),&m=0,\\
 c_{e,m},&m\ge1 .
 \end{cases}
\]
Its lift norm is bounded by this value for every superposition in that band. For completeness, at zero the two individual summands in (5) each dominate the corresponding summand at \(j=1\). Indeed \(l_{e,0}=l_{e,1}=.005999\), \(r_1<.729<1.69=r_0\), \(1/l_*>166\), and the extra angular term at \(j=1\) is less than \(.002\) for either \(k_{t,e}\le60\). Thus \(.729^2(A+.002)<1.69^2A\) for \(A=1/l_*+l_*/3\); the second summand is compared directly. Together with their separate monotonicity for \(j\ge1\), this places the maximum of both component norms at the same lower order. Orthogonality before multiplication and then the triangle inequality therefore give (5) for arbitrary superpositions, including a mixture of mean and nonmean input. No interchange of a supremum with a sum of two unrelated maxima is used. We also use \(r_m\), which bounds all reference factors in the band, including at \(m=0\).

## 4. The exact off-diagonal cap form on the translated contour

Interchange the incident and test lifts in the same complete Dirichlet bilinear bound. In either direction, their norms cost
\({\rm MU}_e c_{e,J}c_e^{\rm low}(m)\).
The full R530 conormal shift contributes
\[
 2(1.8)(10000)m_e^2 r_Jr_m=36000m_e^2r_Jr_m.
\]
This is the same actual shift and the same two canonical multipliers as in the previous high-frequency translated-cap calculation. Neither a scalar radial impedance nor a projected polar conormal replaces it.

Define
\[
 C_e(J,m)=(3/2)^{2/3}
  \left[{\rm MU}_e c_{e,J}c_e^{\rm low}(m)
                 +36000m_e^2r_Jr_m\right].              \tag{6}
\]
The reference identity in \(E_e=C_e-I\) has zero matrix entry between the two disjoint bands, on every translated contour. There is therefore no additive identity cost in (6). Here the graph notation \(C_e=I+E_e\) is distinct from the scalar bound \(C_e(J,m)\).

Let \(D_s\) be the signed Fourier multiplier \(j\). On finite Fourier data the translated operator is
\[
 E_e^{(y)}=e^{yD_s}E_e e^{-yD_s},\qquad |y|\le.00075.
\]
The complete positive form and the lifts above prove
\[
 \|P_J E_e^{(y)} B_{m,M}\|,\quad
 \|B_{m,M} E_e^{(y)} P_J\|
 \le C_e(J,m).                                         \tag{7}
\]
This estimate includes different angular indices, both signs and the constant channel. It is a same-label translation of the whole cap operator. No analyticity across a radial material seam is required: the real radial variable remains on its original side, and the existing full weak form retains every such interface.

## 5. Insert the two real angular halfweights

For positive output indices at least \(J\), choose \(y=.00075\). In
\(E_e=e^{-yD_s}E_e^{(y)}e^{yD_s}\),
the output halfweight has norm at most
\(\sqrt J e^{-.00075J}\), because
\(\sqrt t e^{-.00075t}\) decreases for \(t\ge667\).
On the low band the input halfweight costs at most
\(\sqrt{\max(1,M)}e^{.00075M}\).
Equation (7) now bounds this signed output.

For negative output choose the opposite contour. Combining the two orthogonal output groups costs \(\sqrt2\). The entire low input, with both signs, was retained in each estimate; no extra input dimension or geometric Fourier sum is charged. This proves the first norm in (1).

For the reverse read, apply the same argument to the adjoint bilinear form with incident and test lifts interchanged. Under adjunction the signed translation changes sign, and (6) remains the same symmetric product of the two lift bounds. This proves the second norm in (1) without asserting selfadjointness of the raw graph.

All statements are first made on finite Fourier inputs and outputs. The complete energy estimate (7), followed by the displayed exponential halfweights, gives their bounded extensions. In particular the output interval in (1) is the entire infinite \(|j|\ge J\) tail.

## 6. Directed source and use in the whole matching operator

The [directed Q160 verifier](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.mjs), source commit f7ddaa9b112ff19bdae93b6e5a1d5587f16bb81a, pins the original algebra at blob 7f6bc48900087f2fd2fe174210849a15fe3d9ab9 and the complete four-head physical source at blob 0b50d19ea70e4daa4b8f4d50f8893e4470cf39bc. It checks two strict reference-normalization gates and twenty complete cap rectangles, and exports the same bound for other separated integer bands. The root execution checked all 22 gates. All final table entries are rounded outward. The physical inputs are unchanged and no new positive PDE is approximated.

Before this continuation, root personally read the actual post-conflict partial-checkout/pull at 2026-12-09 13:45:06.523424 UTC, HEAD 2ea244e196ddf43102d3dbb209f812399ed7b5c6, run48227060959/job148344603102. The root and topic instruction blobs remained b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.

For complete matching, partition a lower interval into actual disjoint bands, apply (1) on each band and retain the original whole-tail cap bound on the rest. Each product still includes its true propagation on that band and the inverse weight \(D^{-1}\). A separated-band cap bound alone does not license deletion of a returning wave. The whole cap products, both directions, the original phase and gauge conditions, and the full complementary finite matrix must be combined by their actual block identities.

An independent review checked the all-order gamma-ratio bound, the two separately decreasing lift components, their common mean maximum, both directed translated forms, the two-sign factor and the actual angular halfweights. The mean-inclusive graph estimate is for the original full cap and does not assume a high-mode normalization at zero.
