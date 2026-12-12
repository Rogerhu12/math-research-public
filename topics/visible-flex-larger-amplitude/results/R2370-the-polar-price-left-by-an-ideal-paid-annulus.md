# R2370. Isolate the polar error after granting the full ideal characteristic annulus

**Separate the entire annulus budget from its complement.** Freeze the R2246 Tile 3 initial map as in R2298. For the full moving position use the original predictor with all 21 positive nodes and 16 further weighted eight-block steps. Let $w$ be a quintic smoothstep squared, rising from zero to one across the indicated left transition and returning to zero at the right. Weight squared metric errors by $\epsilon+(1-\epsilon)(1-w)^2$ before the residual-dependent power. Reduce $\epsilon$ from $.02$ to $10^{-7}$ and finish at $2\cdot10^{-7}$. Retain the moving waist constraint. Fit at five probes per cell, check at seven with offset $.213$.

For $x$ the radial material variable and $z$ the actual vertical position, put $L=dz\odot dx$ with the symmetric average convention. Test the two unit null directions $v$ of the **bare** second form in the initial metric. On the entire sampled positive support check $L[v,v]>0$. Write $R$ for the bare relative metric residual. The formal shortening $dz\mapsto dz-cw\,dx$ costs the price
$$
 c_*=\max_{w>0,v}\frac{R[v,v]}{2L[v,v]}.
$$
Take $c=1.01c_*$. Split the shortened residual into
$$
 (1-w)R+T,\qquad T=w(R-2cL+c^2w\,dx^2).
$$
Verify $T[v,v]\le0$ including the quadratic contribution. Thus the two positive characteristic energies and a free signed multiple of the bare second form can pay $-T$ at each test point. Indeed in a null basis the two diagonal entries determine the energies and the free multiple pays the mixed entry. This is an ideal pointwise test. Changing the second form through shortening and correcting the metric by an actual oscillating position both remain to be paid.

|Run section|Time|Bare peak|$c_*$|Shortened support peak|Peak of $(1-w)R$|Bare disk peak|
|---|---:|---:|---:|---:|---:|---:|
|0|.01953125|28.004|15.201|133.288|.0148835|.0071754|
|1|.015225383132953851|22.362|12.974|113.744|.0123461|.0057778|
|2|.31640625|88.464|43.683|383.304|.0806617|.0806617|
|3|.703125|97.647|130.192|1140.083|.1703131|.1703131|
|4|.8809|55.651|84.144|738.230|.2590967|.2590967|
|5|1|58.251|258.015|2263.962|.3075449|.3075449|
|6|.01953125|8.293|15.986|140.129|.0150056|.0069030|
|7|.015225383132953851|8.691|17.165|150.442|.0123588|.0055508|

All five right columns use $10^{-9}$ units and are rounded. The remaining peak in every row occurs with $w=0$. In sections 2–5 it is on the disk at normalized radius $.9950132454$, on angle zero for section 2 and $\pi/2$ for 3–5. The other four peak by $x=1.70$. In section 1 the penultimate retained check already leaves $.0125212$ ppb outside, at a price of only $2.736$ in the same units. The last small exterior improvement incurs a much larger interior cost. This shows where additional physical degrees of freedom are needed even before paying finite wavelength.

The counts and grading are $(220,248,91;.778)$ for sections 0–1, $(205,168,68;.705)$ for 2–5 and $(210,252,96;.71)$ for 6–7. The fixed annulus is $(.294,1.464)$ with width $.075$ in 0–1. The rest take the longest strict radial range selected by the supplied two inequalities, trim $.012$ from either end and use width $.095$.

[rebuild.py](../scripts/r2370/rebuild.py) reconstructs the program from the tracked inline source at `346af8a0dec3c00f3aa2fec763bc73301969db0d` with exact edits. Fetch the commit if shallow. Use R2162 dependencies and SECTION 0–7. [Run 48926234334](https://github.com/Rogerhu12/math-research-public/actions/runs/48926234334), ZIP identifiers and SHA-256

~~~text
Reserve 0 16597324987 9ee41f96428d27ab9a3be4ccd450a9095461ac4a209d449b20ba1ac64779333d
Reserve 1 16596854276 649cf49d9d8cb17517edbbaa46b9b0a72adc4bc82212dcc28770dac3178f81f1
Reserve 2 16596399351 d4e5a602dfd7b899b25eb347ea751e0f8372d9300a9dcf2330f964529993de53
Reserve 3 16597845125 2087eb8de2f16971c1cadd04187b02a9f1626ee806ceae1e7ee0eb019dff73c5
Reserve 4 16597251019 8ad326cb621b373d80a95653d603c6d13149e57e2d40037427c1cb7b42ef40fe
Reserve 5 16597076557 f26f44a6042386ee209de57d3c2b9c16682b21e10376a3d9c5b9ab14354f23a2
Reserve 6 16596628441 714fba2a859e054c9d9af469090f40f7f15793a3be284d2d3d3580fe9596540f
Reserve 7 16597652539 d3860c13dc3ae4fb2f1cfd7db878519b2cf7bdb3657ce0311efb13b4925ae34e
~~~
