# R3179. Eleven refined B intervals with continuous reach and the old peak interval below 1.496067 ppb

**Proved.** On the fixed B input of R3006 there is a refinement $Y_*$ of $Y_R$ on $[0,1]$, continuous into spatial $C^2$. It increases both the material band and the temporal order on eleven pieces, including changes at $.697,.703125$. It preserves the initial map, the final map and the five R2862 meshes at $t=i/4$. For every continuous $s:[0,1]\to[0,1]$ the path $Y_R+s(Y_*-Y_R)$ consists of embeddings with
$$
 D_0<3.306938,\quad \operatorname{reach}>.3307>.1D_0,\quad
 \delta_{\rm mat}>.66289>.2D_0,\quad \delta_E>.06459 .
$$
For $s=1$, on the **entire** piece 13 from the stored $.622$ to the stored $2/3$,
$$
 1.20 < 10^9\max_{t,p,g_B(v,v)=1}\big||dY_*(t)v|^2-1\big| < 1.496067.
$$
The decrease on this interval is greater than $1.6074$ ppb by R3107. The fifteen unchanged intervals remain below $.84$ ppb by R3203. This result leaves the metric upper bounds on the other ten changed intervals separate. It excludes the final $.01$ ppb target for this particular motion.

**A single polynomial correction on each piece.** Write $u$ for normalized affine time and $I_j$ for polynomial interpolation at $(1-\cos(i\pi/j))/2$, $0\le i\le j$. Use $h=16$ on 8 and 13, $h=8$ on all other pieces. Use precisely the first position increments $V$ of R3099 and [R3103](../notes/2026-12-13-eleven-b-intervals.md), with dyadic coefficients, their archived knot arrays and the pole and sewing convention of R2546. If $S_{2h}$ denotes not-a-knot cubic interpolation at the $2h+1$ abscissae, take the actual trajectory
$$
 Y_*(t)=Y_R(t)+I_{4h}\big[S_{2h}[V]\big](u).
$$
The old denominator stays in $Y_R$ only. Here $I_{4h}$ is applied to the Cartesian fields, before taking derivatives or forming Grams. The cubic specifies values in the extra odd slots. Its behavior between the new slots does not enter any bound. Every nonzero alteration at a shared knot uses exactly the same two-sided vector. The exterior positions and initial metric stay fixed. For pieces 3–5, 14–16, 21 and 25 use the first updates of artifacts 16654831295, 16656934478 and 16658014779 respectively. For 8–9 and 13 use 16653328131 and 16653247474.

**Clocks.** Let $d$ be the R2618 fine degree for the given interval, $b=16$ on the two rational pieces and zero otherwise. Set
$$
 n=2\big(\max(4h,d)+b\big),\qquad N=\lceil 12n/5\rceil .
$$
Use $N+1$ cosine times on ordinary pieces. On 8 and 13 take the same outer polynomial $q$ of R2686 for fit 3. Write $u=(1-\cos\theta)/2$. The program first proposes angles with binary64 arithmetic. It then verifies their ordering and tests at every angle that
$$
 e^{i(n\theta_j-jn\pi/N)}\overline{q(e^{i\theta_j})}^{\,4}
$$
has positive real part and absolute imaginary part less than $10^{-6}$ times this real part. Use exact endpoints and the proposed interior dyadics. The lift argument of R2686 applies since $0<n\pi/N<\pi$, and the same factorization error applies. Thus the time norming cost for degree $n$ over $D^2$ is at most
$$
 \sec(n\pi/(2N)+10^{-6})\left(\frac{1+10^{-7}}{1-10^{-7}}\right)^2<1.262 .
$$
Indeed, after just the R2618 substitution for the R2151 derivative, the squared length minus one on any fixed unit tangent has exactly this denominator and numerator degree at most $n$. The secant times $D$ costs at most $b+1$ in the derivative numerator.

**Materials and rounding.** Form the full transformed Gram difference of R3111 on the common radial partition enlarged by the new knots. The new 66-slot band has maximal frequency 131. With $W$, the angular degree is at most 294. Use the two approximations of R3203, once for the mixed terms and once for the purely spectral quadratic term. The following estimates require combined spectral entry masses below $.03$ at all test times including zero. Use correction row masses below $.0131$ with absolute clock sum below 49. The native row bounds are $3.01,10.01$ in chart order. Consequently the Frobenius bounds for the nonspectral portion are $9,27$ and those for $W$ are $4.82,2.01$. With these numbers the R3203 tail argument still pays below $2\cdot10^{-12}$ for a transformed Gram difference. The cleared radial degree is at most 34. With $112$ radial cosine intervals and $432$ equal angle intervals per quadrant, the spatial factor before undoing the disk multiplier is
$$
 \sec(34\pi/224)\sec(294\pi/1728)<1.32.
$$

Write $u_0=2^{-53}$. The three correcting contractions cost at most $3(52+6+132)49(.0131)u_0<4.1\cdot10^{-14}$ per raw tangent entry. Allow $1.3\cdot10^{-13}$ for correction exports and the sums of layers. Indeed at most seven terms per control including coefficient exports cost at most $49\cdot7(.251)\cdot10u_0$, and the clock and spatial table exports add less than $2\cdot10^{-15}$. The native and spectral calculations on the shoulder cost at most $[343(3.01)+18960(.008)]u_0$ by R3111 and R3203. The total raw shoulder entry error including additions is below $3.3\cdot10^{-13}$. On the disk retain $8\cdot10^{-13}$ by R3111 with these same changes to the correction terms. The raw tangent Frobenius bounds are $10,28$. At a cost $2\cdot10^{-14}$ for $W$ in Frobenius norm, transformed tangent errors including short arithmetic are below $4.3\cdot10^{-12},1.1\cdot10^{-11}$.

At the grid points the measured initial defect and Gram difference first bound both transformed tangent operator norms by $1.1$, with room for these errors. The short Gram arithmetic of R3111 then gives total grid costs for the transformed difference below $2\cdot10^{-11},5\cdot10^{-11}$ respectively. Apply spatial norming to both truncated forms, restore the two spectral terms and divide by the resulting lower initial Gram bound. All initial defects after extension are below $.10$. The actual nodal lengths on a unit material vector are below $1.000001$ by the spatial result. The substituted lengths are below $1.000001$ everywhere by the time bound before restoring the R2151 derivative. Thus each change costs below $2.01\cdot10^{-13}$ as in R3111.

In the notation of R3203 the entire piece therefore has price, in ppb, below
$$
 1.262\left(\frac{1.32 b(m+d)+.002}{1-1.32 b(k+2\cdot10^{-7})}+.000201\right)+.000201,
$$
with $(b,d)=(1,.023)$ on the shoulder and $(1.266,.055)$ on the disk. The two grid reserves include the change to the two approximations of R3203.

**Piece 13.** The first pair of reports completed all 981 and 652 cells of piece 13 before the run stopped on an export test for the next piece. For 13 the measured maxima $(m,k)$ are bounded above by $(1.234087,.013412),(.095126,.022334)$ in chart order. In addition $m>1.234086$ on the shoulder. The disk is therefore below $.34$ ppb. Keep those complete reports for 13 only.

On that shoulder one can use $d=.013$ in both runs. The bounds on native mass, single spectral mass, correction row, clock sum and $W$ become $1.91,.008,.0131,7,4.70$. Thus the native and spectral entry cost is below $[343(1.91)+18960(.008)]2^{-53}$, and the correction cost including exports is below $2.5\cdot10^{-14}$. The raw entry error including addition is below $1.25\cdot10^{-13}$ and the raw Frobenius norm below six. The transformed tangent error is below $1.8\cdot10^{-12}$ and the Gram difference error below $10^{-11}$. This gives also the lower bound
$$
 E_*\ge\frac{1.234086-.013}{1+.013412+2\cdot10^{-7}}>1.20
$$
in ppb by using the maximizing unit direction of the measured symmetric matrix as a test after applying $W$.

Retain all cells whose previous price with this $d$ is at most $1.498$ ppb. On the others repeat the same phase check with $N=6n=960$ and reduce the time multiplier to $1.036$. At each time let $m_6$ be the maximum after applying $H_{.254}$ of R3138 to the measured Gram difference successively in both mesh variables with the same reflections. The product of the two constant-denominator factors for six nodes is
$$
 \left(1-\frac5{1024}(34\pi/112)^6\right)^{-1}
 \left(1-\frac5{1024}(294\pi/864)^6\right)^{-1}<1.013.
$$
Here the angular step is $\pi/864$ because 432 intervals cover a quadrant. Use the smaller of $1.32(m+.013)$ and $1.013(m_6+4.066\cdot.013)$ before adding $.002$ in the numerator. Indeed $2.016^2<4.066$, leaving room for the filter arithmetic on values below $10^{-8}$ in absolute units. This minimization is local in time and cell. Take the maximum before applying the time multiplier.

[First run](https://github.com/Rogerhu12/math-research-public/actions/runs/49063199513) and [source](https://github.com/Rogerhu12/math-research-public/commit/a3930d1a59192ee84b2e31a4f999383ed9cae1fb), reports for 13 in chart order

```
9338b21ca05b8a17d4dbd2490413a2256e0e4df79d3445ac84afefa0b58b7e21
2d0f04b468b22c60fda38af61c8ec2eec6e4177b3addbe0a6e5d5ace677b12b8
```

[Selected cells](https://github.com/Rogerhu12/math-research-public/actions/runs/49074826283) and [source](https://github.com/Rogerhu12/math-research-public/commit/a9e6c2ef7dba53942c01bd91f4ee6117037304b7).

The selected check covered 214 cells. See the ACTIVE_PRICE lines. Its upper prices are all below $1.38$ ppb. The remaining 767 cells have maximum upper price $1.496066703$ rounded up. This leaves more than $2\cdot 10^{-7}$ ppb slack for the short positive arithmetic on the price itself, which uses fewer than 100 operations and denominators above $.90$. Selected report SHA-256

```
5b2f0dcac70669e72ec06e1160e43341b9c5ca77f9a7d590dd71d7daa37178db
```

**The added position and jets.** The new term is a time polynomial. Apply the R2778 cosine transform at order $4h$ to the cubic values on its cosine grid, in 640-bit arithmetic. This gives a coefficient matrix $R$ with a column for each nonzero field $V_j$ and column absolute sums below 15. At each spatial spline control of $V_j$ sum the absolute trigonometric coefficients over all three components and modes. Let $D_j$ be the largest of these sums in the chart after the R2546 sewing and pole repairs. By positivity of the spline basis and the cosine bound one, the new term has position norm at most
$$
 \sum_j D_j\sum_i|R_{ij}|.
$$
The computation rounds $D_j$ outward and adds $2^{-42}$ to each exported column sum.

On each common radial cell take the R2710 jet coefficients of each new field. They have radial degree at most five, including the exact divisions at the origin and the factors $r/c,(r/c)^2$ in positive disk cells centered at $c$. Multiply by the same $R$, then take componentwise absolute sums over time, radius and angle. Combine by the Frobenius norm counting the mixed Hessian square twice and inflate by $1+10^{-7}$ adding $10^{-8}$. When bounding the added tangent and Hessian in unscaled frames multiply the disk results by $17/16$ and $(17/16)^2$ respectively.

**Curvature of the actual sum.** Before taking the norm in the preceding step, add these signed jet polynomials to the R2778 expansion of the polynomial motion $Y_{16}$. Retain the R2850 global spectral conversion. Raise the angular length from 124 to 132 and extend the time array by zeros where the new term has higher degree. For pieces 8 and 13 apply the R2826 rational hull correction in addition. That hull has the same fifteen inputs and denominator as before, since the added field occurs on both the polynomial and rational sides. Compute every perturbation charge using the new local bounds on the **sum**. Test $3.02378 U^TU\pm n\cdot H$ over the full cells in the three variables of R2778.

For clarity the new contraction uses at most 33 terms, with absolute jet coefficient sums below one per component of a new field. Export and product errors for this contraction summed over all resulting coefficients of one component are below
$$
 33\cdot15(3\cdot33+10)2^{-53}+10^{-23}<6.1\cdot10^{-12}.
$$
This also justifies the inflation in the preceding paragraph. The old R2850 control contraction costs below $3\cdot10^{-11}$ per component. The new positive mass sums have fewer than 600,000 entries per component, so the $10^{-9}$ relative plus $10^{-8}$ absolute allowances remain sufficient. With the final angle contraction of length 132 the three grid contractions of R2778 cost below $7\cdot10^{-12}$ on the tangent and $5\cdot10^{-11}$ on the Hessian by the mass thresholds 40 and 300. Thus allowing $3\cdot10^{-10}$ and $4\cdot10^{-8}$ in total respectively covers all conversions, additions, truncations and evaluations. The normal loss is below $3.1\cdot10^{-10}/.19$ when the local singular bound after the rational subtraction is above $.19$. Even multiplied by 301 this leaves room for the Gram, Hessian and short arithmetic in the $6\cdot10^{-6}$ margin reserve.

**Global tube.** The estimates above bound each added position by $.0005$, each unscaled shoulder tangent change by $.0019$ and each disk tangent change by $.026$. Combining R2742 with R2159 as in R2694, the positional departure from R2151 is below $.00088$ and the sine of the normal angle on the straight homotopy is bounded by
$$
 \max\{.0096/.22777,.0343/.86250\}<.0422.
$$
The normals remain consistently oriented and differ by less than $.0423$. Since
$$
 .11476-.00088-(1.987947+2\cdot.3308)\,.0423>0,
$$
R2694 gives embeddings and the reduction to focal radius. This gives reach at least $\min(.3308,1/3.02378)>.3307$. The R3006 endpoint displacements persist by exact equality of the endpoint maps.

For each of the eleven pieces both curvature signs pass on all 981 shoulder and 652 disk cells. Here are lower bounds from the R2778 calculation in the scaled frame, followed by upper bounds for the new term alone. The singular column is for the polynomial part before subtracting the rational tangent perturbation, which is below $.000025$. The margin is **after** the full perturbation charge.

Chart | Singular | Margin | Position | Tangent | Hessian
---|---:|---:|---:|---:|---:
Shoulder | .20829 | .00000252 | $4.36\cdot10^{-7}$ | $1.684\cdot10^{-6}$ | .000765
Disk | .81762 | .0006249 | $1.49\cdot10^{-7}$ | $1.044\cdot10^{-6}$ | .003475

**Mixing in material coordinates.** Use the normal interpolation argument of R2830. Let $V=Y_*-Y_R$. For every continuous $s:[0,1]\to[0,1]$ use $A_s=Y_R+sV$, with $s$ independent of the material point. The global tube reduction above still applies. Write $p,q$ for the bounds on added tangent and Hessian in ordinary constant local frames at a test point (choosing the regular polar frame by a linear change at the point). Use $H$ for a common bound on the two full Hessians. If every $A_s$ has lower stretch $\sigma$, then with $r=p/\sigma$, the unit normal has $|n'_s|\le r$ and $|n''_s|\le\sqrt5 r^2$. Indeed differentiate $n_s\cdot dA_s=0$ twice and use $n_s\cdot n_s''=-|n_s'|^2$. The tangential part of $n_s''$ is bounded by $2r^2$.

For $k=3.02378$ the difference between the signed test $k(dA_s)^T dA_s\pm n_s\cdot d^2A_s$ and the linear interpolation of the two passing tests costs at most
$$
 s(1-s)\left(kp^2+rq+\tfrac{\sqrt5}2 r^2 H\right).
$$
The three terms are the Gram variance, the product of the two first differences, and the linear-interpolation remainder for the normal multiplied by the current Hessian. Thus
$$
 kp^2+rq+\tfrac{\sqrt5}2r^2H <4\cdot10^{-4}\sigma^2
$$
suffices for both signs at $3.02388$, hence for reach above $.3307$. This calculation applies also at the polar limit.

Finally write $E_R,E_*$ for the actual whole-motion errors in ppb and $Q=10^9\sup_{g_B(v,v)=1}|dV(v)|^2$. For constant $s$ the whole-motion error is at most
$$
 E_R-s(E_R-E_*-Q)-s^2 Q
$$
by the signed Gram identity. For varying $s$ the same estimate applies pointwise with the corresponding local costs before taking the maximum.

On all eleven pieces take $p=1.69\cdot10^{-6}$ and $q=.004$, including undoing the disk scaling. Take $H=400$ since the polynomial mass is below 300, the rational Hessian perturbation below $.001$ and the scaling costs at most $(17/16)^2$. This covers the old position as well by the bound on $q$. Use $\sigma=.199$ by R2159 and the preceding tube comparison. The displayed curvature test passes, using the original endpoint curvature bound of R3006 and its component tests. Finally $Q<.057$ by the initial lower stretch $.22477$ from R2159 and the R2506 initial change. The fifteen unaltered pieces require no mixing test.

**Curvature reports.** [Pieces 13, 8, 9, 3, 4, 5](https://github.com/Rogerhu12/math-research-public/actions/runs/49063750102) and [source](https://github.com/Rogerhu12/math-research-public/commit/821e404ee73e918ee28dbdbda48c7c65deb9243a), [pieces 14, 15, 16, 21, 25](https://github.com/Rogerhu12/math-research-public/actions/runs/49072489051) and [source](https://github.com/Rogerhu12/math-research-public/commit/ea0e8626bcdf1c9459ae369b68fb21464917d6f9). SHA-256 by group, then chart in table order, then piece as listed

```
10654dee6963eecfe2888b5d14af775f54ae229f1811cd6aeccbe423f9690525
cb01cdb72cd1483d89c978154dd7a9e3d221bf005dc2358466753fc689d0c12e
4a132c9f8674775b6c1d0a7c712bf52e73107d05f7e8b9854f36afdfd754506a
db1f16d860cba518ef43bce95a63c091c3b6a2cf6b86cba2d9e6f60d9241c7c1
9dcafd9a4cf0a225c3bb6daff9faf99fd29da79147644f5fdf1ba4a154d4e90c
e94965b3fbe9cfed001a9295812dc5344aadfe59cd3126094ff99f30f1b5ce8c
9c21ad4e73750e3b65fa258a144c1ff4f67abab275a93de4ba35207b78ecebbb
009f5bcd3f3c7b03507b947120cbc24ad4b223a5fe8a3d3ad15ac0e4d271de64
bb1fa69c0a73cadb991b3b51d71d817e01a32692879d5379f99d4dcde81acf4d
7f814f74dd56fc11a508099c589f6aa1d7670d33000b05c818393bfb66e8ea0e
89610f0516511e61e8217993edec5a74d5a7511abea5cac68da78f78517e7270
2d02343043d768c99782a22492bba5cbdd0485aa953889b546d325994b6b3a67
6358d4959885c7c811332b90bbb577eb1a5832803ed06febf59e32482fe30234
89b29ae604f4498a7cf62f14f64ad448bd5805a812949560cb67bc5a394a4f06
4eb2f9cfe3018bf13aaa88fe839af0516a57f7d11ad445a24034df17c8ca531e
f2635dd8c6c87beb46a18f74aa9f7b9f6e592cfedb908b984eccbe6c8468dc2f
bbf8207c106a6d2a211be27b8a15dad2f6beb32f9b4500bb5c7df80bc1251e9b
6fc4e645cdcdb8647643112371fa3ffe3d31990257e95e57c790f90a340c4357
dc3ac279e917c7cbbd2fc30e98a7a6c2f99d7445be92648bac46b1669c3a396a
8899ccbbdefc1ffe91536b04c3608ba7ae84c61923ae6d4d41a057402542abb2
53e35e2686c126d5cc8fc8e867ed91d20820d028f4fc764b8d67face35a58623
a1aa74ea6aa3cdf1f44c701e4640f0ba87986dcb0362690c21c551fb691533c2
```
