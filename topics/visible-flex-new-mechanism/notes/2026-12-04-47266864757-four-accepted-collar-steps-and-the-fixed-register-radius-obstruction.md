# Four accepted collar steps reduce the metric error and locate the remaining meridional curvature peak

Run `47266864757`, job `144819523227`, on `4e85406df3c74fcd0d6031b9bb3969f6d669a4ea` restored both independent Cartesian fields and the original integral meridian radius from run `47264826429`. All six arrays and both radius replays agreed to the last stored bit. The two finite hard rims, the upper pole height 1.46653450308495 and the reference meridian length 1.55708542935718 were retained. The radius and height control rows nearest each rim were released through all 17 interior rows. The azimuth controls were confined to their previous seven central rows.

## Globally ordered cylindrical chart

A fresh directed calculation covered the changed Fourier derivative rows and reused the original 1,536-cell hard-rim enclosure. For the input state it raises the certified lower bound on height speed from .00322218 to .12503795 without changing its position. For the selected state the actual azimuth derivative exceeds .54606919 and the height derivative at fixed physical azimuth exceeds .32063586. The certified log horizontal radius and log area density exceed −1788.925 and −3991.495, respectively. The exact enclosing radius of this embedded annulus remains $6895011029504229/4503599627370496$. The six physical derivatives come from one position with the two finite Fourier boundary triples. The earlier error against the independent raw $X_{uu}$ at the left rim, up to $3.742\times10^{-5}$, still applies. The separate step to the smooth shoulder and disk remains open.

## All 25 fractions

The radius fit used 102 coefficients on 1,239 material sites. A ceiling margin clipped its target at 175 sites. The linear fit retained .942414 of the original residual norm after the coefficient trust scaling. Each subsequent peak program used 246 coefficients and 52,237 inequalities. All four returned optimal status. The centered physical derivative discrepancies ranged from $6.77\times10^{-9}$ or less to $1.87\times10^{-8}$. Each nonempty cell gives the true two-layout cost. A dagger marks a failed geometry guard. A dash marks a failed directed-domain bound before the two geometry evaluations.

| Proposal | 1 | .5 | .24 | .10 | .04 | Selected |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Eliminated radius | 13.536094 † | 11.368764 † | 8.203753 † | 6.522208 † | 5.989571 † | 0 |
| Peak program 1 | 5.327855 † | 5.252840 | 5.547520 | 5.784044 | 5.906999 | 0.5 |
| Peak program 2 | — | 4.927172 † | 4.854819 | 5.056231 | 5.171946 | 0.24 |
| Peak program 3 | — | 4.638990 † | 4.645941 | 4.699983 | 4.776407 | 0.24 |
| Peak program 4 | 5.016123 † | 4.446562 † | 4.429817 | 4.491621 | 4.578515 | 0.24 |

There were 23 two-layout geometry reads and two directed rejections. None of the five radius-only proposals was retained. The accepted physical fractions were .50, .24, .24 and .24. No earlier chart direction, line-search trial or hard-interval construction ran again.

## Two independent physical reads

| Quantity | First new layout | Second new layout |
| --- | ---: | ---: |
| Maximum fixed-reference Gram error | .67569735 | .67575992 |
| Maximum ordered phase error | 2.54888863 | 2.54727882 |
| Maximum absolute principal curvature | 45.23485946 | 57.45268569 |
| Normalized meridian and original angle of the peak | (.99567319, 0) | (.99046614, 0) |
| Minimum area density | .29720786 | .29722172 |
| Minimum transverse support | .07394866 | .07394866 |
| Sampled penetration of negative normal ball | .05049002 | .05076841 |
| Sampled penetration of positive normal ball | .16562329 | .16571143 |

Both peak curvatures are positive. The signed $ss$ terms in their actual unit principal directions are 45.23485946 and 57.45268569. The mixed and angular terms on those symmetry meridians have magnitude below $3\times10^{-30}$. Both optimization layouts record a higher sampled peak of 61.67725684. The preceding fine layout had curvature 99.08403089, Gram error 1.19532030 and phase error 5.42102991. The negative-ball penetration increased from .04710028 while the positive-ball penetration fell from .17472917. These extrema are from the stated grids. The working inverse-radius budget is 3.26583932.

At the selected fine state the sampled fixed-radius angular-frame residual is −.15860597 for the positive four-column test and −.01205542 for the positive signed Spin test. The sampled transverse-curvature excess remains +.79175032 and the Gaussian-sign diagnostic reaches +.23166827. These use the actual normalized mirror frames and prescribed reference on a surface with the reported Gram error.

## Pointwise radius in the recorded material coordinates

For each fixed azimuth and height register the increasing diagonal part of the induced metric determines a unique possible horizontal radius $R_*$. The two input layouts have 5,871 and 12,665 simple sites. Even after allowing 10% relative metric error, the lower admissible radius exceeds the physical ball ceiling by .07898153 and .08047160 on those layouts. The exact-metric center root reaches world norm 1.70354072. Its forced slope on the finer layout would give a maximum relative Gram discrepancy of 1129.52676.

On the two selected layouts all 7,475 and 15,865 tested sites are simple. The center-root world norm reaches 1.85653210 and 1.85661765. For the same 10% tolerance the maximum horizontal excess above the ball ceiling is .24818109 and .24883087. The new physical surface has smaller observed Gram error while its frozen material register has a larger radius incompatibility with this tighter tolerance. These are floating-point pointwise tests of the stated register. The physical radius corrections and the reference remain free to be reconsidered on a new register. [Radius elimination theorem](../results/R938-the-horizontal-radius-of-an-isometric-wide-bridge-is-fixed-by-its-two-cylindrical-material-coordinates.md)

## Returned members

| Member | Bytes | SHA-256 |
| --- | ---: | --- |
| `accepted-cylindrical-collar-controls.npz` | 27759 | `021acd5e7546dec260d6a12e82a922e1cfffc1ab88e1ead3bc604add970f715f` |
| `saved-eliminated-radius-0.npz` | 357234 | `a08a9a9db9501eba7216aeaafae92f35108aad0d0bbe04787ad6a9de0ee5f8b4` |
| `saved-eliminated-radius-1.npz` | 765074 | `8ad23bc0284414388ad14567f171627b2a69cf0c68ff31f04a24369d125940aa` |
| `actual-collar-direction-0.npz` | 28633 | `3f41efccc022d3b82b33de3cb165793dd1c541791c3955a324daba1fbaeb2d42` |
| `actual-collar-direction-1.npz` | 29741 | `79a9057b0c2829813dd1b8c1043a2ec97c0f6d1efc89e0c8c8eb9c510add6590` |
| `actual-collar-direction-2.npz` | 29735 | `42e7a7f9efd58d85094e1ddf8e1d4ca9e4240acbe774ba05ce8b93c3353b03b9` |
| `actual-collar-direction-3.npz` | 29756 | `e949faad8bbd09bced10b53bcf96200203af8174fd5428b479a236e36db4569c` |
| `actual-collar-direction-4.npz` | 29728 | `8a78929bf28d9134e77d147ea772cce99fcfa65fb66fb28a80dfa8d9cc04203f` |
| `held-certified-collar-0.npz` | 1201578 | `bb8cf5fe18fb7abd2cac564e12dbab994fe0cc832c007f94442b87ebfbb51867` |
| `held-certified-collar-1.npz` | 2544650 | `b0c3d0d97d0620afe776cbc4a2cd0122cd510d5bfaa27a220881f7bb16be4677` |
| `summary.json` | 62447 | `b79aeed245821c34a43f0552e6e39dac197bdce66ba25dccd6498626b517f878` |

Artifact `15809767601` has 5,080,869 bytes and SHA-256 `e73a5cda692ee42e67584eb0507816b92e2121bc1c474ecb83b792f821541d81`. The outer command took 252,682,644,166 ns including 251,940,591,888 ns inside the numerical entry.
