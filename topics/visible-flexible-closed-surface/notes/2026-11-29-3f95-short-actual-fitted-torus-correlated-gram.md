# Two complete fitted toroidal annuli at one frozen metric

On the canonical R358 incoming field, the actual local reconstruction of the $p,q$ return family produced a new frozen target. Its 24-span parent's continuous relative Gram supremum exceeds $.00243255$. The 48-span successor's continuous relative Gram supremum is smaller than $.002420392$. The comparison uses one actual lower bound for the parent and an upper bound for every closed material cell of the successor. Both annuli retain their prescribed native and inner-sleeve two-jets and the same metric germs. The wider closed-surface geometry check for these newly reconstructed nonzero fields is separate.

## Physical objects and recorded bytes

| Actual object | SHA-256 |
| --- | --- |
| R358 fine array of 385 complete position, velocity and acceleration knots | `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90` |
| Manifest | `7953a3b79fa2f372e34bb7fca033b4b7aaebe7fb72b235f1c3cd17861673531e` |
| Frozen target | `a3da69d008d0f6f31853d2bfd80c97c4ae172b3c807f377be13211c364ff0275` |
| Frozen reference archive | `ea9ab70077db87f0fec4ad2b83ca194adde3abf8fd40f7ef3a0f34f7ca86c1bd` |
| Reference coefficients | `99ac2a9ff42c437cbdceb3514eb96be2fba4bc3db53123cdc30bc25259b36a6b` |
| Actual 24-span parent | `2d23c1c923e405f380eef200fdc79c2edcc56b9beb8613d7a1ee933f67e2be4d` |
| Parent coefficients | `14468855541538fabd3526a943ea23225797460930c2435bffa1f700de3f2f1e` |
| Actual 48-span successor | `53b95da477c840f5e9a4538b11c4e8d9c918e2a38d2b2c038d0f62a6387b52ce` |
| Successor coefficients | `de7454a8d6ec353faa2d55891dbafd1f4874a441e70ae37dc7f46996cb5d8474` |
| Exact Bernstein extraction archive for reference, parent and successor | `8ced6f32de812b6c8c69d672987ab0a97ea31e4988eb2778e88b46cd781cab89` |

The frozen coefficients and the receiving shape belong to the frozen target's own reference field. The proof uses the separately archived physical shape and spline coefficients for each tested surface. The same canonical trigonometric and endpoint-germ rule is evaluated in real arithmetic on the entire radial interval. A rerun of the optimizer on different hardware can give a distinct frozen target. The hashes above identify the calculation in this note. The older 37adc and 62eabb targets have separate identities.

The exact branch construction prolongs the full R358 field onto the returned annulus at the literal cut $.7292$. The field uses the original two native Hermite knots, the exact R351 curve, the compensated exponential window for every actual incoming harmonic, the rigid meridian arch, and its literal fitted coefficients. The $p,q$ inner shape of each field is evaluated separately. The [incoming annulus proof](2026-11-29-3f95-short-toroidal-incoming-continuous.md) identifies the curve, six seam derivatives, R358 metric germ and Fourier convention.

## Correlated, directed enclosure

Write $P,V,U,A,B,D$ for the physical position, $s$ and $u$ derivatives, and the derivatives $ss,su,uu$. The $s$ derivatives use physical length. Set $E=V\cdot V$, $F=V\cdot U$, $G=U\cdot U$. In one material cell, interval jets for the whole cell and an independent evaluation at its physical center give the variation of the Gram quantities. The derivative rows are
$$
\begin{aligned}
(E_s,E_u)&=(2V\cdot A,2V\cdot B),\\
(F_s,F_u)&=(A\cdot U+V\cdot B,\ B\cdot U+V\cdot D),\\
(G_s,G_u)&=(2U\cdot B,2U\cdot D).
\end{aligned}
$$
The physical angular jets include both derivatives of the rotating frame. The exact rational Bernstein extraction consumes each stored B-spline channel before taking its first two derivatives on a native span. At an original internal knot, a closed cell takes the hull of all intersecting spans. Full-cell trigonometric enclosures include angular variation. The center evaluation uses the same directed angular Fourier transform with the variation term set to zero at its specified center. The reference meridian and the exact R351 planar curve have independent midpoint integrals at both the cell endpoint and the half cell. A half-cell midpoint increment has local remainder $M(h/2)^3/24$ when $M$ bounds the second derivative of its integrand.

The reference radial functions $e_0,g_0$ are means at the original 181 angles. At each radial center we transport each nearby center value to its actual reference angle, paying the cell bound on $E_u$ or $G_u$ times the angular distance. The neighboring closed angular cells are admitted across an endpoint. The 181 reference values of $E_s,G_s$ on whole radial cells give enclosures of $e_0',g_0'$. Thus, for example, the displacement of $E-e_0$ from its center value is bounded by
$$
  h_s\sup|E_s-e_0'|+h_u\sup|E_u|,
$$
where $h_s=L/(2N_s)$ and $h_u=\pi/(6N_u)$. $F$ uses its own two derivatives and $G-g_0$ uses $G_s-g_0'$. This subtraction is performed before allocating a variation allowance. Positive denominators $e,g,\sqrt{eg}$ are bounded over the whole cell.

On either physical end window the actual frozen metric is a convex combination of the reference mean and the prescribed true germ. We bound the Gram numerator relative to each separately and take their hull. This does not differentiate the cutoff. On the left the exact R358 constant-$\mu$ formula is evaluated using ten terms of the hyperbolic series and a positive $10^{-22}$ remainder for arguments below $.23$. On the right the germ is $(1,.45^2)$. The denominators include both components of the same hull. The normalized relative Gram matrix now has an interval symmetric $2\times2$ enclosure. The upper bound uses the smaller of the row sum and the trace-plus-radical expression. Applied instead to point enclosures at a physical cell center, signed Rayleigh quotients along $(1,0),(0,1),(1,q)$ with $q\in\{-2,-1,-1/2,1/2,1,2\}$ provide genuine lower bounds on the parent supremum.

## Actual complete cover

At the center of cell $(659,895)$ on the $4096$ radial by $1024$ half-sector mesh, the parent lower bound was $.0024325539146907546$. The reduction cutoff was the actual binary value $.002420391145117301$, strictly smaller than this lower bound. The exact angular $D_3$ reflections and rotations cover the whole periodic material cylinder. Translating the entire period by the common material phase and rotating the ambient picture preserve the supremum.

| Radial mesh | Angular cells per half-sector | Whole radial rows examined | Rows settled at this level | Largest bound on the newly examined rows |
| ---: | ---: | ---: | ---: | ---: |
| 320 | 512 | 320 | 1 | .097386316071 |
| 640 | 1024 | 638 | 180 | .024819836751 |
| 1280 | 2048 | 916 | 771 | .006296598896 |
| 2560 | 4096 | 290 | 290 | .001649964696 |

Every unsettled row was replaced by both radial halves with double angular resolution. The closed-cover count is $8(1)+4(180)+2(771)+290=2560$. The accepted bounds cover all physical radii and angles. The 48-span field also has a genuine lower bound $.0015030032625$ on this same target. The construction therefore calls for further improvement to reach $10^{-6}$.

The first three levels produced receipt `89152d671dd5a356640d467fa5dcdf4c1424898837e64036af274022f70b02eb`. A continuation of the same checker, with the same packet and original source SHA, separated the last 290 rows and produced receipt `156973caec416f3f6e123f68b4aea911c5ee3b26b1837d27f4522116f9f49bc6`. The continuation retained the previous three-level Boolean `all_requested_cells: false` as stale metadata. Its own fourth-level row records 290 examined, 290 settled and zero unresolved. The independent integer coverage identity above determines completeness. The single-call reconstruction computes the Boolean from all four levels using the same initial mesh:

~~~sh
python scripts/3f95_short_toroidal_fitted_packet.py --base-work BASE --out fit48.json
node scripts/3f95_short_toroidal_correlated_gram.cjs G07/manifest.json fit48.json complete.json 320 512 4
~~~

BASE is the genuine 24/48 output of the compensated two-parameter search. If reproducing the optimizer gives different bytes, first identify the new target and both fields in the report; no historical inequality transfers across a newly bound target without rerunning the complete certificate.
