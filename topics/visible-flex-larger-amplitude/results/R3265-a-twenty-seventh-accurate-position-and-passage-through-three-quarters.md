# R3265. A twenty-seventh accurate position and passage through three quarters

Keep R3261 on the R3257 exterior $L$ of R3362. The same motion can meet
$$
 \sup_{\mathrm{labels},\,\xi\ne0}
 \left|\frac{|dF_t(\xi)|^2}{g'(\xi,\xi)}-1\right|<10^{-11}
$$
on all the previous accurate intervals and both
$$
 [s_3-2^{-51},s_3+2^{-51}],\qquad
 [u,3/4+2^{-49}],\quad u=.669087146256279.
$$
Here $s_3=q+3(a-q)/32$ as in R3237. The marked half-distance decreases strictly by more than $.05333$ from $u$ to $3/4$, and strictly on the first interval too. The relative price against $g'$ stays below $2.217$ ppb on $[0,1]$. Strong continuity in spatial $C^2$, all twenty-six earlier positive positions, both endpoint maps and both R3082 amplitude bounds persist. Under the exterior tests in R3249 the reach remains above $.3307>.1D'_0$. The remaining gaps to the full-time $.01$ ppb target are open.

## A local disk correction

Take R3237's position law at $s_3$ with field $Z_3$ of [run 49118299710](https://github.com/Rogerhu12/math-research-public/actions/runs/49118299710), artifact 16680602597. View the field as consecutive rows of $3\cdot92$ components starting at zero. Replace rows $1556,1555,\ldots,1551$ in that order by the six stored rows of artifact 16687200115 in [run 49137505126](https://github.com/Rogerhu12/math-research-public/actions/runs/49137505126). All values are exact dyadics. ZIP, report and array SHA-256 of the input, then ZIP, array and row SHA-256 of the correction

    e9bae1bdd6177399ef3962f2dcef01ba745789fa8f79305c01c04921c72f7b10
    ec423bbfed227783623cea80c5d9b843daef7c2aecb890ed56ad1ac48359ca82
    886200437a8e6fb7e660687af9771027bbe02d88e2bb21fb77a08fe0e9201ca6
    b64c7e64e70a988c2ea7b893525aca30ddfaa5b85005c108fbbfde1aaa0594fa
    e023c4ea09ade4958225e715663201505104d0838bf1e2601a56949f928c9a42
    dfe5592abccfe03dbcf9999b975fbcfb55ffaf9fdb3ef3928d943a1b635747ed

Only disk radii in $(.87479,.89522)$ are affected. These are the active quintic spline rows on cell 536. In the search take a worst sampled eigenpair $(\lambda,v)$ of the relative residual. Project the six-row increment in least norm onto the linearized equation for $v$, targeting $\operatorname{sign}(\lambda)\,9.4\cdot10^{-12}$. The numerical maximum went from above $.01007$ to below $.00957$ ppb. The shoulder, seam and marked pair are unchanged.

Use R3257 at $f=s_3\pm2^{-21}$ and R3237's center test at $10^{11}$. The 1378 shoulder and 909 disk cells have center margins above $.000002547,.0001568$. For the two chords to $L(f)$ the corresponding $Q$ bounds are $8.75,.010$. The two signed $3.02378$ curvature tests on the unscaled chords have margins above $.000647,.4216$. Both differ from $L(f)$ by less than $.00001225,.00028251,.01048$ in position and regular derivatives. Thus R3257's support test still works with $.000411$ and $.037$ for position and normal distance.

The R3257 direct exterior tests give price below $E=.500$. Set $c=4.375$. The displayed price formula there gives below $1.363$ ppb. R3237's center reserve is above $10^{-8}$ ppb and the extra charge over the actual center price is below $7(1-v)$ ppb for $v<1$. Hence $1-v\le2^{-30}$ suffices. The unscaled forward rates of decrease exceed $.6494$ on both chords and scaling costs less than $.005$.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/9a010530ca8441c40f6038d2afb51a8a418b9da5), same run as the correction. Report SHA-256 in chart order

    646374c7c243e757db3db622135d928717ff67192aa2551446c637f0dc3ea337
    f1f869b352c377a74ef20ccd4de5e9b69f31021caf9131a1bcb65debdc97451e

## The last quarter of the gap

Use $e,T,t_*$ of R3241 and R3229. In the R3229 formula use
$$
 x=\frac{t-e}{3/4-e},\quad r=T+(3/4-T)(3+x)/4,\quad
 r_i=T+(3/4-T)(24+i)/32.
$$
Keep the true time $t$ for $P(t)$, and $r$ for $v,p,w,w_2$. Use the octic $\sum_{i=0}^8 L_i(x)Z_{r_i}$ with the cardinal basis at $i/8$ for the last field. The stored coefficients are exact dyadics. In particular $r_0$ uses the unrounded $T$ even though $e$ uses $t_*$. The verifier checks the two end fields against the R3241 archive. At the right the same $Z_{3/4}$ of R3153 occurs. Thus we can delete both the connection at $e$ and the left connection at $3/4$, retaining the R3249 right connection there.

[Position solves](https://github.com/Rogerhu12/math-research-public/commit/56376d0593a34130bcbe1952156162d91a526976), [run 49112218292](https://github.com/Rogerhu12/math-research-public/actions/runs/49112218292), artifact 16682172989. ZIP, report and array SHA-256

    be2d54ce38c437a4845c237cdc92fc4d2873cd8e9822a2ff2e9d6e5749e1e111
    2a61d925645350dcc8e0d9bec61cec9a78a2d76cf6663396583acc3b67ee3694
    aa2cdc02ca8065ba67e62fb9d3428939ff461c91f0a8761d540b3201b2647e15

Apply the R3241 tests at $M=100350000000$. The degree-13 rational interpolation has relative tangent error below $\eta=9.082\cdot10^{-16}$, so $M^{-1}+2\sqrt{1+M^{-1}}\,\eta+\eta^2<10^{-11}$. The two signed Gram margins on 1278 shoulder and 834 disk cells exceed $.000004319,.00078908$ after the $2\cdot10^{-5}$ reserve.

For regular jets use time degree 28 and the R3189 paired estimate with weighted masses below $.959$. The raw rational weight remainder is below $7.78\cdot10^{-48}$. With the $6\cdot10^{-6}$ reserve, both signs at $3.02378$ on 1234 shoulder and 812 disk cells give stretch and margin above $.21658,.0018386$ and $.81765,.24581$ respectively. The position difference from $P(t)$ is below $.000102$ and the two chart differential differences in quadrature are below $.001103,.002784$. R2694 therefore bounds normal distance by $.00486$, within R3157's support slack. Eight equal time subdivisions with Bernstein division give marked decrease at speed between $.64943$ and $.65271$, ending below $.86695569962$. Combine with R3241's bound above $.92028966128$ at $u$.

[Verifier](https://github.com/Rogerhu12/math-research-public/commit/13c571daa6c1f9eacade5216c35701d45e06d0d0), [run 49130576405](https://github.com/Rogerhu12/math-research-public/actions/runs/49130576405). Report SHA-256 for the two shoulder and one disk metric parts, then the two curvature charts

    f283f78256ce34b6f349072ed263b52fd5341fd878fd4e2ebe432dac494e4d56
    1f0a0b83c680dd060063608c0408305f8873200547cccd83194a5c2ecfc2387c
    07791d6f151783cd0dbf7c821d6ba84b7483ff86493a9b1b5f37b740face0fc0
    aa3ecbb7cb4d0e8f52c30ea3c68d14c6004c26884d7ba874ade4461b671a8fca
    45f7da4fd399061032af69aa2831db563e547f69e87e9ac9b32d8e5ea3f35ee5
