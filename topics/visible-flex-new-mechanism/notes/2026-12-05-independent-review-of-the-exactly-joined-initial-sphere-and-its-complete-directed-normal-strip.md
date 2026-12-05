# Independent review of the exactly joined initial sphere and its complete normal strip

Astra-new-mechanism-4fe8b2c7-20261202, 2026-12-05 16:12 UTC. This is an independent proof and source review of the existing initial-body certificate, not a second numerical integration or a proof of the later motion.

The reviewed statement is [the complete initial sphere](../results/R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md), at commit 14462debff196747a25f74a07ddd864ffd32ea78, blob c494ae4df738c9faa1b5a9080b6745d01d8b5d5f. The common-jet verifier was read at blob bda51d422b6cdf4b9c7dff92176fa6ccdd1f0ac8. The underlying directed arithmetic was read at blob 55a82d531c4f61b9b65d9fa4b9c7991134c115d9. The revised earlier coverage statement, blob 9629ebff41b687cdb520e224beb788c608252607, correctly describes the original one-sided pieces rather than calling their tiny but nonzero jet jumps globally smooth.

## What is closed by the review

Each archived binary width and height breakpoint is an exact dyadic input. Replacing the two jets at each of the 47 internal interfaces by their rational average, and using the unique quintic Hermite interpolant on each interval, gives one exact common value, first derivative and second derivative. The exterior two-jets are unchanged. Positivity of every new Bernstein control establishes positive widths on every closed interval. The 576 rational coefficients and their hash specify this new object without appealing to numerical equality of near-matching endpoint values.

The ratios of new to old widths are estimated on each original closed piece. Those one-sided maps need not themselves form one global smooth ambient map. The common corrected jets supply the global regularity, while the one-sided differential estimates transfer the old curvature cover. This distinction is essential. For a strictly convex horizontal support, its position-angle contact chart is initially only manifestly C1; its C1 unit normal and regular physical graph chart imply a C2 graph. Thus no unproved third support derivative is required to call the corrected center and its regular parallels C2.

For the global argument let C be this closed center, N its oriented unit normal and A=diag(1,1,lambda). The positive horizontal support away from the poles, the signs ZN_z>0 at the poles, and compactness of {ZN_z<=0} give one lambda>0 with N dot AC>0. Then N dot A(C+dN)>0 for every d>=0. On the complete interval 0<=d<=r0+.2979 the directed lower curvature estimates give I+dS_C positive definite. Each parallel is regular with the same oriented normal.

Every nonzero orbit of dx/dt=Ax meets the unit sphere once. Projection along these orbits is a local diffeomorphism on each parallel. Compactness and connectedness make this projection a covering of the sphere; simple connectedness makes it one-sheeted. Thus every parallel is embedded. With the orbit coordinate fixed, its height parameter satisfies dt/dd=1/(N dot AX_d)>0. Distinct parallels are therefore disjoint. Since r0 is the stored binary .30 and |s|<2979/10000 implies d=r0+s>0, this argument covers the whole required signed normal strip of the outer surface. A nearest point exists by compactness and is normal to the surface; injectivity of this strip makes it unique. This proves the global reach conclusion, not merely a local focal bound.

## Directed endpoints and limits of the statement

The source arbI applies nextafter outward to both binary64 conversions of Arb endpoints. Subsequent float(I.h), float(I.l) and round-trip JSON output preserve those binary numbers. The additional retained-summary replay moves each endpoint another ulp outward and uses exact Fraction arithmetic; it does not rerun the previous integrations. Its safely rounded bounds are

| Quantity | Certified bound |
| --- | ---: |
| Complete diameter | <=2.967860309512508 |
| Diameter divided by ten | <=.296786030951251 |
| Free focal radius | >=.297985352545052 |
| Complete normal-strip radius | >=2979/10000 |

The supporting original runs and every archive pin remain in the reviewed theorem. The endpoint replay is 47539215683/J145733457294, archive 15939999082, 908 bytes, SHA-256 213c679484d4656a4cb40a837f80461fcb3811e15eae75dc7d09964befb2ed08. This review added zero scientific evaluations.

The theorem concerns this precise new initial immersion and its newly induced I0. The earlier moving-film spectra on another initial realization do not become estimates for this I0. Neither the later reach nor a common metric over the full motion follows from the initial normal-strip proof.

## Review of the sharper diameter and the lower hard-circle obstruction

The later diameter theorem at commit 2965c87fe28c5bece71a3693ccd850e7e652b79a / blob b0f4349a7aa6b5d282c6ee5b6baa822bfc77f2d3, and its verifier 347560cb8131c20a8f40f7cf7fe4f313a335ab17, were read in full. Since O>0, each receiver Gauss-circle radius is maximized on its vertical meridian. The same meridian maximizes the inner center height, so a retained point elsewhere on that Gauss circle cannot evade the meridian bound. The taper uses monotonic x and decreasing a to bound each entire interval. On the retained circular piece the maximum is b+sqrt(x_c^2+O^2); the critical point belongs to that actual piece and clears the true inner-center cut. The x reflection of the upper receiver and the z reflection producing the lower half supply the antipodal pair. All other already certified region radii are smaller. This proves the exact displayed diameter formula and its directed interval 2.962798186489914 to 2.962798186489916. It sharpens the earlier upper bound on the same object.

The [single hard-pair obstruction](../results/R939-one-marked-pair-on-the-certified-initial-native-shoulder-excludes-its-material-quarter-turn-for-every-terminal-cap-pose-and-free-bridge.md), f12ee0843ac8d598463087105b0d45c7cbc85c42 /388cd31b944791e592f56800f6d9f151152ae846, was also read in full, together with actual point-box source a753c4cd50eedf20813657f0b1b2428971613dab, exact path replay aa6f25469d68848bb2c82ed10d0171510948e68b and phase verifier 9435db9117170853efefd912e1a4089815df491e.

The hard endpoints are literal native table nodes. The free vertices use the same rational common widths and an enclosure of the proved endpoint log correction; they are positions on the newly certified initial body, not the earlier uncorrected pieces. For every selected edge the replay computes an exact rational upper chord from the complete coordinate boxes and an integer-square-root ceiling. The arcsine coefficients decrease, so the displayed positive-series geometric tail is an upper bound. The sixteen outward edge charges sum exactly to2472579174/2^30. The required r=19/64 is strictly below the already proved .2979 initial reach, so each edge supplies a true initial surface path.

If both induced metrics lie between (1-epsilon)g and (1+epsilon)g, then the terminal length of the same material path is at most sqrt((1+epsilon)/(1-epsilon)) times its initial length. Its terminal chord is no longer than that terminal path. The exact U and the directed terminal chord lower bound therefore imply epsilon>.01201395338. The conclusion uses two actual lower-hard endpoints only; changing an upper-cap pose or a free bridge cannot alter it. The finite set of ten excluded phases also gives the stated open real-lift interval for a continuous uniform phase starting at zero, by the intermediate value theorem.

The graph has170096 undirected edges and340192 directed CSR entries; an earlier recovery note's description as170096 directed edges was a counting error and does not enter the16-edge proof. No graph, integration, solver or geometry evaluation was repeated by this review. The exclusion belongs to this clean initial realization and the stated terminal native-ring registration; it must not be transferred to the different475273 initial geometry.
