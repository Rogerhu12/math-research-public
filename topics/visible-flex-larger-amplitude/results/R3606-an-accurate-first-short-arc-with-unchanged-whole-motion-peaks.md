# R3606. An accurate first short arc with the same whole-motion comparisons

On the fixed R3526 initial surface let
$$
 a=.013671875,\qquad b=.015225383132953851,\qquad u=(t-a)/(b-a),
$$
with the displayed binary64 clocks interpreted exactly. The entire sphere has true relative Gram price below $.009990022531$ ppb throughout $[a,b]$. Its marked half-distance decreases by more than $.00102654$. This arc can be inserted into the last three levels of R3602 while keeping all eleven strict whole-motion comparisons and the same initial map, metric and time domain.

## Exact fields and the full metric

Use the complete source of [49189915607](https://github.com/Rogerhu12/math-research-public/actions/runs/49189915607), with `BLOCK=1, STAGE=0, PIECE=EDGE=1` and `SELECT=[1,2,0,100100000000,8]`. The underlying physical maps and rational time dependence are those of R2151 and the registered layers in this source; no reference map is refitted.

For degree $m$, let $\ell_j^{(m)}$ be the cardinal polynomial at the exact nodes $(1-\cos(j\pi/m))/2$, including both endpoints. On the $(434,284,83)$ layer interpolate the two stored endpoint fields affinely and add its seven interior rows with $\ell_j^{(8)}$. On the native $(1229,768,92)$ layer interpolate `edges[1:3]` affinely and add the fifteen interior rows of `correction[1,0]` with $\ell_j^{(16)}$. These endpoint and interior rows come from artifact 16705998800. The interior endpoint rows vanish exactly. The source's sewing rules define the actual Cartesian fields in both charts.

Add the affine $(603,390,68)$ common-reference shifts and the affine $(1229,768,112)$ finish from 16702871724 exactly as in `common_shifts` and `first_high`. The latter retains the full 112 angular coefficients, including at $b$. The common initial row is R3526's and the right endpoint is exactly the map $Z_b$ of R3550. In particular, the extra layers are not discarded when evaluating either the reference or the motion.

The signed temporal product calculation uses degree 16 position controls, both signs of the full Gram matrix and multiplier $100100000000$. It covers every one of the $1836+1190$ radial cells, with the angular interpolation and arithmetic reserves of R3539. In shoulder parity order the least margins exceed $2.63757\cdot10^{-6}$ and $5.25449\cdot10^{-8}$; in disk parity order they exceed $.02604925$ and $.23082803$. The recursive dyadic temporal intervals cover each whole cell, as checked by the exact sum of their lengths. The directed tangent remainder is below $6.270237\cdot10^{-18}$. Including this remainder, the physical squared-length error is below $9.990022531\cdot10^{-12}$, giving the stated ppb bound. This controls the full rational motion between time nodes.

## Geometry and marked decrease

[49189915626](https://github.com/Rogerhu12/math-research-public/actions/runs/49189915626) applies the full temporal geometry test at position degree 32 and curvature cap $3.02378$, on all $1836+1204$ cells.

Chart | Regular stretch | Signed curvature margin | Raw time remainder
---|---|---|---
Shoulder | $>.2103004$ | $>5.95755\cdot10^{-5}$ | $<1.10556\cdot10^{-54}$
Disk | $>.81765726$ | $>.00212176$ | $<3.499898\cdot10^{-51}$

The corresponding weighted displacement-jet masses are below $.08784354$ and $.92880944$. Against the original R2151 surface at the same clock, position and the two regular differential columns are bounded respectively by
$$
 (.00004584475,.00020619083,.00038726735),\qquad
 (.00011716997,.00113222140,.00275627503).
$$
These bounds and the regular stretches put the normal difference below $.0096$ and the position difference below $.00088$. Together with both curvature signs, R3179's full support argument gives embedding and reach $>.3307>.1D$. The sewing equations give spatial $C^2$ regularity, and the finite polynomial and rational expressions give continuity into that topology.

The directed marked half-distances at the endpoints enclose
$$
 1.3661237497769277138,\qquad 1.3650972081455160338.
$$
On the whole interval their derivative with respect to the physical clock lies strictly between $-.661541411294$ and $-.660028146485$. This proves the stated decrease along the forward arc.

## Join it without losing any old peak

All twelve levels have the identical $Z_b$ at their first prescribed positive clock $b$, by R3550, R3590 and the inherited endpoint in R3574. Put $c=a/2$. On every level traverse its entire old interval $[0,b]$ over $[0,c]$ by the common clock $t\mapsto bt/c$. Retain every old map on $[b,1]$ at its original time. For the earlier levels hold $Z_b$ on $[c,b]$.

On the last three levels instead traverse the proved arc backwards, from $Z_b$ to its value at $a$, on $[c,a]$, then traverse it forwards at its stated clock on $[a,b]$. Each join is equality of the entire spatial map. Thus the new motion remains continuous into spatial $C^2$; no assertion about continuity of its time derivative is needed. All prescribed positive times other than $b$ are later than $b$, and remain unchanged. The strict endpoint accuracy supplies a time neighborhood at $b$ as well. Initial and final maps, visible displacements and the existing later accurate intervals are retained.

The old motion is still traversed in its entirety. Consequently the new whole-motion peak is exactly the maximum of the old peak and the added arc price. Every old peak exceeds $.44534$ ppb by R3574 and the strict comparison chain, whereas the added arc costs less than $.01$. Every whole-motion peak is therefore unchanged, and all eleven strict decreases persist exactly. This insertion proves accuracy on the stated interval; the remaining early time interval and the other uncovered times still require refinement.

Source ZIP and state SHA-256

    9851996014e9274b733ccf47b2a9661cfa39e41fed3569bb49caa06dffe6e98a
    8a311bd2f657274e4b85985103d489684f53091bede71adfcf717e8efe734839

Gram reports in job order, then shoulder and disk geometry reports

    ae8307bbd697ad9fda9c0c9f098fa70fc85df0912528bd1f5c24229ef8855495
    e83332d598e8d3e513e9075bf5b5639abaab3bdcfe968b89752b172edc7bc884
    6a83d376dc3b4b6ced22cb2972c4b609836665ff1090517cdc3ccad3f1bfa2aa
    aa8e6f28f5437dea567f7cbcae91224f584708a429090c2152dcfbb94ed6b892
    31529fa46713c2b58bb1c68fdc53fe3dea496afa3c5c123967b564633750508c
    d69a35471589c5986424f5dfb08b1b28808ce4b259897607b209dd34f30050e6
