# The frozen-column comparison in the physical meridian source

**Proved.** In the original reference-to-physical conversion of the three unshifted meridian responses, the positive charge called `known_change` can be replaced by
$$
 B_{\rm conv}<1.983\,10^{-19}.
$$
All field, scaled-metric, normalization, original residual and rounding charges remain. This estimates the difference of the two frozen columns used in that conversion. The complete auxiliary-column removal and the current-state operator estimates remain separate.

## The actual column and its two continuous test sectors

Use the frozen profile and its original R497 normalization from [FrozenBorder.model](r508_physical_material_integral/material_terminal_kw_slab.py). Its low and high signed cubic tapes are exactly the two borders with first indices 0 and 97 in [sources/prepare](r508_physical_material_integral/material_terminal_load_budget.py). The second band therefore starts at physical angular frequency 291; its first stored coefficient receives the nonzero-frequency Parseval weight two. The scaled amplitude column is a separate first entry and is not discarded.

On each complete material cell the code retains the maximum tape radius `er` and the variation `width` from a fixed angular vector on that cell. In its notation,
$$
 W=.05\,K_0+(10^{-10},10^{-10},10^{-9}),\qquad
 w_\kappa=\sum h\left({e_0^2\over W_v}
                    +{e_{97}^2\over 291^2W_\theta}\right),
$$
$$
 z_\kappa=\sum h\left[{h\over11}
                \sum_{b=0,97}(\mathrm{width}_b+e_b)\right]^2 .
$$
All code inflation factors are already included in the reported upper bounds.

[Run 48011119382](https://github.com/Rogerhu12/math-research-public/actions/runs/48011119382), lower endpoint job 147289052113, at scientific commit `824c8df24d246681a901ed2ab41b193ede0abad8` gives
$$
 w_\kappa<1.463023\,10^{-7},\qquad
 z_\kappa<2.353897\,10^{-11},\qquad
 \max K<4.266747\,10^{-5}.
$$
The [actual endpoint source at this commit](https://github.com/Rogerhu12/math-research-public/blob/824c8df24d246681a901ed2ab41b193ede0abad8/topics/visible-flex-exact-nearby/notes/r508_physical_material_integral/material_terminal_matched_endpoint.py) prints
`K=(aux-floors+1e-21)/1.05*(1+1e-9)`.
Since `aux=1.05*K0+floors`, printed K already bounds K0. Consequently
$$
 \max W<.05(4.266747\,10^{-5})+10^{-9}<2.135\,10^{-6}.
$$
This is the original positive weight of this certificate; it is not identified with a later common comparison weight.

Let $\Pi$ be the original continuous P6 projector and $Z$ its zero-node, derivative-orthogonal complement. The established projector estimate safely gives
$\|\Pi u\|_{H^1}\le2.533\|u\|_{H^1}$, while
$\|(u-\Pi u)_\tau\|_2\le\|u_\tau\|_2$.
On the retained tests the frozen-column difference thus costs at most
$\sqrt{(\max W)w_\kappa}$.
On Z the fixed angular vector integrates to zero. The true row costs at most $\sqrt{z_\kappa}$ after subtracting it. The reference cubic also costs at most $\sqrt{z_\kappa}$, because its variation is bounded by the same `width+er`. Keeping both contributions avoids any assumption about a zero extension of the reference row. Therefore the full continuous ordinary dual satisfies
$$
 \|c_\kappa^{\rm true}-c_\kappa^{\rm ref}\|_{H^1{}^*}
 \le2.533\sqrt{2.135\,10^{-6}\,1.463023\,10^{-7}}
       +2\sqrt{2.353897\,10^{-11}}
 <2\,10^{-5}. \tag{1}
$$
This includes all 4119 radial cells and both frozen angular bands. Exact rational squaring verifies the two square roots are below $5.590\,10^{-7}$ and $4.852\,10^{-6}$; their displayed combination is below $1.111995\,10^{-5}$.

## Substitution in the existing physical residual

The [original consumer](r508_physical_material_integral/material_terminal_explicit_trial.py) sets
$$
 \bar\eta=1.308\,10^{-16},\quad \bar\kappa=8.483\,10^{-19},\quad
 \mathrm{scaleDiff}=\eta_{\rm fee}\bar\eta+20\bar\kappa,
$$
$$
 B_{\rm old}=\mathrm{bank}+\mathrm{scaleDiff}
             +\mathrm{fbase}+2\,10^{-20}<1.716416\,10^{-17}.
$$
Only the explicit $20\bar\kappa$ term is replaced using (1). The sum of all other positive terms is below $1.9817\,10^{-19}$, allowing more than the last-decimal rounding reserve in the original upper. Hence
$$
 B_{\rm new}
 <1.9817\,10^{-19}+2\,10^{-5}(8.483\,10^{-19})
 <1.983\,10^{-19}.
$$
The [original residual proof](2026-12-08-e68bc6c3-R606-explicit-meridian-residual.md) and its run 48041802223 supply the other terms unchanged. In particular, its complementary formula is
$$
 \mathrm{refZ}=\sqrt{zz}\,P_{\rm zero}+\mathrm{bank}+B_{\rm old}.
$$
The additional bank charge in this formula remains after substituting $B_{\rm new}$. Both genuine polar terms, both gauges, the scaled metric column and all subsequent source terms also remain.

The frozen profile remains the same in the R607 source decomposition. The [complete raw/type identity](2026-12-08-e68bc6c3-R607-complete-raw-type-source.md) adds no new kappa difference. The independent complete auxiliary removal, bounded previously by $4.329382(7.222649\,10^{-20})$, is still paid. This refinement supplies a source comparison; it does not prove a full angular inverse or a nonlinear zero.
