# R1334 · Two coupled returns on the enlarged bf5e mother

On the fixed marked metric `8cbc`, the original 48-mode shoulder and the original 626-cell annulus both return on two new common spatial curves. On the gain curve the physical free-waist gap increases from $G=.3187164638229115$ to **.3203347640040266**. The maximum native terminal residual falls from .00222621 to .00210147. The inner and outer annular slope residuals and all twelve sampled Cartesian cap-interface maxima also decrease. All six sampled shoulder-interface maxima increase. The current gain annulus by itself has a directed relative spectral Gram bound below $1.749832\times 10^{-7}$. The terminal data still differ, and a closed enlarged assembly and its material-amplitude quotient remain open.

## Bound inputs and measured returns

The parent common curve is `6749ecb8fdc11d6ca96612ab825f48f7d6cb53218ae0f4f1e653a00589d9def4`. Its physical cap is `05fa13dbf8626848e16113bca49afa1e1721e3f8fc5477f1d60b5a4208b429f8` and its Lobatto field is `e3b2951e48005dd22f682248101c15c9fa22447ff720a7af0c16b9dc8a083c8f`. Parent inputs are in [run 47554927281](https://github.com/Rogerhu12/math-research-public/actions/runs/47554927281). [Run 47557976540](https://github.com/Rogerhu12/math-research-public/actions/runs/47557976540) supplies the 134 measured tangent columns. The constrained fit bounds the fractional changes of the two cone discriminants on 1024 rays. Each new raw curve is checked on 2048 rays and through the 224-mode physical Cauchy return.

| Native measurement | Parent | Balanced | Gain |
|---|---:|---:|---:|
| Free-waist $G$ | .318716464 | .318720894 | .320334764 |
| Max of 49 terminal rows | .002226207 | .002101549 | .002101467 |
| Inner DN RMS | .0005052 | .0000429623 | .0000246826 |
| Outer DN RMS | .00840881 | .00692607 | .00755977 |
| Annulus spectral Gram upper bound | .00001017246 | .000000382969 | .000000174984 |

The two 298-node Lobatto fields have 297 dense cells and original interior residuals $2.004\times10^{-16}$ and $3.331\times10^{-16}$. The six independent physical shoulder differences, ordered $X,X_s,X_q,X_{ss},X_{sq},X_{qq}$, are (.000141480,.00127424,.000277717,.000388069,.00444399,.00168990) and (.000161120,.00136116,.000309126,.000485780,.00474816,.00131616). The previous six were (.000035691,.000774039,.000124752,.000364966,.00371902,.000729317). At the two cap interfaces the maximum second radial derivative differences are .00695037/.0521062 and .00362265/.0591850, versus .06370494/.0722836 on the parent. The cap bounds use the exact stored quintic words, 626 directed curvature rows and the inner spin with a direct graph-gradient bound. The two gradient bounds are .095435186 and .096795816. A third half-step passed the Cauchy test but its annulus left the positive branch ($B_{\min}<-7.8$).

## Reproduction

[Run 47561696069](https://github.com/Rogerhu12/math-research-public/actions/runs/47561696069) at `e5930a21cecb60077a2aaacb75c2fdb301d78562` archives the common controls in **15949284755**. The matched inputs and outputs, verified from the actual ZIPs, are

| | Balanced | Gain |
|---|---|---|
| Canonical raw | `8eecd4b859d1c097ee7c07beecc84537904fca0c48d3581848235f3b06523a4e` | `87253e6e3dbbc46c58475c9ea35a8de14315d9f92c8e6c95202799b825eb2a55` |
| Shoulder field | `18629c3507ae46b73954abe122d0877794578b226077c3f30db677ae909eca73` | `d82f879f2c44cce3d8cfeeaebe50685ec14107c6c725c9d6a2b0da8a6b398ddd` |
| Shoulder artifact | 15950700533 | 15950770514 |
| Annulus field | `52cc534af0065b29de88ecd8b194e8deb9131786dc377e2a08479066b7eb296f` | `6f9fb7a9ae11522c4b430cc463725ca3d13d37836d5edbcb5a819546140556ed` |
| Annulus artifact | 15951085036 | 15950261446 |

The cap artifacts contain the unrounded twelve-component Cartesian readback and the scaled integer spectral certificates. The local Hermite–Simpson trial and local raw words have separate identities. The fixed metric and the older 6955 mother history are recorded in the [construction note](../notes/2026-12-06-199e704e-construction.md).
