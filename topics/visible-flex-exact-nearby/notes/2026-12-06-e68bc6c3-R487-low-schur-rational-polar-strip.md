# Wider true polar charts from the frozen rational physical Dirichlet data

On the entire real constant shooting interval of the final physical R497 scalar, $v_b+c$, $|c|\le10^{-8}$, the two genuine R484 cap solutions extend to the complete material angular weights **1.01325 in the south** and **1.0205 in the north**. These are weights per Fourier index $j$ for $\cos(3j\theta)$, valid with the supremum over the whole true half-cylinder *inside* the sum. The earlier physical $1.01$ bounds remain the tighter ones on the real axis.

The observation uses only the previously measured two norm sums, the finite angular degree of the actual endpoint traces and the rational Möbius substitution. No new solve or new sampling of the trial is used. The resulting outward Dirichlet bounds at the wider weights, in the same order, are $\|T\|<.002888048,.002362527$. Both lie inside the actual $.00296745$ chart. The full shifted $H^{1/2}\to H^{-1/2}$ conormal errors relative to $a_*|D_\theta|$ on the resulting complex strips are below $.000830809,.000418895$. The raw conversion coefficients $(m,n)$ have weighted sums below $(.000021503,.000011432)$ and $(.000018479,.000007231)$.

## Continuing the two measured rational functions

For a real even finite Möbius polynomial of degree $d\le96$, let $f_+(z)=\sum_{j\ge1}f_jz^j$ be the generating function for its **physical cosine amplitudes**. Under the true warp $b=.43$ (its specified binary64 value), each input $\cos(ky)$ contributes
$$
 \left(\frac{z-b}{1-bz}\right)^k-(-b)^k
$$
to $f_+$. Indeed the reflected mean-free part has only negative physical Fourier powers, and the two factors of $1/2$ cancel on converting the positive complex coefficients back to cosine amplitudes. This is a rational function bounded at infinity with its sole possible finite pole at $1/b$. Applying $z\partial_z$ increases the pole order by at most one and preserves boundedness at infinity. Consequently the following two generating functions have the same pole of order at most $D=98$ and are bounded at infinity:

1. The normalized cap input $T_j=3j(u-3j)v_j/(w\rho d_0(c))$.
2. The sine amplitudes of $\partial_\theta(p_b^\circ-|D_\theta|v_b^\circ)$, with outward $p_b$ at the selected end. These are signed multiples of $3j(p_{b,j}-3jv_{b,j})$, and are independent of the constant shift.

For such a generating function, put $r=1.01$, $r<R<U<1/b$, $B_U=(U-br^2)/(r(1-bU))$. In the exterior disk the quotient by $[(z-br^2)/(r(1-bz))]^D$ is bounded and holomorphic, with removable singularities at $1/b$ and infinity, and the dividing factor has modulus one at $|z|=r$. The maximum principle therefore gives $\sup_{|z|=U}|f(z)|\le B_U^D\|f\|_{\ell^1_r}$. At fixed radius $U$, the modulus of that factor attains its maximum on the positive real axis; differentiating its squared modulus as a function of the angular cosine gives the sign of $(U^2-r^2)(1-b^2r^2)>0$.

Split at an integer $M$ and use Parseval and Cauchy--Schwarz beyond it. The complete coefficient extension is
$$
 \|f\|_{\ell^1_R}\le\left[(R/r)^M+
 {B_U^D(R/U)^{M+1}\over\sqrt{1-(R/U)^2}}\right]\|f\|_{\ell^1_r}.
$$
With $(R,U,M)=(1.01325,1.332,276)$ or $(1.0205,1.297,270)$, the finite constants are below $2.445064,16.934342$. For the numerator involving large powers the integer calculation first pairs $B_U$ with $(R/U)^2$ in each of the $D$ factors. The actual scalar input on the shooting interval already had norm below $.001181175,.000139511$ at weight $r$. This proves the chart claim and the R478 $.007$ ball is strictly invariant at the new weight.

For the second rational function the original full angular mismatch charge in run 47668527864 contains **both** its measured sum and $w\rho|d_0(0)|E_{\rm old}$ with $E_{\rm old}\ge .042347x_{\rm old}$. Subtract precisely the latter's lower budget, including the actual cap length scale, from the old upper charge. The resulting original weighted norms are below $7.137\,10^{-11},3.289\,10^{-13}$ respectively. After the extension their bounds are $1.745\,10^{-10},5.569\,10^{-12}$. The nonlinear cap calculation now uses the new chart radius $r_c=.007$ and enlarged $x$ in its exact comparison with $|D_\theta|v^\circ$. It gives
$$
 \|\partial_\theta(p_b-p_c)\|_R
 \le \|\partial_\theta(p_b^\circ-|D_\theta|v^\circ)\|_R+
 w\rho |d_0|[b_*+.000343201x(1+2x+1.401 b_*)],
 \qquad b_*=r_c^2/(1-r_c)+e_*r_c .
$$
The unweighted mean gap remains bounded by its old signed full norm plus the certified mean shift; the new derivative gap divided by three pays the remaining angular value. Applying the full Poisson and conormal calculations gives the stated uniform analytic-operator results.

## Separated physical outputs at the final base

Use the same opposite strip translates for the true cap and its adjoint as in R496, using its actual wider $R$, $g=n+1-m$ and the inward strip loss $1/(2g)$ for multiplication. The directed [receipt](2026-12-06-e68bc6c3-R487-low-schur-rational-polar-strip-receipt.json) lists the two separate cap terms. For $m=46$ at the unchanged base $c=0$, add the greater cap term to the existing complete annular bare and exact zero-nodal-meridian terms on the common low grids. For $n=2048$ the complete weak bound is $1.168\,10^{-12}$, the one-loss bound $7.178\,10^{-9}$, the product $8.379\,10^{-21}$. For $n=4096$ the three bounds are $3.598\,10^{-25}$, $4.423\,10^{-21}$ and $1.592\,10^{-45}$. These statements estimate separation between the specified physical indices. The angular indices between the retained head and the distant outputs still occur in the full mixed problem.

[Whole-interval polar proof and exact Poisson pairing](2026-12-06-e68bc6c3-R487-low-schur-poisson-polar-harmonics.md) · [Full measured conormal charge](2026-12-06-e68bc6c3-R487-low-schur-cap-trial-flux-interface.mjs) · [Whole-interval R484 input](2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md) · [Actual common-node annular feedback terms](2026-12-06-e68bc6c3-R487-low-schur-common-low-knots-receipt.json) · [Directed rational continuation](2026-12-06-e68bc6c3-R487-low-schur-rational-polar-strip.mjs)
## The measured first physical harmonic gives two substantially larger true caps

The original strict final [R494 two-cut receipt](2026-12-06-e68bc6c3-amplitude-R489-C4-directed-geometry-receipt.json) also records the signed first physical cosine amplitude of each actual endpoint trace. Using this existing information, the complete true R484 weights on the entire same constant path improve to **1.065 south** and **1.10 north**. Their real raw cap graphs now cost only **$.000111732,.000018438$** relative to the fixed core references of the Poisson-cap proof. The latter bounds apply to the entire physical $H^{1/2}\to H^{-1/2}$ maps, independently of any angular or radial truncation.

The R494 trace kernel reports physical first cosine coefficients $.00000013722270060962585$ and $.000000002910069697835544$. In its 1074-bit inward integer representation the inspector for a signed coefficient is $\mathrm{Number}(L_1\mathbin{\gg}674)/2^{400}$. Its absolute downward truncation error is below $2^{-400}$, and the nearest binary64 rounding costs at most one relative ulp here. The complete common coefficient error in either receipt is at most its reported $10^{-110}$ price (or the larger $2\,10^{-110}$ without changing the following floors). Thus the actual positive coefficients strictly exceed $.00000013722270060962578$ and $.000000002910069697835541$. For the published full weighted trace sums $S$, subtract the resulting lower price for $3(3-.9997)1.01|v_1|$ before dividing by the lower $w\rho|d_0(c)|$. The remaining sum uniformly bounds $\sum_{j\ge2}1.01^j|T_j|$, since $u>.9997$, and gives **$6.665\,10^{-10},2.048\,10^{-13}$**. This uses the same physical angle and the same real Dirichlet input, including its complete tail.

For the actual curvature, $\|A-T\|\le.010847x$ in the original weighted norm by R484. Add this to the measured tail and use the result for the trace-free Hankel part of the true cap. Keeping the previous normal, potential, zero-trace, mixed-block and raw-conversion prices gives true complex conormal errors below $.000091231,.000016165$ on the original $1.01$ strip. Adding the two raw conversions and central reference uncertainty proves the new real row.

For the wider strip apply the exterior estimate only to $T_+(z)-T_1z$. This introduces a pole of order at most one at infinity. The maximum-principle bound on its outer circle gains the factor $U/r$, obtained by dividing once by $z/r$ in the exterior disk. Use $(R,U,M)=(1.065,1.25,262)$ and $(1.10,1.233,259)$. Pay the first coefficient separately, with factor $R/r$ against the original whole trace norm. The remainders are then below $.000971644,.001426389$ and the **full** wide inputs below $.002217140,.001578331$. Thus both true nonlinear charts and their complete meridional histories remain inside R484. The older rational-trial angular defect, which is bounded at infinity, has no additional $U/r$ factor.

The wider full complex cap conormal errors relative to $a_*|D_\theta|$ are below $.000677671,.000305105$. The analytic raw conversion coefficients there need only be finite; the south bounds are $.046951,.031717$ and the north bounds $5.596,2.405$. The Wiener comparison pays the whole ratio of the center support and the finite trial using the certified strict relative support-square error below $.1$. Thus even with these larger coefficients the full *physical* head $m=46$ to the separated tail $j\ge498$, in either direction, has raw cap weak contribution below $6.781\,10^{-13}$ for the south and $2.308\,10^{-17}$ for the north. The intervening annular angular coupling is a different contribution. All numbers in this section are given by the [first-harmonic receipt](2026-12-06-e68bc6c3-R487-low-schur-rational-polar-first-harmonic-receipt.json), using the same short continuation source with the option `--first`.
