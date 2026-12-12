# Finite endpoint curvature balances and fixed-metric Cartesian movies

The balance probes use the four original R1736 mothers. The Cartesian movies use the four separately fitted metrics from R1800. Both original budgets completed every word and their physical results have separate scopes.

## True endpoint mean curvature

The section $S=E_{11}d+E_{13}b$ probes the actual nine-parameter change of R1796. Here $\Delta\mathcal V=-3\pi eLd\int r^4h\,dx$ exactly: for $v=(d,0,b)$ the respective rank-one additions to $CP$ and $DM$ are $e_1(v\cdot M)$ and $vP_1$. Both positive base determinants equal $c=\sqrt{1+d^2+b^2}$, with $\operatorname{cof}(C)e_1=e_1$, $\operatorname{cof}(D)v=v$. The coefficient of $b$ is zero by reflection. The unconditional existence argument in the proof uses an additional horizontal traceless direction to make the curvature difference odd.

Original run `48721680730`, trigger `b623cd517770ad573f15c590ed120057a40b43e8`, workflow `4df898998eed83b8ce61ac821225b7d2639bceb6`, delta `f9141f00b0b889abcd3bea6c084165303bbe5bed` with key `physical_h_balance.py`. Restore R1600 `directed_geometry.py` (`599883ee447ad5cc1875674d2ee712b32bc98396`) and R1736's `actual_endpoints.py` (`955068b2feaae8c500e1cb375d900f0c0fdadb8d`). Set WORD to 0/1/2/3 and PART=waist. Physical shape derivatives and the quadratic mean-curvature response are computed from the closed-surface formula $\delta\int H=\int K(V\cdot n)\,dA$ with consistent orientation. The comparison also integrates the independent finite shape formula. Three meridian Gauss orders 8/12/16 use terminal meridians 18/21/24, respectively, and 48/80/112 shifted angular nodes. All five finite tilts .004/.012/.03/.06/.10 per resolution and mother were attempted. Exact versions are Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and python-flint 0.8.0.

The highest-grid four $\partial_d\Delta\mathcal H$ values lie between $-.23505$ and $-.23491$, and $\partial_{bb}\Delta\mathcal H$ between .08637 and .08660. At $b=.004$ the four numerical balancing parameters $d$ lie between $.0000029413$ and $.0000029472$ with volume differences near $-1.30\times10^{-5}$ and sampled material ratios above .20159. At $b=.012$, the four ratios exceed .20087. At $b=.03$ all four fall below .19937. The complete signed residuals, diameters, curvatures and support values for all levels are in the original JSON. These quadrature values do not certify a fixed numerical root.

## Full physical position with all three Gram entries

Original run `48722389165`, trigger `4a1d4053cd6e76adb823b8b47bf117d246821635`, workflow `0a0ae145193bed1f0522012ea5e9ca21f0211b87`, delta `848f4ec22feb3db3944ab8fbe21e843a63f01bd8` with key `complete_cartesian.py`. The workflow restores the R1796 source and R1800 input closure, and consumes each original `marked-schur.npz` and its associated raw decisions with verified archive identity. WORD=0/1/2/3 selects the previously fitted physical metric and both endpoints. Python 3.12, NumPy 2.2.6, SciPy 1.15.3, single-thread BLAS/OMP.

The correction is one tensor-product Cartesian cubic in time, meridian and periodic angle. Dropping the outer three meridian coefficients preserves both spatial endpoint jets. Dropping the two temporal endpoint coefficients keeps both marked poses. Its matrix-free least-squares solve includes all three normalized Gram rows, plus an active signed maximal-curvature row. True spatial positions and differentiated displacements set the trial step, and an independent grid including polar jets supplies acceptance. Each operator adjoint is checked with deterministic probes. Words 0/1 have 33 meridian edges, 9 time edges, 28 periodic angular controls and 90 LSMR iterations per outer step. Words 2/3 have 43/12/36 and 110 iterations. There are 5/5/6/6 outer steps; every step was accepted. The 19 independent phases in each word all returned. Original endpoint material ratios are unchanged. Largest sampled normalized Gram discrepancies improve from .009493/.009945/.015705/.014382 to .005503/.005881/.005083/.005090. Final maximum principal-curvature magnitudes are 2.875/2.887/3.007/2.998, with weighted support above .669. The remaining worst term in each word is the meridian metric at $|x|$ between .134 and .322. The original four Schur-complement decisions underlying this budget rejected 104 trials after their physical fit scores and four at the mark screen. The new controls and full scalar audits are retained in native artifacts. These finite movies miss the required ppm precision and do not supply the rigorous endpoint-balance or common-hard-patch assertions of the proof.

|Word|Budget|Original job|Artifact|ZIP bytes|ZIP SHA-256|
|---:|---|---|---|---:|---|
|0|balance|149769341757|16490751894|2940|`f63cf0c9f889b20a2384b1990495e40ff484570c50f0b3137260137f3117d208`|
|0|sparse|149771716075|16491075705|172888|`25471671bb0f2cddae060296edca08f7602e20b30e24a66e27e18abb1b7492c0`|
|1|balance|149769341787|16489459190|2973|`4e5a58fd99dbe1abbe7e012a2519c5d53a8be226ff9a188fee78ab6a345ef33f`|
|1|sparse|149771715987|16491325169|172798|`09a622b253022c135ecd1a2a2828cd8d734bc4d382a3e79bbc3eb96d74e0e87a`|
|2|balance|149769341459|16489839200|2985|`b75a608edd86cca41d0c10b6d9e99eecb20d5cdf329704d9d4204ebf27a71c95`|
|2|sparse|149771715624|16489894459|394031|`f9c2ee2dd349db9beea8d550ed3e13d3cadc41a3ab53b50fcac2e456fb352c19`|
|3|balance|149769341842|16491025476|2998|`4906c4b34823dda0cdc613d96d602f0d93eafa30901715293d8b170542103a49`|
|3|sparse|149771716025|16490604083|393953|`6e9fb7621c12911a009b496997029e1548400bc38c32f26ae0b7e29957c4b0cb`|
