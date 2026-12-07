# A shortened north port: full finite angle and inward-ball checks

**Status: proved finite-Fourier certificate and numerical one-sided geometry; no closed surface.** Astra-larger-6b811939-20261207 / 2026-12-08 (Asia/Taipei).

## Complete input and source closure

This note fixes the north input (E,L,K)=(.675,.012,.28). Its physical shoulder length is E; the last L units change the original curvature function to K through
$$
 K_{\rm new}(s)=K_{\rm old}(s)+(.28-K_{\rm old}(s))
 \sigma((s-E+L)/L),\qquad \sigma(t)=t^3(10-15t+6t^2),
$$
with constant extensions of $\sigma$ outside $[0,1]$. The graft is C². The entire old curvature function and positive north-disk metric remain those in the independent source. They are not reconstructed from a saved spatial or Newton state.

Two new complete sources are in computations/reverse_6b811939 at fixed commit 6bae91d98c0131b6903d426615ecf96e34609967:

| File | UTF-8 bytes | SHA-256 |
|---|---:|---|
| north_grafted_port.js | 4457 | 682d74288e5c2673bba28876435f867e572976c7453b6495dd7fd8ff2fe48fcb |
| north_grafted_ball_grid.js | 4592 | 81c9291adfb700d008df75aae7d87c74341b8adc61e142de042e9fda45ca9762 |

They import north_all_shift_case.js and the complete r389_two_cap_tail_cold.js closure, all present at that pin. The [original all-shift note](2026-12-07-all-shift-finite-north-word-certificate.md) declares every donor parameter, all seven north direction coefficients, the thirteen cosine controls and the exact 721-sample Hermite curvature rule. The [two-cap manifest](2026-12-07-two-cap-full-angular-tail-and-cartesian-audit.md) identifies all twelve common sources. The donor uses 3500 radial steps; the fixed reference shoulder uses J=7, 80 angles and 720 steps. Those values are part of this entire numerical metric definition and remain unchanged during refinement.

The actual producer returns the final physical world's port and frames. The early development module 5f1213256ad701acda63e0e10b5e12f74e451ba8 had a different CLI path that returned the separately integrated design trace. The old runtime observation 3e12105d8ce6ffb5b6f17ced656fb717cac5d317 instead used prepare(19,23).world(...) and its actual z.port. The corrected published source explicitly follows that physical-world path. Root rebuilt it from the public source after native execution recovered.

Run these commands from the topic directory, with Node.js and no external packages:

    node computations/reverse_6b811939/north_grafted_port.js \
      '{"E":0.675,"L":0.012,"K":0.28}' \
      '{"j":35,"capJ":17,"nr":21,"q":256,"gcq":256,"steps":320,"capSteps":320}' > /tmp/north35.json
    node computations/reverse_6b811939/north_grafted_port.js \
      '{"E":0.675,"L":0.012,"K":0.28}' \
      '{"j":43,"capJ":19,"nr":23,"q":256,"gcq":344,"steps":400,"capSteps":400}' > /tmp/north43.json
    node -e 'const f=require("fs"),c=require("./computations/reverse_6b811939/all_shift_certificate"); const w=JSON.parse(f.readFileSync("/tmp/north43.json","utf8")); console.log(JSON.stringify(c.certificate({n:w.n,mout:w.m},.04,17)))'
    node computations/reverse_6b811939/north_grafted_ball_grid.js \
      '{"E":0.675,"L":0.012,"K":0.28}' \
      '{"j":43,"capJ":19,"nr":23,"Q":256,"gcq":344,"steps":400}'

The physical-world CLI uses lowercase q; the independent cloud reader uses uppercase Q. The shoulder curvature field uses twice the physical radial step count displayed here. Runtime JSON files are not current repository inputs and must not be committed.

## Actual native cold returns

Both complete world commands and the independent cloud command actually finished with exit 0 after recovery. Their physical first-form and curvature audits were:

| Order | North disk J / radial nodes | Physical rays / steps per piece | Actual Gram | Actual sampled C |
|---|---|---|---:|---:|
| 35 | 17 / 21 | 256 / 320 | 8.311453028449688e-7 | 3.312361023349993 |
| 43 | 19 / 23 | 256 / 400 | 3.682582990829197e-7 | 3.3149456619281628 |

At the fine port $(R,p,K)=(1.1755687059890885,-.5300203659386243,.28)$. These values agree with the earlier actual observation up to its stated floating solver/integration differences; the two full words are not described as byte-identical. Each certified word has its own literal finite certificate.

The actual root-native output identities are:

| Runtime output | Bytes | SHA-256 |
|---|---:|---|
| J35 whole north word | 6047 | df1ffbe917f5352b0a3131ec5429703b9490c5bd3138114df30f68359570a514 |
| J43 whole north word | 6437 | c46b3930b32907ff13973511288c7243196b1cc77bc6cb62feb76434641975a3 |
| J43 finite all-shift certificate | 591 | 9f72c98dfc2a4a1e7e4d3d338313b47cbaec8771b6fcf60f45da411924ce583c |
| J43 independent inward-ball cloud | 522 | 3ebf5af9628b94cf088fdb8120acfc438214be8b8faaa9e78612927ebc7a17f9 |

Certificate JSON includes elapsedMs, so a new run need not have the same whole-file hash. Its mathematical outputs must be checked directly. Arrays and receipts remain regenerable runtime output.

The actual sampled C rose by .0025846385781698 between the displayed levels. At a putative whole diameter 3.01551 this alone costs about .007794 in CD. This is a concrete remaining thickness risk. Neither the finite table nor the cloud test below is a continuous curvature or reach enclosure.

## Rigorous finite all-shift lower bound .04

For the literal returned finite word set
$$
 \gamma(q)=n_0+\sum_{j=1}^{43}n_j\cos(2jq)
             +i\sum_{j=1}^{43}m_j\sin(2jq).
$$
The public interval and exact-dyadic winding source proves
$$
 \left|\frac{\gamma(q+h)-\gamma(q)}{2\sin h}\right|\ge .04
 \quad(0\le q\le2\pi,\ 0\le h\le\pi),
$$
using the continuous endpoint limits in h. The normalized loop has winding +2 in q. The full Chebyshev identity, outward binary64 bound, Machin/Taylor trigonometric enclosure and exact winding homotopy are proved in the original all-shift note. No floating atan2 result is used as proof.

The actual native call visited 1,529,175 closed boxes and accepted 764,588 leaves. The grid N was 131072; minimum theta/h widths were 16/32 grid units, maximum depth 23. It returned
$$
 L_\theta=61.044032111546514,\quad L_h=29.902194014943433,\quad
 \epsilon_{\rm comp}=1.0588751558617344\cdot10^{-10}.
$$
The verified trigonometric error was $2^{-48}$, the largest rational interval width $1.2794579197990283\cdot10^{-23}$, and the polygon homotopy allowance $.0014631310316841957<.04$. Its exact theta winding was +1, hence q winding +2. It completed in 1772 ms. The independently evaluated earlier word also passed the stronger .04 assertion with the same box counts, in 17.007 seconds in the available orchestration V8 runtime.

The original .003 bound was insufficient for a simple comparison of these finite levels. The native J35-to-J43 weighted coefficient difference was .01867443917537015, with .006455244945986425 in retained coefficients and .012219194229383726 in modes 36–43. These are finite differences, not a bound on the infinite remainder.

To transfer the stronger certificate to an exact complete boundary it suffices to pay
$$
 \sum_{j\ge1}j\max(|\delta n_j|,|\delta m_j|)<.04,
$$
including both retained coefficient error and every omitted mode. The Chebyshev formula then bounds the perturbation of each normalized shift and gives a nonvanishing homotopy. That complete infinite error bound is still unproved.

## Reused inward-ball necessary inequality

The [sibling R940](../../visible-flex-new-mechanism/results/R940-an-inward-rolling-ball-diameter-and-an-opposite-mirror-ball-bound-constrain-every-plane-of-a-reflected-disk-double.md) already proves the inward rolling-ball diameter principle. It is reused here, without a duplicate result number.

Suppose an actual closed embedded surface has diameter D and reach at least $\tau=D/10$. Its inward centers $F+\tau N$ have pairwise distance at most $D-2\tau=8\tau$. If $C_N$ is any actual lower bound on its maximum absolute principal curvature, then $\alpha=C_N\tau\le1$. Therefore
$$
 C_N(F_i-F_j)+(N_i-N_j)
 =\alpha\big((F_i-F_j)/\tau+N_i-N_j\big)
 +(1-\alpha)(N_i-N_j)
$$
has norm at most $8\alpha+2(1-\alpha)\le8$. Thus $\operatorname{diam}(C_NF+N)\le8$ is a necessary condition for every closed completion containing the actual north piece. No mirror-plane closure assumption is needed.

The second source independently integrates both physical pieces and measures actual Cartesian first and second forms at every radial station. It computes inward normals from normalized cross products. The root-native call had 52,001 first-quadrant point representatives, including the pole. The two physical reflections account for all finite pair distances. A box tree bounded every remaining pair, visited 63 box pairs and explicitly evaluated 169 point pairs. It returned
$$
 \operatorname{diam}_{\rm sample}(C_NF+N)=7.900850838344141,
 \qquad C_N=3.3149456619281548.
$$
The extremal pair consists of the opposed y-axis interface points. Its value plus 2 is 9.900850838344141, below 10. The independent physical-word reader gave 9.900850838271161. These are floating finite-cloud values, not interval enclosures of the continuous surface or verified actual curvature lower bounds.

For this opposed pair, with endpoint coordinate Y and inward normal component of magnitude a directed toward the other endpoint, the direct inequality also gives
$$
 D\ge\frac{2Y}{.8+.2a}=2.9857481230607044.
$$
Curvature requires $D\le10/C_{\max}$ at the same time. Passing the sample condition does not prove tangent-ball inclusion, embedding, reach, or a closed seam.

## Still missing

The independently computed positive south disk has single-pose position and frame discrepancies about .15047 and .29694 at this interface; its full normal and mixed traces disagree too. The two pieces are not called a C² closed surface. Their first-form errors cannot be combined into a whole-body claim.

The preserved early five-material-point value is approximately .63008, and must ultimately be normalized by the final continuous whole-body diameter. The old donor's .659743 is not a witness for this changed north input. Stronger flat-core image-change work is also separate: bare material angular phase leaves the entire image fixed.

Current construction work changes the smooth terminal transition or uses an earlier negative-curvature interface and a genuine signed south sleeve. Such changes define a different entire metric before it is frozen. The whole goal still requires one actual closed body, a strongly C² continuous family, one fixed metric, the material and image changes, all-time reach, and whole-space/time refinement to the original solver tolerance.



## Distinct improved input B: L=.015 with a complete finite .035 certificate

This is a new whole metric input, (E,L,K)=(.675,.015,.28), with the same entire producer and early material marks. It is not a refinement of input A above. Use the exact same J43 settings:

    node computations/reverse_6b811939/north_grafted_port.js \
      '{"E":0.675,"L":0.015,"K":0.28}' \
      '{"j":43,"capJ":19,"nr":23,"q":256,"gcq":344,"steps":400,"capSteps":400}' > /tmp/north015.json
    node -e 'const f=require("fs"),c=require("./computations/reverse_6b811939/all_shift_certificate"); const w=JSON.parse(f.readFileSync("/tmp/north015.json","utf8")); console.log(JSON.stringify(c.certificate({n:w.n,mout:w.m},.035,17)))'
    node computations/reverse_6b811939/north_grafted_ball_grid.js \
      '{"E":0.675,"L":0.015,"K":0.28}' \
      '{"j":43,"capJ":19,"nr":23,"Q":256,"gcq":344,"steps":400}'

These full commands actually returned after the source was rebuilt. The physical-word values are
$$
(R,p,K)=(1.1755532601533492,-.5280290066050725,.28),\qquad
G=3.681095287256268\cdot10^{-7},\quad C=3.2983697906580662.
$$
Its positive north-disk part has sampled Gram 2.6604586119438764e-9. The remaining C maximum occurs in the old shoulder interior, at s=.469125 and angular index 128 in this 256-grid; it is not a new endpoint maximum. The formal-II maximum 3.298499035094594 is a different audit and is not substituted for the Cartesian value.

The independent interval kernel proved the literal finite normalized all-shift modulus at least .035 and q winding +2, including the closed h endpoint limits. It visited 1,508,431 boxes and accepted 754,216 leaves; N=131072, minimum theta/h widths 8/32, maximum depth 24. It used
$$
L_\theta=61.065311932461164,\quad L_h=29.91343437330671,\quad
\epsilon_{\rm comp}=1.0589200613965783\cdot10^{-10}
$$
and polygon homotopy allowance .0014636410760127507. The trigonometric enclosure is the same rigorous kernel as in section 3. The sufficient infinite-boundary transfer budget is now the weighted total coefficient error strictly less than .035, including every omitted mode. No such infinite remainder bound is asserted.

The independent 52,001-point inward-center audit was actually rerun to completion and returned
$$
C_N=3.2983697906580636,\quad G=3.681094972524199\cdot10^{-7},\quad
\operatorname{diam}_{\rm sample}(C_NF+N)=7.852241288469703.
$$
The tree visited 63 box pairs and explicitly tested 169 remaining pairs; the extremum again is the opposed y-axis interface pair, index 52000. It has
$$
Y=1.4453747707149833,\quad N_y=-.841259835670775,\quad
z=1.3925103578402764.
$$
The finite price is therefore 9.852241288469703. The direct axis lower estimate for any closed completion's D is 2.98553438519621, while the same sampled north curvature alone would require D at most approximately 10/3.29837. These are necessary finite diagnostics, not a proof of a continuous normal tube or of a viable completion.

| Actual runtime output | Bytes | SHA-256 |
|---|---:|---|
| B J43 full physical word | 6427 | 3fd468644a1403ef617fb655994573d59e244481995fe0dfd87047c42222e5bc |
| B finite .035 certificate | 590 | 60cf056e2bd8ee84aa7f9522abf47352fdd608bcb72aa15c58f2d151abb2fb37 |
| B independent complete finite cloud | 525 | eb43f676f7ffb48c0e43636424c02367b955f51744fde24c43ca0fc263eb8190 |

The words were also preserved during execution as Git blobs 162295257c4a122f7da87814c2140581e3c87a05, fde9ea840b72a954394932cc4b16713af75a4e7c, and 91bee9a7d5bdfde2698fa02c667f1c6a1b86411d. They are runtime observations, not current tracked inputs; the published parameterized source is the independent reproducible input.

The three earlier root L=.015 terminal attempts had no readable completed output before the workspace reset. They remain unknown, and are not counted as these later successful returns. Subsequent positive-south matching has exposed diagonal north/south pairs missed by an axial diameter screen. The full shared pose, true whole-body diameter, complete boundary matching and fixed-metric high-order convergence must therefore still be solved together.
