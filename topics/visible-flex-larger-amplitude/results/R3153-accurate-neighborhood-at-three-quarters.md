# R3153. An additional accurate position at the native break and a certified neighborhood

On the R2698 sphere with its own metric $g'$, retain the complete last R3082 motion except within $2^{-21}$ of the new clock $3/4$. The additional position has relative spectral error below $.01$ ppb on the whole sphere. So does every position within $2^{-49}$ of the new clock. On $[0,1]$ the motion is continuous in spatial $C^2$, embedded, of reach above $.3307>.1D'_0$ and of relative spectral error below $30.48$ ppb. It retains the previous thirteen accurate positive positions, the R3085 closed arc and both amplitude bounds $\delta_{\rm mat}>.66289$, $\delta_{\rm E}>.06459$. This leaves the intervals between the accurate portions open.

## Physical maps

Use binary64 inputs as exact dyadics. Put $a=.735$, $b=.776$, $c=.703125$ and $t_0=T=3/4$. Write $P$ for R2151, $D_q=Y_q-P(q)$ for the displacements of the R2698 maps at $q=c,a,b$, and $A$ for the final 553104-column spatial field map. Put
$$
 v=(T-a)/(b-a),\quad p=v^3,\quad w=(v-p)h,\quad w_2=(v^2-p)h_2,
$$
where $h$ rounds $(b-a)/(a-c)$ to binary64 and $h_2$ rounds $h^2$ there. Use the actual position
$$
 F=P(t_0)-wD_c+(1+w-p)D_a+pD_b+A(wz_1+w_2z_2+Z_T).
$$
The correction is evaluated at the exact key $T$ in the archive. Array entries below are exact dyadics.

Use $z_1,z_2$ in artifact 16648516007 from [run 49004897867](https://github.com/Rogerhu12/math-research-public/actions/runs/49004897867) and $Z_T$ in artifact 16653138130 from [run 49049094523](https://github.com/Rogerhu12/math-research-public/actions/runs/49049094523) part 0. In each group the SHA-256 values are for ZIP, report and NPZ.

    154e750135e3e149780e9f5c4e091a882421320327009bce9ab1e6355a6a835d
    52eb1e87a97bf253063490b4a23cf981380709ae625e6983fc3b43d96838990d
    861b70f0d2fbe91b8362877c700fca3055e325ccf58be6a37cb7075b7e956817

    bb537fbbff63e5384b945bd1ffe8a8a9feb8e92e08ec779d64897021a126635b
    b2c7b289a49e381b19a74ca7ad605ba295baf4b3bdf2a736fe88a6e64bb0eb9d
    bd0b0b65516f971602fc16889b84e2a92183c912271a0b125dd3174eed697d4a

At $f=t_0\pm2^{-21}$ take the R2874 position $B(f)=Y_R(f)$ before transport. These times are outside the old R2878 supports. The relevant pieces use the R2586 degree-eight interior. Reconstruct its exact Lobatto weights by cosine sums, adding the secant of the endpoint displacements to the full $P(f)$. At time $(1-s)f+st_0$ put
$$
 M_s=(1-s)B(f)+sF,\qquad \rho=\min(1,s/(1-2^{-28})).
$$
Use R3058 projection and R3074 dilation at fraction $\rho$. Both operations agree with the old ones at $s=0$ and are identities on the terminal segment. The joins therefore agree exactly. The two fixed material waist marks stay fixed under projection by R3085. Before dilation their half-distance decreases in forward time with speed in $(.65065006,.65065018)$ by the affine law and direct ball evaluation at both ends. The scale derivative in physical time is below $.003$ by R3074, and the undilated half-distance is below one. The marked decrease persists on every join.

## Checks on the actual surfaces

Use R2698 at multiplier $10^{11}$ on $F$ with both signs. Also test $g-2\cdot10^9(dD)^T dD>0$ for $D=F-B(f)$ where $g$ is the original B initial metric. For this subtraction the full native and spectral fields enter with opposite signs, and the displacement rows on common grids are merged before taking coefficient sums. All tests use the union partition, both chart limits, the R2698 integer convolution with tangent mass below ten, radial tails below $5\cdot10^{-20}$, coefficient error at most $2^{-84}$ and the same $2\cdot10^{-5}$ reserve.

For the focal test use both signs at $k=3.02378$ on **every** straight chord $M_s$. With $s=(1+\cos\theta)/2$ the two cosine rows of each first and second derivative are those of $F-D/2,D/2$. Apply the R2778 three-variable test without a time tail. Spatial powers run through 24 with tail below $10^{-18}$ per harmonic, retaining the $6\cdot10^{-6}$ reserve after the three interpolation losses. In the last three columns bound the norms of $D,dD,d^2D$ by sums of absolute coefficients. For positive disk cells restore a factor at most midpoint over lower radius for each order of differentiation. Each row uses minima or upper bounds valid for **both** joins.

Clock | Chart | Cells | Signed Gram margin at center | Stretch | Curvature margin | Position | Differential | Hessian
---|---|---:|---:|---:|---:|---:|---:|---:
$.75$ | Shoulder | 1278 | $.000273$ | $.21735$ | $.00003245$ | $6.418\cdot10^{-7}$ | $.000006613$ | $.0006482$
$.75$ | Disk | 844 | $.00474$ | $.81765$ | $.24944$ | $1.393\cdot10^{-7}$ | $.000007661$ | $.006109$

Add these displacement and differential bounds to R2798 at each fixed $f$. Against $P(f)$ the three budgets are below $.00039,.00773,.00833$. Divide the latter two by $.22777,.86250$ respectively. The normal sine is below $.034$ and the normal distance below $.0341$, leaving a positive R2694 support surplus. This gives embedding and the required focal reduction. Projection leaves the image unchanged and dilation is at least one.

## Same metric through the joins

R2159 and R2798 bound $g'$ in the tested frames by $(1.554+.0077)^2<2.5$ on the shoulder and $((3.084+.0083)17/16)^2<11$ on the disk. The disk factor allows the angular column scaled by radius over cell midpoint, with the regular column at the pole. The signed margins divided by these bounds and multiplied by $.01$ therefore give a center price below $.01-10^{-6}$ ppb. Let $g_r$ be the metric of the straight initial change of fraction $r$. By R3026, $\|g_r-g_s\|_g\le(1/6000000+10^{-14})|r-s|$. For $1-s\le 2^{-28}$ the transport fraction is one. The quadratic identity for the segment, the $16.2$ ppb B endpoint bound and the signed difference test give a price relative to $g'$ below
$$
 .01-10^{-6}+200\cdot2^{-28}<.01
$$
in ppb. Indeed the other endpoint costs less than $185$ ppb against $g'$ by the same B and reference bounds, and the quadratic term adds below $.501(1-s)$ ppb. This proves the stated closed intervals without changing the speed law there.

Elsewhere $|\rho-s|\le 2^{-28}$. Against $g_\rho$ the R3026 bound before transport is at most
$$
 \frac{16.2(1-s)+.011s+.501s(1-s)+168\cdot2^{-28}}{1-1/6000000-10^{-14}}<16.201
$$
in ppb. The R3074 cost is below $14.271$ ppb. Multiplying ratios proves the full-motion bound. The modifications also preserve both rows of R3082 if applied at every level since all their lower witnesses are elsewhere.

[Shoulder source](https://github.com/Rogerhu12/math-research-public/commit/de4805db864467a80997b2cbff512ac593bf0726), [run 49064691835](https://github.com/Rogerhu12/math-research-public/actions/runs/49064691835) part 0. [Disk source](https://github.com/Rogerhu12/math-research-public/commit/186f309d3e98022a49d5f60451214bb90e7f9689), [run 49061456819](https://github.com/Rogerhu12/math-research-public/actions/runs/49061456819) part 1 only. The disk job omits the marker evaluation. Report SHA-256 in table order

    43e7b3fbf9be6543c26e4228e14e8922721ba90cdc8547298b18027a126b3c9c
    9aed218905a328b8079f34dd65d5f671613a10c5219b39eb6e902cc5e98f476c
