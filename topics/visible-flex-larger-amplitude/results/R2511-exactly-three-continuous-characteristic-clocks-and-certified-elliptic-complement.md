# R2511. Exactly three continuous characteristic clocks and a certified elliptic complement

On the true R2151 sphere take $x=.25,\ q=1.3435397086813399$ and normalize the two binary64 entries $(.999997019346734,.0024415768772943483)$ to the Euclidean coordinate unit vector $v$. Over the entire original time interval, $Q(t)=B_t(v,v)$ has exactly the three simple zeros previously bracketed in R2483. Below the derivative bounds hold on the **entire indicated window**. On the complementary closed pieces of each slab the supplied strict lower bound is for $|Q|$.

| Native time slab | Windows containing one root each | Sign and strict lower bound for $\lvert Q'\rvert$ | Complement floor |
|---|---|---:|---:|
|$[0,1/4]$|$[143/2048,73/1024]$|negative, .00013541717|$9.18521\,10^{-8}$|
|$[1/4,3/4]$|none|—|$8.77255\,10^{-6}$|
|$[3/4,1]$|$[1901/2048,119/128]$, $[2017/2048,505/512]$|positive, .00003579008 and negative, .00004575831|$2.30683\,10^{-8}$|

**Certificate.** In slab coordinates express the native degree-25 weighted Bernstein motion and both actual barycentric correction levels on their common time denominator $D$. Clear each barycentric denominator with the products of $t-t_j$ at its saved binary nodes and its signed half endpoint weights. Normalize each partial denominator at the slab midpoint. Set $U=DP_x,\ V=DP_q,\ H=DP_{vv}$, $C=U\times V$, $N=C\cdot H$. Hence $Q=N/(D|C|)$ wherever $D>0$. In all three slabs the resulting $N$ has degree at most 408 and $D$ degree at most 135. Compute with 1800-bit Arb enclosures, convert power coefficients exactly in formula to Bernstein controls, and apply subdivision and Descartes variation. The leaves with one sign change have opposite endpoint signs and are respectively $[9/128,145/2048]$, $[951/1024,1903/2048]$, and $[1009/1024,2019/2048]$. All other terminal leaves have zero changes.

Widen each root leaf by $1/2048$ on either side. On a second subdivision of 13, 3, and 17 closed intervals, Bernstein convex hulls prove $D>0,\ |C|>0$ and enclose either $|Q|$ or the signed derivative
$$
 Q'=\{N'-N(D'/D+C\cdot C'/|C|^2)\}/(D|C|).
$$
Derivative controls are consecutive Bernstein differences scaled by degree over the actual subinterval length. The table rounds each certified lower endpoint downward. Compactness, the R2483 simple projective roots, and the uniform complement imply R2519's continuous-time half-order estimate on an open spacetime-material **covector cone about this ray**, including all original clocks. This does not classify the number of roots for the other rays.

[Immutable verifier and data recovery](https://github.com/Rogerhu12/math-research-public/blob/87ba45f6b0c793f7e3a6b0e49309c2e369c8fa34/.github/workflows/larger-6b811939-entire-clock-polynomial-and-three-branch-characteristic-decomposition.yml) · [Three successful public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48946951703). The following SHA-256 digests identify the complete output tables in slab order.

0. `915833d852165e28beb5de3bbf642fcfbd5454d80e0588720c76881d6b30aebc`
1. `3486b3af420e6e61d4a2f41233bedf8c3999628c5ceeef5ea33533c2e4a9f47b`
2. `73cc71bb725e8c402d944fc4c1403664d01d95f0380c3b77499f16dfbdda612b`
