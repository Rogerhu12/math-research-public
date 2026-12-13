# R3294. Join both slow-radius end positions to all seven B levels and the two-window refinement

Replace the two exceptional terminal positions of R3278 by the two R2707 maps. This works on **every** level of the seven-movie comparison and the complete joint comparison of R3278. The full-time maxima on the seven levels are unchanged, as are the strict comparisons of the joint construction on both windows and globally. On the last two levels of the seven, this gives one motion per level carrying all thirteen accurate prescribed positive poses and also
$$
 1/70<E(.972)<1/66,\qquad 1/85<E(1)<1/82
$$
in ppb on the whole B sphere (R2723). Neither late map passes $.01$. All motions retain the same initial map and metric, $D_0<3.306938$, $\delta_{\rm mat}>.66289$, $\delta_E>.06459$, full-time embedding, continuity into spatial $C^2$ and all available full-time reach bounds at $.3307$. The terminal map has changed, so an old endpoint mesh is not a mesh of this modification.

## Both live transitions

Remove the earlier insertions at these two times before applying R3230 with $Z$ the new prescribed map, using the one-sided restriction of its cutoff at $1$. The common frozen maps are the old $Y_R(e)$ since piece 25 of R3179 retains both its endpoints. At $.972$ use the closed piece 24 of R3299 and at $1$ use piece 25 of R3227. Thus each frozen price is below $.49$. The live prices before and after adding $D=Z-Y_R(e)$ are below $.51,.04$ respectively by R3206. At each time in these two supports the full-sphere bound is
$$
 .51(1-s)+.04s+.4s(1-s)\le .51 .
$$
Indeed on a $g_B$-unit direction the differential change is less than $.000020$, as verified below. This argument also applies to the old insertions using $.86$ as in R3234. The seven original maxima exceed $1.20$ and hence are attained outside the removed supports. The two windows and their strips are disjoint from these insertions. The joint upper bounds and all lower witnesses survive.

## Geometry at the new endpoint and along both supports

Use R3230's two-chart estimates in the order position and combined first-jet bound in millionths, Hessian in ordinary units. The last two columns give lower bounds for the tested stretch and signed margin at $k=3.02378$ with R2710's disk scaling.

Clock | Chart | Position | Differential | Hessian | Stretch | Margin
---|---|---:|---:|---:|---:|---:
$.972$ | shoulder | .032 | 1.53 | .000355 | .22387 | .00000695
$.972$ | disk | .065 | 15.65 | .00605 | .81784 | .002416
$1$ | shoulder | .026 | 1.21 | .000320 | .22691 | .00001046
$1$ | disk | .063 | 14.80 | .00785 | .81784 | .001686

Divide the differential column by $.22477$ and $.79$ respectively. The static cells are the same $784+520$ for differences and $1234+815$ for the two signs as in R3230. R3006 covers the other endpoint of each frozen segment. For the R3134 interpolation use $p=.000016,q=.00786,b=.20,h=400$. Its loss including the live term is below $.0000013$, covered by raising $k$ by $.00010$ at stretch above $.199$.

For the global argument use R2694 sets 1 and 2 at each frozen parent. Adding the table and two live differences of at most $10^{-12}$ in each norm keeps position and regular differential changes from the background below $.00038,.0077,.0083$. Thus the R2694 global reduction applies and, also at the **new** terminal position, each two-map displacement test loses less than $.00076$ relative to R2151. Outside the two supports use the parent bounds.

[Run 49077828153, source](https://github.com/Rogerhu12/math-research-public/commit/b3fdbae5ecf151da45f65e269a54d9cfe36b0991). Parts 1 and 2 select index 4 of the corresponding slow-radius arrays in R2707, with the old first-grid field subtracted as in R3230. Combined report SHA-256 in table order by clock

    ad53f547d03622947f32376db612994017277d021e97cf974b49a1313a52a212
    403116ddc8fb71503ab7ae737b0b1fe8a36bad7487957992a503ac2a75e7de5c
