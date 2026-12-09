# R940 — A new compact physical filter permits a genuinely longer active cap platform

## Why the actual input changes

The actual [thirteen-control cap match](R940-the-actual-regular-cap-matches-both-physical-filter-lines-but-its-fields-remain-large-at-the-cut.md) has almost no interior amplification. Run48373183819 tested twelve additional genuine Fourier controls on that same short platform, using the sharply enclosed true incoming line centers. The objective was the full vector field's eighth-power mean on the platform divided by its complete cut field, with both line equalities and physical height and curvature constraints.

All444 proposed profiles, all75 true backtracking candidates, the final actual cap and the derivative checks are preserved. No true step was accepted. The independent physical-objective and line derivatives agreed with centered finite differences to relative error below3.37e−8. Thus this outcome is an actual unsuccessful shape continuation, not a missing numerical run.

| Working panels | Iterations | Returned actual height | Actual maximum nu | Accepted fraction |
| --- | ---: | ---: | ---: | ---: |
|1024|24|7.76486921595|.999999907346|0|
|2048|120|3.35053016066|.999999896704|0|
|4096|80|2.58321642488|.999999915704|0|

The first returned proposal was marked incompatible by SLSQP; the other two reached their iteration limits. The first two violated the height2.588 budget. The third exceeded its actual normal-slope ceiling. All feasible shorter fractions failed to improve the true objective-plus-residual merit. The unchanged final cap has platform-to-cut maximum vector ratios .65288324 and1.27628057. Its whole-cap cut-to-maximum ratios remain essentially1 and.78350745. The actual residual relative to the refined line centers is about(−6.02e−13,2.235e−11); the older reported1e−13 match used different numerical centers.

The new construction changes the radial extent of the active cap. It does not add more controls to that same short interval.

## Literal new finite installation

Keep the original rising ramp. Translate the original falling ramp outward by .30, from endpoint .998 to1.298. The positive cut with nu=.03 is consequently at

    c=1.285.

Its original left derivative germ is retained. The derivative-cutoff entrance still has width .001 and exactly the same physical slope values, becoming the constant

    .02881195808337207341559170598327220926335709411883...

A logarithmic S blend of width .10 then reaches the first low plateau at physical radius1.386. For n=1,...,512 set

\[
 h_n=.02/n^2,\qquad H_n=2\,10^{-5}e^{1-\sqrt n},
 \qquad L_n=H_n(h_n/r_n)^2,\qquad r_{n+1}=r_n+3h_n.
\]

Every layer still consists of a low plateau of length h_n, a rising blend of length h_n/2, a high plateau of length h_n and a falling blend of length h_n/2. The first four layers use the literal physical reciprocal-slope blend

\[
 w(t)=\left((1-S(t))/w_0+S(t)/w_1\right)^{-1}.
\]

All later finite layers use the original log-slope S blend. Both choices are positive and preserve all constant endpoint jets. The last descent, final10^(−6) constant segment, and genuinely positive sub-ulp germ join the actual Morse7 field. Lambda7 remains10^(−7), with all subsequent Morse ratios and the original deep joins.

Run **48376110382 / J148561156053** evaluated that exact input at400 decimal digits where necessary. Its actual Morse joining data are:

| Quantity | Actual evaluation |
| --- | ---: |
| First low slope |4.1645063290084935106580128…e−9 |
| Morse7 inner physical radius |1.4845799708773058058123706043593… |
| Morse7 inner physical slope |2.91880614203594078348309225…e−29 |
| Actual positive-germ width |4.08079116699132168977590726…e−43 |
| Morse7 radial scale |1.4845799708773058058131003058948… |

The endpoint-germ interval is not rounded away. This is a new physical metric, not a relabeling or a coordinate compression of the old one.

## Complete directed reference geometry of this new tail

Fifteen Arb256 checks cover the original derivative entrance, all modified reciprocal blends, all later log blends, the terminal germ and the entire retained infinite tail.

| Entire region or quantity | Strict upper bound |
| --- | ---: |
| Initial log blend raw derivative |2.114004 |
| All retained finite log blends |1.040301 |
| First four reciprocal rises/falls, largest raw derivative |.854378 |
| Original derivative-cutoff entrance meridian curvature |2.4 |
| Constant-to-positive-Morse germ curvature |.000008 |
| Retained infinite-tail meridian curvature |.065 |
| Complete outer radius |1.484697044011 |
| Complete tail height |.003034 |
| Complete parallel curvature |.024 |

The largest actual region bound is the original entrance's meridian bound2.4. The report retains the looser common bound2.49. The radius and height bounds include every finite and infinite interval. The initial log and reciprocal blends are covered on4096 interval boxes each and analytic endpoint tails; all later finite blends use the exact S-prime bound2. The numerical tail height .00070212473047 is not substituted for the directed height charge .003034.

With the falling ramp shifted, the active cap interval is now

\[
 l=.43559333333\ldots,\qquad u=.88240666667\ldots .
\]

The [complete new closure class](R940-the-installation-circle-imposes-a-height-ceiling-and-a-compact-positive-filter-can-use-a-closed-reference-of-height-two-point-nine-five.md) permits R<=1.49, H<=2.78, platform nu>=.45 and meridian curvature<=2.49, with reach>=.4 and D<3.97544 once the actual new cap satisfies its continuous hypotheses. Its radial and curvature freedom differ from the original short platform. No cap or nonlinear motion has yet been certified for this new input.

## Actual full finite modal prices

The two native grids use96 and192 initial blend subdivisions with adaptive log-contrast subdivision. Constant plateaus use exact transfer. The192 grid contains353761 physical subintervals and1415044 geometry samples. Both tested terminal cone endpoints return the same displayed floating-point values; that is terminal sensitivity evidence, not an interval transfer proof.

| Quantity | j=2 | j=3 |
| --- | ---: | ---: |
| Actual cut p/f on192 grid |4.2322500241698116 |10.56024963720697 |
| Change from96 grid |8.32e−10 |1.487e−8 |
| log10 of cut height amplification over Morse7 height |608.7013326175 |1029.9077579631 |
| log10 of finite field maximum / absolute cut height |.0894004909740 |.2149018253721 |
| Sampled full meridian first derivative / finite field maximum |21.9980109700 |21.8690836158 |
| Sampled meridian second-field price / finite field maximum |4380.28095174 |4367.55826975 |

The second-field peaks occur in the first reciprocal rise, near radius1.41095. They have not been removed by normalizing each segment separately. These are finite sampled prices; the full continuous modal enclosures must be supplied for this new physical installation. The uniform Morse7-to-infinity estimate, valid for radial scale in[1,2] and lambda7=10^(−7), remains applicable to that literal suffix. It does not replace the new finite transfer.

## Reproduction and preserved actual failures

The unsuccessful short-platform localization is run **48373183819**, job **148550708306**, source **ea9008dbe1d388cb6a775fd3589ec9e173f150f2**, configuration **ba520474777b045ce2c5145019c67b9869360d2b**, trigger **caff298dd4277dc51d316105c43a2de0fc0f8e26**. Artifact **16323530229** has1191343 bytes and SHA256 **54ebac6f7cce611d88bc99e5471f197e7865baa6e2a7f9cd038a06273c0b4af0**. Its report/history hashes are **3fde1819da4429b3472f8a6bde4ef467b33ad3917c12c3507cb005ae3ce9132b** and **54c84bb0ba212c8bd6ba856de315082a7072c8cfce0aebdb9d45458c48e7517b**. Scientific time was809.965904429 seconds.

The new compact installation is run **48376110382**, job **148561156053**, trigger **7d72cb4f8187dac20fbfcda29f993a196a9f8c32**:

- Source: r940_build_and_price_a_compact_physical_filter_for_a_genuinely_longer_cap_platform.py, blob **0d62814fd824568793d084f70865df4682dbe48a**.
- Configuration:20261209-compact-physical-filter-for-a-genuinely-longer-cap-platform.json, blob **42d8cd8896b328ca97256df96e4f20bd7d3a4893**.
- Artifact **16322470597**,6202 bytes, SHA256 **113e949f7a2cd8cfb4041069a26e6c7da8ea630fcdebc793943b66ca3e2d5c3b**.
- Report SHA256 **62690b7677e3a4731475bc45f064f9f20f5d2ea38450796b852c4863958934d1**.
- Configuration SHA256 **407134958442d15769c3621fdc281bf907c201d39ce91c5700d3fbec04f4929e**.
- Scientific time25.123617132 seconds.

Both actual receipts retain the unchanged README pins and every source dependency. Large generated arrays stay in their native artifacts. The next object to construct is the actual long-platform regular cap, matched to this new tail and priced in its complete world coordinates. The common-metric nonlinear closed family remains unfinished.
