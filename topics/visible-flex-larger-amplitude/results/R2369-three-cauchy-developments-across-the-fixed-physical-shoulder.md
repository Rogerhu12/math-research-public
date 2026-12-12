# R2369. Three discrete Cauchy developments across a positive material width at seven fixed phases

**Reproducible numerical result.** The normalized R2151 waist data of [R2365](R2365-an-exact-circular-waist-collar-through-three-quarters-of-the-fixed-motion.md) were developed towards the rim of the actual shoulder at $t=0,7/512,5/256,1/4,1/2,3/4,1$. All three angular and radial resolutions reached $x=1.6$ from the reflecting waist. The worst independently sampled spectral Gram errors on the entire developed prefix decreased as follows. The metric and motion data were identical in all these tests.

| Angular nodes | Uniform steps over $[0,3.2]$ | Peak through $x=1.6$ over all seven phases |
|---:|---:|---:|
| 192 | 480 | $2.709726\cdot 10^{-6}$ |
| 288 | 800 | $3.628352\cdot 10^{-7}$ |
| 384 | 1,280 | $5.579523\cdot 10^{-8}$ |

At the finest resolution the seven independent curvature maxima on that prefix, in the same time order, were $3.008695,2.985086,2.974749,2.506715,1.894618,2.442240,3.010142$ (rounded up). On that resolution the march stopped at $x=2.2600,2.1650,2.1575,2.1450,2.0500,1.9875,1.9375$ respectively. The angular second form of the current numerical position no longer passed the noncharacteristic check. This did not establish an analytic obstruction to continuation. The data also do not enclose all spatial points or intermediate times.

### Physical positions being tested

The target connection and Gaussian numerator come from the actual initial shoulder $P$. Differentiate its frozen initial coefficient matrices and native shoulder jets at the physical material point. With $g_*=P^*e$ write $G^1=\Gamma^x_{xx}$, $G^2=\Gamma^q_{xx}$, $C=K_{g_*}\det g_*$. Start from the physical closed curve with $\beta'_t=s_0\gamma'_t/s_t$ and $Y_x=A_0 e_3$. The additive constant is the mean-zero planar primitive. In material coordinates the solver uses
$$
 n=\frac{Y_x\times Y_q}{|Y_x\times Y_q|},\quad
 N=n\cdot Y_{qq},\quad M=n\cdot Y_{xq},\quad
 Y_{xx}=G^1Y_x+G^2Y_q+\frac{C+M^2}{N}n .
$$
This is the physical Gauss equation together with the two initial-metric tangential connection components. A periodic Fourier derivative retaining modes through one third of the angular count is used on the position and radial derivative, with classical four-stage Runge–Kutta in $x$. On each radial step use the endpoint position, radial velocity and acceleration for a quintic Hermite position polynomial. The audit calculates its actual first and second derivatives at radial fraction $.371$ and at an independent staggered grid with 17 more longitudes. It forms the two eigenvalues relative to the actual initial Gram and the maximum absolute normal curvature of the same reconstructed position.

At every listed time the maximum spectral error had already been seen in the first reported radial prefix. Even the exactly known initial section exhibited the same radial-step loss. This motivates evolving $Y-F_t$ while adding the available physical jets of $F_t$ analytically. The table concerns these direct developments only.

### Reproduction

[Immutable solver and parameters](https://github.com/Rogerhu12/math-research-public/blob/842178e4500da55a20f173740c154087c1a0771b/.github/workflows/larger-6b811939-spatial-four-fans-1661.yml) · [Public run 48912166730](https://github.com/Rogerhu12/math-research-public/actions/runs/48912166730). The three jobs were 150430034491, 150430034715 and 150430034824. The SHA-256 digests of their uncompressed JSON reports are:

~~~text
4ac475e4ef68957218ec35034f4f71a32d30316ec37a6611c03868aca6e5a275
7aac66b7c28b297643362f83d42caec96aba5e01a14bf49c3551670e43385969
1b4fabb6d7a35ff18cf1af39a9b540115ccd2ea2da0c6f91f1dd75493a67fd6a
~~~
