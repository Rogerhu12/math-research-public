# The complete untested high-angle load of the 360-cosine response

For the actual 360-cosine solution of the bordered linear Gauss equation
at R607, leave the original source and all physical controls fixed. Test
its *unprojected* material defect on arbitrary radial $H^1$ amplitudes
in every untested physical cosine of index at least $K$. At $K=4096$
the resulting full weak norm, with both natural polar maps, is below
$4.70\,10^{-18}$. At $K=20001$ its material volume and two-cap
contributions are below $1.625\,10^{-58}$ and $2.394\,10^{-64}$,
respectively. On each of the 4119 original cells the entire strong
volume tail beyond index 20000, summed on $|\Im\theta|\le .0009$,
has absolute value below $3.031\,10^{-19}$. These are load estimates
for the actual linear response. They do not invert a remaining wave or
settle the intermediate untested indices.

Use the four groups and their separate energy and strong derivative
bounds from the two-consecutive-cosine calculation. The norm on all
test amplitudes is the original material Hilbert sum, with angular
derivatives at physical frequencies $3k$. For the original low field
and coordinates, the one-mode body coupling bound above 354 is
$10000e^{-.015(k-354)}$; the direct parameter price is bounded by
$20000e^{-.015k}$. The old actual density on the same .005 contour
contributes $4e^{-.015k}$. Summing the square of each coefficient bound over
all $k\ge K$, then taking the square root, costs less than seven times
its first value since $49(1-e^{-.030})>1$. Retain the full low and
parameter norm, including the already bounded change induced by the
five new components. For each new input index $j$ use the smaller
of $3500e^{-.015(K-j)_+}$ and 120. The former is the summed
single-coefficient bound when $K>j$. The latter simply tests against
the entire field: $25.61+2(3.09)+21.26+66.22<120$. When $K\le j$
only the latter estimate is needed.

For the low cap-to-high angular tail the earlier weighted cap price
sums in the same way, at cost $7\cdot10^{14}W^{-(K-354)}$ for
$W=1.014$. For each new input $j$, the corresponding polar price
is $14\cdot10^9W^{-(K-j)_+}$ when $K>j$: the input has frequency
at most 60000 and every such output has frequency at least 27309, as
required by the original two-cut trace estimate. There is an additional
bound valid for *every* input group and every untested output. The
reference caps $.225620999|D_\theta|$ and $.143429934|D_\theta|$
are diagonal and have zero action from selected into untested indices.
The complete actual polar errors in $H^{1/2}\to H^{-1/2}$, after the
two material trace factors, are at most
$(.000090+.000017)1.26^2$. Take the smaller of these complete cap
bounds before summing the group prices. The northern metric homothety
has its own $7W^{-K}$ allowance per unit physical parameter in this
norm. Both cap maps include the captured output mean, which is
orthogonal to the tail test. The physical compact field and its body
column are included with the same held convention as before. The
original gauge and phase equations vanish by construction of the full
360-cosine solve.

For the pointwise *volume* read take $K=20001$, beyond every admitted
index. The original source, parameters, and whole new low field have
the same established strong bound $10^6$ on the .004 contour. For
the four new groups the material $L^2_\theta$ norms of all six real
value, first and second partials on any cell are below
$U=(10^{-30},2\,10^{-35},10^{-46},10^{-49})$. The positive
transport formulas with the four separate energy and force enclosures
verify these numbers; no new solve is required. For an output $k$
use the full nondivergence coefficients of the actual operator,
including the type derivative and both Codazzi terms, on the same .004
contour. In the normalized real Fourier convention the per-input
bound $50000e^{-.012(k-j)} U_l$ holds for every member $j$ of
group $l$. Thus on a physical strip of width $0\le s<.004$ the
entire strong tail, including its negative Fourier partners, costs
$$
 \frac{2e^{3sK}}{1-e^{-(.012-3s)}}
 \left[10^6e^{-.012 K}+
 50000\sum_l U_l\sum_{j\in l}e^{-.012(K-j)}\right].
$$
This estimate uses the actual grouped radial response of the solved
field and the Fourier decay of its known coefficients. The cap terms
above remain weak natural rows and are not included as pointwise
volume densities.


[Preceding estimate](2026-12-10-e68bc6c3-R633-two-consecutive-physical-cosines.md).

Sources: [r633_all_untested_high_material_rows.py](r508_physical_material_integral/r633_all_untested_high_material_rows.py). Run the linked Python calculation with no arguments.
