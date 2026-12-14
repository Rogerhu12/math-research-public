# R3664. A strict decrease on the entire final interval

R3632 against the same pressure metric costs below $1.369$ ppb on 61. Thus the actual peak there drops by more than $.128$ from R3532 by R3576. This comparison does not yet cover the remaining times.

Use R3600 with R3632's seven interior additions and the two affine endpoints. On each eighth take twelve time Lobatto samples and the R3580 cosine transform, exact through degree $8+3=11$. Replace $.006,2200$ in $C$ by $.007,2300$. The maxima of $C$ by strip index modulo three are below $.87565,.87398,.87423$ on $298+297+297$ strips in [49219769832](https://github.com/Rogerhu12/math-research-public/actions/runs/49219769832), with tails below $1.385\cdot10^{-8}$. By R3454 and R3580, $(.493+.87565)/(1-2.2\cdot10^{-9})<1.369$.

For native endpoint jets $p,f,k$ and $q,g,l$ on width $h$, put
$$
 v=(q-p)/h-f-hk/2,\quad r=g-f-hk,\quad s=h(l-k).
$$
Use the quintic Hermite position coefficients $p$ followed by $h$ times
$$
 (f,hk/2,10v-4r+s/2,-15v+7r-s,6v-3r+s/2).
$$
With jets below 100, divided difference below 4 and $h<1$, the absolute evaluation masses of $v,r,s$ are below $155,301,201$, so the five entries have total below 9700. Differentiating in both variables costs mass below $300000$ per harmonic component including frequency at most 25. Up to 24 extended roundings per path cost below
$$
 25\cdot 2^{-63}\cdot300000\cdot100\cdot78<6.4\cdot10^{-9}
$$
by absolute time weight sum below 100 and $26\cdot3$ components. Local radial substitution has absolute coefficient sum at most one per power. Its matrix product and the temporal one have checked absolute mass below 400 per derivative column. Thus rounded Arb tables (relative $2^{-52}$ plus absolute $2^{-120}$), contractions and final conversion cost below $10^{-11}$. For the extra quintics use the same Arb rounding on the value and first derivative de Boor matrices and controls. At checked mass below 1000 over all layers including frequency, time amplification below 18 by the nine-row transform and fewer than 100 roundings per path, charge $5\cdot10^{-10}$. Including R3600 allow $2\cdot10^{-8}$ per tangent matrix excluding the measured tail.

The nine pressure weights have absolute sum below 4.51. Indeed $B_1,B_7$ are second differences of norm at most four in absolute sum, hence all internal rows have norm at most twelve by diagonal dominance, and outer rows at most twenty. For fractional time $u$ the two second derivative weights have combined magnitude $u(1-u)/2$ by integrating the linear second derivative. Add two for the affine interpolation of the interior data and of the endpoints. Thus with R3516 allowances below $2\cdot10^{-10}$ per field the moving differential error in nanounits is below $8\cdot10^{-6}$ by R3580. Keep R3600's initial allowance and norm 1050 by R3632. Mixed sample errors as time polynomials cost below
$$
 2(1.57\cdot9.7\cdot10^{-6}+2100\cdot2\cdot10^{-8})+10^{-7}<.000116.
$$
Time rows at nodes cost below $10^{-12}$ per weight by the above cubic masses and $|T_i'|\le64$ with recurrence amplification at most nine by second-kind polynomials. Thus mixed product assembly adds below $.000001$ at tangent mass 620 and raw increment norms below 2100 by subtracting the affine field. Cosine interpolation amplifies this by less than five by orthogonality. Allow $.00014$ including transform arithmetic (under 100 roundings on entry mass 100). R3580 spatial interpolation on each unit direction costs below $.0042$. For $G$ even $2\cdot10^{-7}$ including the measured tangent tail, times 30 for interpolation and two for the multiplier, fits $.000013$. The mixed tail uses $2200\,\mathrm{tail}$. R3600's remaining losses including $.00111$ quadratic fit the reserve.

SHA-256 in part order

    7f946e47a343cd48bddc5236f810ff2f9e32b3d3e50386804d9d31f808373cdd
    86dd36b65a0a76fa5f33c1d99d7b386c48b0c30770b3a8b7221654ed14572024
    307f5b74716c4b3baedaa907d8fde0e5880fc096fdd171b766ca29b7f4d3318b
