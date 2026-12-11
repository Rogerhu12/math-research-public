# Full waist development and the mixed-sign polar boundary problem

**Scope.** The first four words develop the fixed initial two-mode metric from two different actual macroscopic waist paths. The next four solve a separate mixed-sign physical boundary problem on the original unperturbed one-mode mother. Four frozen-field consumers locate differential quantities on the original samples. All twelve original words completed. The temporal and spatial grids give numerical diagnostics.

## The two original physical waist paths

The four-word native run 48692343495 used trigger `d95b8ed8f7a38ac5c81a4fec34f433ba7e7b6dd1`, workflow `09deca7e8a4da67151315a35eeec9c951047072c` and source `scripts/r1712/full-waist-continuation-source.json`. Its R1680 mother uses order 38, the original spectral coefficient $.015427137810255242$, relative high weight $.001/38^2$ and total amplitude $.332$. Each original word has times $0,.25,.5,.75,1$. The two angular grids have 192 and 384 points, the true-radius target is $x=2$, and each trajectory has up to 6000 original radial steps. Frames and independent angular derivatives of developed positions are kept in the raw artifacts.

| Word | Physical path | Job | Artifact and original ZIP SHA256 | Last radial coordinates at the three interior times |
|---|---|---:|---|---|
| 0 | moving phases, 192 longitudes | 149670678095 | 16476014184, `dd0e9ab57fbade801b83ccd4de095c2bcf4a53c8b6e301124092151a33514ca1` | 0.13629612, 0.12850820, 0.13653100 |
| 1 | moving phases, 384 longitudes | 149670678165 | 16477536214, `46b0abade152d8c9d142612783a5ba5b90fd6cb9a2471e462c408cef62039cd9` | 0.11557067, 0.13297008, 0.11580921 |
| 2 | signed amplitude, 192 longitudes | 149670677778 | 16476879213, `7c4ea44094c3e21cd89327c8a29045f413b0be5542b6a7395bcb1e5fd7d94f50` | 1.8155565, 1.9547734, 1.8155565 |
| 3 | signed amplitude, 384 longitudes | 149670678131 | 16478011135, `3f677a2b85ee3f1c40e0626cba4d186a0f9a361bb2837bacbe105d72fa5b1ad3` | 1.8308239, 1.9448067, 1.8308239 |

The 192-point true endpoints reached 2, with independently differentiated Gram peak below $1.01\,10^{-7}$ and physical position error below $2.1\,10^{-9}$. At 384 the true endpoints themselves developed numerical instability near $1.92$--$1.94$. Interior Cauchy failure at the far end is therefore inconclusive about existence. The two moving-phase midpaths lost their angular-curvature chart or large-curvature gate near $.12$; the signed-amplitude midpaths reached the elliptic transition near $1.8$--$1.95$.

## A material turning-angle path and the source in Gauss

Take the original unperturbed R1600 $P$, now with its true global order-two bending alone. Write $g$ for the full initial metric of $F_+=X+eY_2$ and $B_0,B_1$ for the two second forms of the actual isometric endpoints $F_\pm$, with the coherent normal $F_x\times F_q/|F_x\times F_q|$. On the equatorial waist put $k=(3e/2)\sin2q$, $v=\sqrt{1+k^2}$. The exact tangent for $0\le t\le1$ is
$$
\partial_q\gamma_t=v\{\cos[(1-2t)\arctan k]e_q-\sin[(1-2t)\arctan k]e_r\}.
$$
Its half-turn antisymmetry closes the curve. Choose its center at the origin. Its speed equals the original $v$ and its tangent turning rate is strictly positive, since $1-3e>0$. Both given planar endpoints are recovered. With $F_x=L e_z$ its true angular second form is $N_t=(v^2+(1-2t)k')/v$, the linear interpolation of $N_+=(v^2+k')/v$ and $N_-=(v^2-k')/v$. Thus the complete waist second form of this angle path equals the matching convex interpolation of the endpoint second forms. The same statement holds for a sufficiently small high coefficient of order $m=2\bmod4$ with $k=\sum e_n(n-1/n)\sin nq$ and $\sum(n^2-1)|e_n|<1$.

There is quantitative control of the leading meridian curvature of this datum. If $Q=c x^2+O(x^4)$ at the waist, the explicit endpoint formulas give $F_\pm=\gamma_\pm+L x e_z+O(x^4)$, and
$$
F_{+,xx}=c x^2\left\{e_r-\sum_n(n^2-1)e_n(e_r\cos nq-e_q\sin nq/n)\right\}+O(x^4).
$$
The waist unit normal is $(-e_r-k e_q)/v$; hence $(B_0)_{xx}=-c x^2 N_-+O(x^4)$, $(B_0)_{xq}=O(x^3)$ and $K\det g=-c x^2 N_+N_-+O(x^4)$. The symmetric analytic waist development has $M=O(x^3)$: the Codazzi data at zero have $M=0$, the meridional Gauss row vanishes to order at least two, the connection terms on its evolution vanish at zero, and equatorial reflection makes $M$ odd. Therefore the coefficient of $x^2$ in its meridian second form is $-cN_+N_-/N_t$. The positive ratio is between the two original $N_\pm$ at each fixed material point.

Globally $\bar B_t=(1-t)B_0+tB_1$ already satisfies both Codazzi equations exactly. Its intrinsic Gauss source is
$$
S_t=K\det g-\det\bar B_t=t(1-t)\det(B_0-B_1).
$$
For a correction with entries $l,m,n$ the remaining scalar equation is $\bar N l-2\bar M m+\bar L n+ln-m^2=S_t$. This identity is regular even where the angular normal curvature vanishes.

## Frozen hemispherical collocation and the immutable consumers

Run 48693740121 at trigger `ceff3ac8e45a139aba85aae5c0f2f20da4b59568` used workflow `c1e840f1eaf42e04666de36a39af6e95afc44258` and the archived two-script package. The four original BVP words use cubic radial splines from $x=0$ to $10$ and cosine/sine orders $2j$ up to $j=5$ or $8$. They impose the true smooth-pole leading condition at the terminal radius $\exp(-10B)$ and solve both Codazzi rows and the full nonlinear Gauss equation. Two words free the higher waist turning harmonics while fixing its total turning and first material turning harmonic. At half time the quarter-turn matching is imposed on the shape; the remaining times can be reflected only for an actually accepted solution. The spatial audit develops physical position and frame then differentiates the actual positions in longitude. The nonrigid control uses the independent opposite endpoint shape on the initial metric.

| Word | Job | Artifact and original ZIP SHA256 | Half-time Gauss peak | Half-time direct Gram through $x=2$ | Half-time direct Gram through $x=10$ |
|---|---:|---|---:|---:|---:|
| 0 | 149675463148 | 16476623745, `c5dd7fcee08d580d890d50242b7019428d1448cdeccf4628a7beadac7fec8252` | 0.085253904 | 0.10962762 | 2634.0316 |
| 1 | 149675463759 | 16477523119, `4acb4816406252424c036a67af4029b01b6ba0d7918625b5c762e51611cfd3d5` | 0.080936399 | 0.15318533 | 2982.1136 |
| 2 | 149675463216 | 16478262002, `5012e5a6394c44620d37c434b953ad17a065647c82b103ef8bec3073d1314214` | 0.034768188 | 0.024053930 | 267.04847 |
| 3 | 149675463125 | 16478043475, `bd22c15cae03c89419e99c4db915151fd245f85f5af3b8a8ef5d48b111d37f79` | 0.029458259 | 0.030279604 | 58.984999 |
| 4 | 149675463257 | 16477288407, `074fac66c0968f38a0a19eb6dd89ff359783028d5df7a505c8750e593441f9fd` | frozen audit | frozen audit | frozen audit |
| 5 | 149675463308 | 16478185826, `398c81e84190f8024c2d2e54609e37e19d73cae8bddf37ea04eea3fdc84475cd` | frozen audit | frozen audit | frozen audit |
| 6 | 149675463312 | 16477888876, `088546a31b09095400e5c48b1a7b6a6427bd395e3dcdf80c5ecfef81e18fe9cd` | frozen audit | frozen audit | frozen audit |
| 7 | 149675463212 | 16476898336, `ab66be0db30633bc61ba12a759fbf577435acb1aa88eaf9732ac9d3dd9118e50` | frozen audit | frozen audit | frozen audit |

The independent opposite-endpoint control returned whole-domain physical position error $1.38\,10^{-10}$ on the finer evaluation and direct Gram below $4.94\,10^{-9}$. None of the four full physical continuation words passed. In particular the free, finer word reached half-time residual RMS $.0066653$ and direct Gram $.0302796$ up to $x=2$, then $58.985$ up to $x=10$. The finite ending radius and residuals do not define a closed isometric cap.

Words 4--7 independently consumed the four original two-mode waist ZIPs. They evaluated the explicit analytic derivatives of their original initial position wherever the frozen radial data supplied a latitude. Near $x=.4259,q=\pi/2$ the initial principal curvature norm was $4.08795$ by these diagnostics. The waist pair at $q=0,\pi$ already has initial distance $2(1+.332)$, so a verified point value above four would exclude the requested reach for this *specific* numerical spectral input. The true arbitrarily-small-perturbation existence family of R1678 has a different quantitative guarantee. The strict directed focal test, if certified, is a separate computation.
