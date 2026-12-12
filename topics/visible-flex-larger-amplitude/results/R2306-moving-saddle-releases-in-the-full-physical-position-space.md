# R2306. Moving saddle releases in the full physical position space

**Numerical release test.** On R2151 allow the actual physical position to change in a complete quintic band space. Downweight a point when its current signed second form has eigenvalues $-a,b$ in a reference-orthonormal frame with both $a,b>.035$. No prescribed patch location or common sign on the polar cap is assumed. On the finer space this brings the sampled complementary maximum from $1.810445$ to $.236034$ ppb at $5/256$. At $t=1$ it only falls to $.859833$ ppb and the released region develops larger errors of both characteristic signs.

Use the R2222 band solve including the angular axes, waist constraint and rim matching. For $l=.035$, set $v=\mathrm{clip}((\min(a,b)-l)/l,0,1)$. The multiplier on the squared Frobenius error $r^2$ is
$$
 c=\eta+(1-\eta)(1-3v^2+2v^3).
$$
At each of twelve steps freeze the multiplier and further weight by $(1+cr^2/(\mathrm{mean}(cr^2)+10^{-29}))^{p/2-1}$ capped at 20000. Start with $\eta=.02,p=2$, finish at $10^{-5},7$. Test seven possible step lengths with iterative quadratic correction. Neither the curvature nor the classification is held fixed on the next step. The two band configurations $(n_x,n_y,L)$ are $(129,86,49)$ and $(231,157,72)$. The fitting grid uses five radial probes per span and $3L+5$ interior longitude probes. Check the resulting physical positions with seven probes at offset $.189$ and $4L+9$ interior angles at that offset, adding the endpoints and axes.

The first four error columns show the largest relative spectral error on the **complement** of the released region, at the start and after 3, 7 and 12 steps, respectively. The last two error columns give the final largest spectral error and largest signed extension on either unit asymptotic direction **inside** the release. These errors are in ppb. Classification is recomputed at the section being reported.

|Space|Time|Start|3|7|12|Inside|Extension|Max absolute curvature|
|---|---:|---:|---:|---:|---:|---:|---:|---:|
|Coarse|5/256|1.809840|.343555|.343551|.311590|2.489373|1.205583|2.998021|
|Coarse|.51953125|.891252|.923648|.923692|.794432|2.571402|2.030672|2.850642|
|Coarse|1|1.079587|1.115998|1.116035|1.055976|20.702155|15.011143|3.039084|
|Fine|5/256|1.810445|.261351|.261364|.236034|1.341247|.620516|2.998070|
|Fine|.51953125|.894159|.715652|.715696|.665033|1.943103|1.531742|2.850716|
|Fine|1|1.083844|.955789|.955760|.859833|5.479217|3.020332|3.021751|

By R2381 the positive extensions are also lower bounds after allowing unrestricted pointwise normal heights and nonnegative asymptotic loads on these fixed positions at first order. In particular making the saddle terms cheap in the fit does not make them correctable by just those loads. The R2250 signed correction needs a compatible physical shortening. The table tests three independent sections, with no time interpolation or continuous upper bound.

[release.py](../scripts/r2306/release.py) prints the R2162-environment calculation with SECTION 0–5 in table order. [Run 48915044529](https://github.com/Rogerhu12/math-research-public/actions/runs/48915044529), ZIP identifiers and SHA-256:

~~~text
Release 0 16593146642 7be73ad3c0759a2baa07cf28f3b66f10f6a5afa2d720f7306fe3a167af655135
Release 1 16591569968 f254443352a421d1f173cae8aa1a32e6d4910fb8ad3610a6ac96e0bff5c9d55b
Release 2 16592917768 8c0aad0a3c8171329550e6787cfdb62f174d8d9ee9d34882163dd92e2f039542
Release 3 16592904195 277813401f59e800810aed425a6a7578d3db5f34127559023598d6ac7c67bc38
Release 4 16593445099 32ab5bd73598d9581c978edcac5e90d4f7d3ad0a8c3165f821a3c960d77d0923
Release 5 16593034542 33e62f369a208cfa6f3ac4961ab3ac452605885be4dc30633195c3177e29af0b
~~~
