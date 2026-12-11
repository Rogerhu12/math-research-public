# R2127. Two mirror arc lengths obstruct refinement of the unchanged R2118 images

**Computer-assisted obstruction.** Keep the physical images of R2118 up to time-dependent similarities and permit any registration carrying each of the two selected initial mirror arcs onto its corresponding arc. Against the initial metric, even an arbitrary scale at $t=1$ requires relative spectral error $>3.3906338\cdot10^{-8}$. A scale fixing waist length instead requires $>8.4006164\cdot10^{-8}$. Allowing an arbitrary common reference metric for both phases still forces error $>1.6953169\cdot10^{-8}$ with a free scale. These bounds exceed $10^{-11}$ and are consistent with the original one-ppm R2118 certificate.

## Registered arcs and metric comparison

Let $X_t,Y_t$ be the lengths of the upper-sphere meridians from the north pole to the positive $x$ and $y$ waist marks. Write $L_t$ for the whole waist length. All lengths use the original unscaled images. Reparametrizations along the two arcs are arbitrary. The normalized conformal-disk registration preserves them: fixing the pole, positive $x$ mark and disk orientation makes the two vertical reflections $z\mapsto\bar z$ and $z\mapsto-\bar z$, respectively. Their fixed radii are the corresponding physical mirror arcs. Registrations that may carry the arcs elsewhere are outside this result.

If $s>0$ is the scale at $t$ relative to its initial value, a spectral error at most $\varepsilon$ against the initial metric requires
$$
 1-\varepsilon\le(sX_t/X_0)^2,\ (sY_t/Y_0)^2\le1+\varepsilon.
$$
Restrict the quadratic form inequality to each initial arc, take square roots, integrate and square. Fixing the waist gives $s=L_0/L_t$. For a free scale divide the two inequalities. With
$$
 Q_t=\left(\frac{X_tY_0}{X_0Y_t}\right)^2,\qquad b_t=\frac{|Q_t-1|}{Q_t+1},
$$
one obtains $\varepsilon\ge b_t$. If the initial and later metrics both have error $\varepsilon<1$ against an arbitrary common $h$, their relative metric lies between $a^{-1}$ and $a$, where $a=(1+\varepsilon)/(1-\varepsilon)$. Now $a^{-2}\le Q_t\le a^2$, so $b_t\le2\varepsilon/(1+\varepsilon^2)\le2\varepsilon$. Hence $\varepsilon\ge b_t/2$ even with this choice of reference. Translations and orthogonal transformations preserve the arc lengths.

## Certified results

The signed defect columns are $(L_0X_t/(L_tX_0))^2-1$ and $(L_0Y_t/(L_tY_0))^2-1$. Values shown are rounded centers; the computed radii for these defects and $b_t$ were below $10^{-27}$. All entries are dimensionless.

| $t$ | Fixed-waist $x$ defect | Fixed-waist $y$ defect | Scale-independent $b_t$ |
|---:|---:|---:|---:|
| $1/4$ | $+1.709611070\cdot10^{-8}$ | $+1.395849882\cdot10^{-8}$ | $1.568805914\cdot10^{-9}$ |
| $3/4$ | $-6.055385822\cdot10^{-9}$ | $+1.039376755\cdot10^{-8}$ | $8.224576671\cdot10^{-9}$ |
| $1$ | $+1.619348442\cdot10^{-8}$ | $+8.400616451\cdot10^{-8}$ | $3.390633834\cdot10^{-8}$ |
| $13/32$ | $+1.373100653\cdot10^{-8}$ | $-6.601463146\cdot10^{-9}$ | $1.016623480\cdot10^{-8}$ |

Each tested time suffices separately to exclude the target in this class. A correction changing the physical shape, or a registration changing the image of the selected arcs, still has to be assessed on its own merits. The area drift in [R2115](R2115-global-area-and-mean-curvature-on-the-certified-sphere.md) is a distinct, numerical test.

## Enclosure and reproduction

Use the [workflow at the generating commit](https://github.com/Rogerhu12/math-research-public/blob/242a9287b1e2e0e99073bcd3efd4616253ec71a2/.github/workflows/larger-6b811939-registered-mirror-lengths.yml) with NumPy 2.2.6 and python-flint 0.8.0. It uses the [R2083 checked state reader](../scripts/r2083/mesh.py) and its positive homogeneous time weights. The R2118 state SHA-256 is `99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6`.

Use the original endpoint Cartesian position jets through second order on every radial cell. At the two mirror angles all Fourier factors are exact signs or zeros. Obtain the final shoulder jet from the disk rim with the R2118 chain rule. Differentiate each quintic Hermite curve in its unit cell coordinate and integrate the square root of the sum of squares of the three derivative components. This unit coordinate incorporates the cell width. Sum all disk and shoulder cells. On the waist, differentiate the actual 25-mode Fourier curve at the first shoulder knot and integrate its speed on 32 subarcs of the first quadrant. Multiply by four using the two reflections. FLINT performs complex ball integration at 184-bit precision with the analyticity flag passed through the square root. The real part encloses each real integral. The program checks strict interval separation.

[Run 48859836454](https://github.com/Rogerhu12/math-research-public/actions/runs/48859836454), job 150247431361, artifact 16562057743. ZIP SHA-256 `5e0300b497801bda0d51f6e32d47cbc2d80936de680585bf7de086f277d4eef8`, mirror-lengths.json SHA-256 `6e81e8cdb7e93fe9b046a3ef6017b97987fc49296d0fe7b0c4882e62a8c41390`.
