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
