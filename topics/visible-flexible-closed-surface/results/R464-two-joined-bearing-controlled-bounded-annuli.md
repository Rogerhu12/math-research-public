# R464. Strict metric refinement on two joined bounded annuli, for every time

On the upper and lower outer charts of the fixed waist metric
$b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db$, take $16/25\le v\le1$, $u\in\mathbb R/(2\pi\mathbb Z)$, $0\le t\le1$. Join the two sheets at $v=1$ in signed meridian arclength. Two specified finite position families are $C^2$ across this seam. For $\epsilon(X)=\sup\lVert g^{-1/2}((dX)^TdX-g)g^{-1/2}\rVert_{\rm op}$ on this entire material and time domain, they satisfy
\[
\epsilon(X_{\rm coarse})>1.91880483\,10^{-6},\qquad
\epsilon(X_{\rm fine})<1.44431837\,10^{-8}.
\]
The coarse upper bound is $3.41084225\,10^{-6}$. Both families have two boundary circles at $v=16/25$. Extending the fine family across the six-chart closed surface remains open.

## Position and field identities

The Cauchy generator uses the periodic tangent
$T=(-\sqrt{1-h^2}\sin\psi,\sqrt{1-h^2}\cos\psi,h)$,
$h=\sin\epsilon\cos(2u)$, $\tan(\epsilon/2)=2t/15$,
$\psi=u+(3/200)t^2\sin(4u)$.
Integrating $RT$ with zero mean gives the equator. The horizontal derivative has zero mean by half-turn symmetry. The vertical derivative has zero mean directly. Each time node gives an independent signed integration from this loop on each side. The intrinsic metric comes from the original Volterra solution. Numerical shooting and frame integration supply position data for fitting.

The stored Cartesian positions, first and second $v$ derivatives at 66 equally spaced exact rational stations define quintic Hermite polynomials on the 65 intervals. Each coefficient has a real Fourier expansion in $u$ and a Chebyshev expansion in $1-2t$. The actual rounded coefficients in the digest specify exact dyadic numbers. The two resolutions use respectively 9 and 17 time-node positions, orders 8 and 16 in the final time polynomial, Fourier orders 53 and 103 in the final position, 128 and 256 native angular samples, and Cauchy derivative cutoffs 40 and 80.

| Field | Negative signed integration | Positive signed integration before exact seam adjustment |
|---|---|---|
| Coarse | 2c33bb7b0ae313a74070b1ae3bc3074ae7e97f3de9891bf1a9c96c07a77fa14e | a6fe9c21497d36c3dec3a8253f33700c7492829f609f784bc830b719c1abbfcc |
| Fine | ed48d7a8020ee7eb9476977d505ebe6d292dbcc4ac2f9c311621618eab7f49d6 | cc67bf3165f05bcf44013f096662665bb20875267ce6fceae96ac310fb04d75f |

The digests cover the full sequence of little-endian binary64 traces in descending $v$, time order, radial derivative, Cartesian axis and real Fourier slot. At $v=1$ direct integer comparison proves equality of the two position traces and opposite $v$ derivatives, coefficient by coefficient. With $e=\sqrt{g_{vv}}$ the coordinate conversion subtracts $(e_v/e)X_v$ before dividing $X_{vv}$ by $e^2$. The exact rim ratio $2e_v/e=800/391$ fixes the positive side acceleration as $X_{vv}^-=X_{vv}^+-(800/391)X_v^+$. This assignment to the positive sheet, retaining its other endpoint data, is part of the mathematical field. All tangential and mixed seam conditions then follow by differentiating the matching finite Fourier functions.

The integer dyadic calculation bounds the maximum component change of the acceleration by $6.377\,10^{-14}$ on the fine field. The single modified quintic contributes at most $2.120\,10^{-15}$ and $2.015\,10^{-16}$ to each component of the two first derivatives. Its relative Gram cost is below $7.374\,10^{-15}$.

## Whole-domain verification

The source constructs degree-nine Taylor polynomials for both diagonal metric components on every true radial interval. It uses the 400-bit Volterra enclosure, the original shooting bracket, interval derivative recurrence on the whole cell for the tenth-order remainder, and strictly positive lower bounds for the two components. The maximum relative remainder paid per cell is $4.771\,10^{-10}$. No Cauchy frame entry stands in for a derivative of the finite position when forming its Gram matrix.

On each interval, the Bernstein control vectors of $X_v$ and $X_u$ have radial degrees four and five. Fixed signed Rayleigh forms of their Gram matrix minus the Taylor metric therefore have radial degree at most ten, angular frequency at most twice the position frequency, and time degree at most twice the time degree of the position. After the cosine substitution in the polynomial variables, the one-dimensional second derivative Bernstein inequality applies in each variable, at a maximum of the absolute value of the fixed scalar form. The successive norming factors are the reciprocals of $1-d^2\Delta^2/2$ with $\Delta$ the maximum distance to the nearest sample in the transformed variable. Both Rayleigh signs are retained. The implemented grid has 32 radial subdivisions per true span, 1024 angular nodes, and 32 or 64 time subdivisions. The resulting complete factors are below 1.736 and 2.055.

Every cell uses its own diagonal lower metric for the signed matrix bound and the upper/lower ratios for the point witness. The twiddle factors are enclosed using 112-bit directed half angles. The finite control absolute sums bound floating matrix assembly and FFT error, with at most 33 time terms, six Bernstein coefficients and 14 radix-two stages; on both layers the weighted signed-form rounding allowance was below $4.517\,10^{-9}$. The fine raw upper values for the signed sheets were $1.4396312071520\,10^{-8}$ and $1.4443176127983\,10^{-8}$. Adding the seam allowance and its outward rounding gives the stated upper bound. The negative coarse sheet supplied a point lower bound of $1.918804834002058\,10^{-6}$ at radial cell 0, radial subnode 0, angular node 611, time subnode 14. These calculations certify the interval between the time nodes as well as the nodes themselves.

## Reproduction

At public source head 0e0fe23654c6a1755e5e0252c60276378455f0cd run from the topic directory:

    node scripts/3f95_strong_waist_bearing_spacetime_production.cjs /tmp/r464-bands

The five source SHA-256 values in dependency order are:

    moving_equator_physical_cauchy   e6dd5bb30a8af37f42098dc2f8c0e30d3f73eb526b02087101714388fdde27e6
    equator_bearing_physical         d913b556d75920c55d2146f1c10cab4a96525da4b3cb0977326baa97c9dcc404
    outer_metric_panel_taylor        835666db57666ffb8ca9e05a747a1c332737297eb1646159e6c7735e4247a806
    equator_bearing_continuous_gram  a2b0233c6f9576a00e1af0633e9db4e793f89e5531b2e2167798bd9b86b2aa75
    bearing_spacetime_production    0d963632cac728c9cf63177a4664116806d78c5b581409a2353c712cc1b32dc8

Run 46745799320, job 142995066636, completed successfully. The four per-side receipts and the terminal literal-pull record are in notes/2026-12-01-3f95-bearing-spacetime-proof-live.md at commit 9d83567fba81166b6adda71eeb0dacc5f343e4d1. The previous R463 refinement sampled an independently generated equator over $[.82,1]$. The field identities and continuous estimates above concern the bearing-controlled family over $[.64,1]$.
