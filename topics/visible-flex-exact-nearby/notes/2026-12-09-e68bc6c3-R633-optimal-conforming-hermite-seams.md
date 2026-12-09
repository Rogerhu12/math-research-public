# A minimum-energy C2 correction at each physical wave seam

For a piecewise polynomial scalar wave on the actual material time coordinate, there is an explicit common choice of its first and second radial jets at every interior seam. It minimizes the sum of the two local material H1 correction costs in the degree-seven endpoint family below. Unlike an arithmetic average of the curvatures, its weights account for both physical interval lengths and the angular frequency. This construction preserves the original seam height exactly. It gives a conforming representative and an exact price for the correction; it does not assert that the complete correction or its strong norm is small.

The original two R633 fields have the [nonzero exact derivative-jump determinants](2026-12-09-e68bc6c3-R633-exact-derivative-jumps-of-the-original-two-waves.md). Those jumps cannot be removed merely by their original low meridian readback. The complete first arithmetic-average repair was too expensive. The present local formula supplies the jet choice in a new reconstruction after the tiny native subintervals have been coalesced. Coalescing and measuring the full difference from every original polynomial remain necessary: changing only seam jets leaves the large internal second derivatives of the tiny polynomials in place.

## Exact endpoint functions and their Gram matrices

Let B_i^7 be the degree-seven Bernstein basis on [0,1], and put

\[
 \phi_d=(B_1^7+2B_2^7)/7,\qquad \phi_a=B_2^7/42.
\]

Both functions have value zero at both ends. Their value/first/second jets at zero are respectively (0,1,0) and (0,0,1); all three jets vanish at one. On a physical interval of length h>0, a correction at its left endpoint with prescribed first- and second-derivative changes d,a is

\[
 e(t)=h\phi_d(t/h)d+h^2\phi_a(t/h)a.                 \tag{1}
\]

At a right endpoint use t equal to the inward distance, replace d by -d in (1), and leave a unchanged. The signs here refer to the single increasing physical time coordinate. A tape stored in the opposite travel direction must first convert its first derivative to that physical coordinate.

Exact Bernstein integration gives

\[
 \left(\int\phi_d^2,\int\phi_d\phi_a,\int\phi_a^2\right)
  =\left(\frac{16}{3003},\frac1{3432},\frac1{60060}\right),
\]
\[
 \left(\int(\phi_d')^2,\int\phi_d'\phi_a',\int(\phi_a')^2\right)
  =\left(\frac{20}{143},\frac1{156},\frac1{2574}\right).       \tag{2}
\]

For clarity the measure in (2) is dt on [0,1]. The identity used for each entry is

\[
 \int_0^1 B_i^p B_j^p\,dt
   =\frac{\binom pi\binom pj}{(2p+1)\binom{2p}{i+j}}.
\]

The [standalone rational verifier](2026-12-09-e68bc6c3-R633-optimal-conforming-hermite-seams.mjs), first published as 68d44f97970605de9ef687eab61cccf58b398e4b, checks all six values, both positive Gram determinants and all twelve endpoint jets with BigInt fractions. It also checks the completed-square identity below on unequal physical lengths and the mean and nonzero physical frequencies. The 32 exact arithmetic gates passed in the root execution.

Use the original real orthonormal angular convention; the physical angular frequency is n=3j. For one such coefficient the material H1 squared norm is the integral of |e_tau|^2+(1+n^2)|e|^2. Its two by two real symmetric matrix is

\[
 Q_\varepsilon(h,n)=
 \begin{pmatrix}
 \dfrac{20h}{143}+\dfrac{16(1+n^2)h^3}{3003}
 &\varepsilon\left(\dfrac{h^2}{156}+\dfrac{(1+n^2)h^4}{3432}\right)\\
 \varepsilon\left(\dfrac{h^2}{156}+\dfrac{(1+n^2)h^4}{3432}\right)
 &\dfrac{h^3}{2574}+\dfrac{(1+n^2)h^5}{60060}
 \end{pmatrix}.                                            \tag{3}
\]

Here epsilon=+1 at a left endpoint and -1 at a right endpoint. Formula (3) includes the radial part, the angular derivative and the value part. It is positive definite for every h>0 and every n, including zero: it is the integral of the squared H1 norm of two linearly independent endpoint functions. In particular there is no loss or limiting division at the mean.

## The common jet

At a seam let z_L,z_R be the two original physical jets (u_tau,u_tautau)^t. On the left side use a repair interval of length h_L ending at the seam, and on the right use one of length h_R beginning there. Write

\[
 Q_L=Q_-(h_L,n),\quad Q_R=Q_+(h_R,n),\quad
 A=Q_L+Q_R,\quad b=Q_Lz_L+Q_Rz_R .
\]

Choose the common jet

\[
                         z_*=A^{-1}b .                    \tag{4}
\]

All quantities are rational when the original binary coefficients, physical endpoints and repair lengths are interpreted exactly. The two corrections are z_*-z_L and z_*-z_R. Consequently the height stays unchanged and both physical derivatives match exactly. For any other jet z the exact cost satisfies

\[
 (z-z_L)^tQ_L(z-z_L)+(z-z_R)^tQ_R(z-z_R)
 =E_*+(z-z_*)^tA(z-z_*),                                  \tag{5}
\]

where E_* is the same expression at z_*. The positive definiteness proves the asserted unique minimum. For a complex Fourier coefficient apply the same real matrix to the real and imaginary parts; the identity with conjugate transpose is identical. Reflection-even coefficients use their original real pairing without an additional artificial copy of their energy.

For small h the first-derivative diagonal is proportional to h and the curvature diagonal to h^3; their cross term has order h^2. Thus simply transporting the tiny cell's curvature to the longer neighboring interval can be very expensive. Formula (4) uses the full matrix, including this cross term and the angular cost, instead of assigning a curvature average independently of the slope. This explains the choice but is not a substitute for measuring E_* and the strong derivatives on the actual input.

## A complete finite piecewise-polynomial field

Take each repair interval to be the adjacent half of its own original cell. The corrections for its two endpoint seams then have disjoint interiors. They and their first two derivatives vanish at the new middle cuts. Therefore the corrected finite polynomial field is C2 across every original and added cut, keeps every original nodal height, and its full material H1 correction cost is exactly the sum of (5) over the seams and the original orthonormal angular coefficients. Different original Fourier cuts may be extended by literal zero coefficients before applying the formulas.

If the full original cell is used for both of its endpoint corrections, their supports overlap. Then one must retain their actual cross Gram block or use the valid bound by twice the sum of the separate local energies. Summing the individual costs without either step is not justified. A one-sided endpoint prescribed jet, including a zero-slope/zero-curvature end, is priced directly with (3); it is not an interior minimization.

In a computer certificate, (1) and (4) define the exact new polynomial, and numerical centers with outward radii enclose it. Independently rounded endpoint coefficients are not the definition of the conforming field. Bounds for its six scalar derivatives (value, two angular derivatives, first radial derivative, its angular derivative, and second radial derivative) still require the actual coefficients after the correction. Physical weighted energies and the Gauss form use their own coefficient bounds; (3) minimizes precisely the unweighted material H1 norm specified above.

For the current two fields the complete negative band, both moving-root windows, both positive wings and the true polar regions must belong to one such chosen representative. All new low tests, gauges, phase reactions and the original two-by-two Schur matrix must then be reevaluated on that representative. The old weak inverse is not assigned to it merely because (4) is the minimum in this endpoint family.
