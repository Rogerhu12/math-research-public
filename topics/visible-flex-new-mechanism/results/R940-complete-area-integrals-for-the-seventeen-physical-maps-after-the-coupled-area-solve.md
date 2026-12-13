# Complete area integrals for the seventeen physical maps after the coupled area solve

**Proved.** Take precisely the six fields and the nine representatives of [the solve with eight area conditions](../notes/R940-actual-two-sided-projections-on-physical-motions-with-fixed-metric-and-nonzero-width-collars.md#moving-the-middle-for-seventeen-shapes-under-eight-area-equalities), with their exchanged partners. Write $A_i$ for the integral of the actual induced area element. Then
$$
       \max_i |A_i/A_{18}-1|<2.022\,10^{-8}.
$$
The worst label is 4 or its exchange. The sampled estimate .01579 ppm on this branch understates the largest magnitude of the actual integrals. All seventeen areas can be made **exactly** equal to the actual middle area for a change costing less than .020221 ppm of the original Gram in relative operator norm. This is a statement at the specified times.

## Data and bounds

Use [the directed integration script](https://github.com/Rogerhu12/math-research-public/blob/f4d2307b86482de57560c4bd4c259aec35a70e91/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/f4d2307b86482de57560c4bd4c259aec35a70e91/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49032003697, archive 16643363013 SHA-256 16c78e2d7149ff934ff33014026008b37d42eac3b96973320df1146760d1abba, quadrature.json SHA-256 da6d7d0abd5701de7dd36798e74d2e9ba0b0e48838dccfc156ff91f7f24f6669. The input is pivot-3.npz and local-0.npz as pinned in the parameters. Read the geometric coefficients of the archives as exact binary rationals, the independent mesh and profile constants as decimal rationals. Use the same direct Cartesian reconstruction as for the [third-field disks](./R940-seventeen-closed-poses-strictly-improved-on-the-same-center-to-127-ppm.md), with **all** six corrections, including those of the real middle. The angular counts per quadrant are 24, 40, 80, 120, 40, 60. Each local operator selects signed coefficients by reflection about the two axes and the waist, with a vanishing two-jet at the pole. The independent panel count is 240 in the angular coordinate, and the radial mesh is the union of all knots.

|Label|Area enclosure|$10^6(A_i/A_{18}-1)$|
|---:|---:|---:|
|0|[23.070612353 +/- 2.40e-10]|[-0.0153 +/- 4.78e-5]|
|9|[23.070612707 +/- 3.01e-10]|[+/- 1.84e-5]|
|14|[23.070612586 +/- 6.18e-10]|[-0.0053 +/- 5.73e-5]|
|4|[23.070612241 +/- 2.67e-10]|[-0.0202 +/- 1.93e-5]|
|2|[23.070612741 +/- 2.78e-10]|[0.0015 +/- 3.16e-5]|
|6|[23.070613034 +/- 1.08e-10]|[0.0142 +/- 2.41e-5]|
|11|[23.0706125476 +/- 8.16e-11]|[-0.0069 +/- 1.24e-5]|
|16|[23.070612679 +/- 5.94e-10]|[-0.0012 +/- 3.01e-5]|
|18|[23.070612707 +/- 4.16e-10]|0|

## Error proof

The coefficient enclosures use 184-bit ball arithmetic. On each angular panel, the ordinary modes, the turn, its reciprocal and the tangent of the waist curve use scaled derivatives with the last Taylor coefficient bounded over the panel. The primitive of the tangent uses the half-turn identity to fix the integration constant. The last coefficient bounds the value remainder and, after multiplying by its formal derivative factor, bounds the first derivative remainder separately by Taylor's theorem. No derivative of a variable interval remainder is used. Radially the quintics and the degree-elevated cubic corrections are in Bernstein form. Take the two first derivatives before conversion to powers on the normalized square. In the final radial cell divide the angular derivative by $1-v$ by exact Bernstein division, using its zero pole value. Put back $1-v$ in the integrand. Thus the area before the scale and symmetry factors is the integral of
$$
             L(x)\sqrt{W\cdot W},\qquad W=U\times V,
$$
where $U,V$ are the derivative fields in the original coordinates, with the division just specified, and $L=1$ or $1-v$. Each average on a square is multiplied by its two original widths. The final factor is eight times the square of the common position scale.

Freeze any real choice of the interval polynomial coefficients. For each component sum the absolute nonconstant coefficients times $2^{i+j}$, and take Euclidean vector norms $d_U,d_V$ of the three sums. On the complex bidisc of radii two about the normalized origin,
$$
   \|W-W_0\|\le d_U(\|V_0\|+d_V)+\|U_0\|d_V < .4\,w,\qquad
   w=\|W_0\|.
$$
If the strict test fails, split and recompute. Subscripts denote constant terms. The dot in the area formula extends bilinearly. Thus $|W\cdot W-w^2|<.96w^2$, and the analytic square root issuing from $w$ has modulus at most $2w$. Use $M=1$ for the regular cells and $M=2\max_{\rm real} L$ for the divided cells, which bounds $|L|$ on this bidisc.

The ellipse of parameter $\rho=7/2$ has semimajor axis $(\rho+\rho^{-1})/2<2$. Each Chebyshev coefficient of order $j\ge1$ of either one-variable slice is at most $2(2wM)\rho^{-j}$ in modulus, by the circle integral after $x=(z+1/z)/2$. The positive normalized Gauss rule of order $n=12$ is exact through degree $2n-1$. Subtract this polynomial, bound the integral and quadrature of the tail, and telescope the two coordinates. The normalized product error is at most
$$
       8M(2w)\rho^{-2n}/(1-\rho^{-1}).
$$
The nodes are isolated by disjoint sign brackets for the degree-$n$ Legendre polynomial and refined before enclosing the normalized weights $1/((1-x^2)P_n'(x)^2)$. Numerical root guesses have no other role.

Finally the true Taylor remainders can depend on the integration point. On the real square the departure of each component from the frozen polynomial is bounded by twice the sum of the radii of all its interval coefficients. For the norms $e_U,e_V$ of these triples, add
$$
       M\{e_U(\|V_0\|+d_V)+(\|U_0\|+d_U)e_V\}
$$
by the reverse triangle inequality and bilinearity. The same argument works after each affine subdivision since the translated enclosure contains the polynomial for each allowed choice. All four disjoint panel classes returned and their panel counts sum to 240.

## Consequences

For these unscaled maps every common relative Gram budget $\epsilon$ entails $(1-\epsilon)A_g\le A_i\le(1+\epsilon)A_g$ by taking both eigenvalues under the square root. Labels 4 and 6 therefore force $10^6\epsilon>.017178$ even allowing arbitrary reparametrization. Conversely, for the adjusted family at the listed times take $\widehat X_i=(A_{18}/A_i)^{1/2}X_i$. The middle stays fixed, the exchange relation persists, and the relative change is bounded by $2.022\,10^{-8}/(1-2.022\,10^{-8})$. Diameters and reach scale by the positive square root. This correction removes only the area discrepancy. The pointwise metric and interpolated motion still require their own estimates.
