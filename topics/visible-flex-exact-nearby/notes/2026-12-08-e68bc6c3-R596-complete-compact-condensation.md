# Full compact signed condensation on the matched material head

Use the R596 matched physical field, its compact type-fixed output, the original meridians at the two outside cuts, and the material angular projection $|j|\le20480$. On the compact interval $I=[4.29,7.11]$ keep the two endpoint heights of every time slab. The local invisible functions form the closed space $Z=H^1_0({\rm slab};P_{20480})$. Equip $Z$ with $\|\partial_\tau u\|_2$, and endpoint data with the ordinary full material $H^1$ norm of their piecewise affine extension $E$. Shared endpoints have one value in the assembled space. Both exterior domains, their conormal equations and the parameter and gauge rows remain coupled at the global step.

Intersect the 47 actual coefficient boxes with the original signed time cubics. Subdivide each intersection into the smallest number of equal rational pieces of width at most $2^{-p}$ prescribed by the [continuum coercivity certificate](2026-12-08-e68bc6c3-R596-signed-bubble-inverse.md). Each compact run is given by its verified original artifact and binary byte offset, both exact dyadic endpoints, the number of equal pieces and the actual box index. Reading the original 32 stored polynomials at that offset fixes every sign of the center, including the odd mixed coefficient. This representation gives the complete continuous piecewise-cubic center on every panel without storing a dense matrix per time node.

Write $A$ for the signed form in the positive radial orientation, $B=A_{ZZ}$, $K=A_{ZE}$; use subscript zero for the original signed center on the same panel. For $q=h/\pi,\ \beta=61440q$, let $\epsilon_i$ be the four complete current-to-center coefficient errors. These include the directed current-sector change and 8.63 times each original bank price, plus the two-sided continuum angular tail/alias. Then
$$
 d_Z=\epsilon_D+2\beta\epsilon_S+\beta^2\epsilon_G+q^2\epsilon_V,\quad
 d_K=\epsilon_D+(1+\beta)\epsilon_S+\beta\epsilon_G+q\epsilon_V,\quad
 d_E=\max(\epsilon_D+\epsilon_S,\epsilon_G+\epsilon_S,\epsilon_V).
$$
The same expression as $d_K$ on the absolute true coefficients gives an upper bound $k$ on $K$. For a true coercivity interval $[\ell,u]$, use the interval $[a,c]=[\ell-d_Z,u+d_Z]$ for $B_0$. The recorded rational data verify $a>0,c/a<16$ on every run. The degree-63 inverse polynomial $p$ of the preceding certificate has center defect at most $2(3/5)^{64}=\epsilon$. Each oriented product of $B$ with $p(B_0)$ has defect at most $d_*=\epsilon+(1+\epsilon)d_Z/a$. In particular the actual interior Riesz inverse is obtained by a convergent correction on either side.

Define the implementable condensed center by $S_0=E^*A_0E-K_0^*p(B_0)K_0$. The exact condensed current form is $S=E^*AE-K^*B^{-1}K$. Telescoping both cross factors and the middle inverse gives the following full norm bound:
$$
 \|S-S_0\|\le d_E+
 \big[d_K(2k+d_K)+(k+d_K)^2 d_*\big]/\ell .
$$
Equal local trace values are assembled by the isometric embedding into the direct sum of the slab affine-extension energy spaces. The maximum of the local bounds therefore applies to the complete compact nodal form. This preserves the two exterior interface traces. It does not replace the inverse of the entire signed nodal form or the two physical cap maps.

The archived run additionally integrates all 709 signed harmonics of all four body channels against $1,(\tau-4.29),(\tau-4.29)^2$ on the full interval. The weights for each physical cubic are obtained as binary rationals from its true time supports. The stored centers include the reported absolute arithmetic allowance. On a chosen panel at a byte offset the temporal-derivative Riesz action from the preceding certificate evaluates $p(B_0)$ by projected angular convolution and time antiderivatives, including subtraction of the time mean after each multiplication.

Run [47992102050, job 147226558258](https://github.com/Rogerhu12/math-research-public/actions/runs/47992102050) covered **8,724 signed time cubics in 8,770 runs and 218,467 panels** after the common subdivision. The complete direct-sum values satisfy:

| Quantity | Strict upper bound |
|---|---:|
| $d_Z$ | $1.279043\,10^{-6}$ |
| Left or right bubble inverse defect $d_*$ | $7.230127\,10^{-6}$ |
| $d_E$ | $4.676452\,10^{-5}$ |
| $d_K$ | $3.535021\,10^{-6}$ |
| $\|S-S_0\|$ on the complete compact trace space | .000282271 |

The [consumer](r508_physical_material_integral/matched_compact_condensation.py) uses the [outward compact physical boxes](2026-12-08-e68bc6c3-R596-signed-bubble-inverse.mjs). Artifact 16136787984 has ZIP SHA256 `12591a041d203d3b0d1c198e31c0a2ed7e663388e24fa938a7017bfd74ed8549`. The run map has SHA256 `325b2447b4b1ba9da50752be2c7afe6de87a27a2bce772aa9c7849dca1bf0506`. The signed global polynomial moments have SHA256 `eb6e3cbf19c3fb631479fdc5c1d67c0df48f7ce051d67f144115f0ffb560f2a0` and absolute center-rounding error below $1.654831\,10^{-10}$ per entry. Their four signed angular means at temporal order zero are approximately $-1.3175839873,0,-.2336739343,.3949871194$.
