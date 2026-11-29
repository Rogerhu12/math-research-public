# Physical return to a noncircular inner sleeve

The public [run 46308272599](https://github.com/Rogerhu12/math-research-public/actions/runs/46308272599), job 141488544462, rebuilt the complete R358 gentle07 donor with all 960 nonzero angular harmonics available. Its native 385-node payload SHA-256 was `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90`. Scientific source was frozen at `8e1199e0c93f7a830896d6ed5d4f9709f979eac1`. The 180 genuinely shaped placements came from the 12 best of 108 circular base placements followed by the 15 certified $(p,q)$ sleeves at each. Eight were independently inspected around the whole material circle. The resulting JSON has SHA-256 `7a179835ec0f57a17b52176a3ed1ce796a0f494660739841ca7465ab288a4106`.

The selected upper annulus starts on the genuine source cut $s_0=.7292$. The reference meridian starts at radius $1.0482754171890625$ and height $.7266922510173695$. The received inner sleeve starts at $z=.96$. The physical bridge length was $1.4679531693636219$ and the donor Hermite window occupied $.44$ of it. The true inner cuff has material speed $.45$ and tangent angle $u-.14\sin(3u)+.02\sin(6u)+\pi/2$. Its common cylinder metric agrees with the other $(p,q)$ sleeves throughout an entire neighborhood of the join. The actual inlet original $\Gamma(u)+s_0e_z$ and the whole native periodic displacement provided the left position and both derivatives. Shifting all material angles by the same phase on every donor and return sheet supplies the phase ports.

| Same unaltered $(p,q)$ field | Initial angular sector | Independent whole-circle grid |
| --- | ---: | ---: |
| Relative Gram operator | .0747882768401 | .0751415472535 |
| Maximum absolute normal curvature | 8.52729577590 | 9.66490987280 |
| Minimum toroidal support | .127132001893 | .127129739088 |
| Maximum norm | 1.61921637684 | 1.61969404097 |
| Mother–arm distance upper diagnostic | 3.50967464759 | 3.50968280952 |

The finer sample used 139 shifted radial stations and 631 shifted angles plus seam and material transition stations. Its minimum radius was $.4255855848124644$, minimum area $.4034783245725948$ and minimum height $.7258226745700871$. Relative to the zero-shape circular receiver at the same placement, the independent Gram peak fell from $.0754231449787$ and maximum curvature fell from $9.67783222125$. The new field still violates the $.115$ normal-radius curvature test. The true six position derivatives differed at the left and right seams by at most $4.45\,10^{-16}$. Physically differentiating the position on interior finite-difference stencils gave a maximum relative discrepancy $3.92\,10^{-8}$, and the independent two parameter-column differences were each below $2.53\,10^{-10}$. These are finite diagnostics. The target here is the reference geometry's 181-angle mean at each meridian station.

## Repair of the angular-curvature defect

A separate full V8 regeneration used the same gentle07 $6144/960/128$ numerical parameters and produced SHA-256 `d7298fdc073a13329a3a963f9057aaf9b4898aae8b04fcdca543e0d72cc4a9e0` for the $385\times9\times961$ binary64 field. At the canonical observation sites this field had maximum curvature $9.66490987705$ at $t=.16820863309352518$, $u=.5400651687884299$. In the meridian, angular and mixed normalized normal directions, the second forms were respectively about $-1.95435,-9.56693,-.46613$. This independent check located an angular-curvature maximum on the incoming long Hermite window.

Write the displacement from the *actual* $\Gamma+s e_z$ in the finite Fourier channels. For physical angular frequency $m>12$, let $d=.6(m-12)$. Given inlet coefficients $(P,V,A)$, define on $0\le s\le w$ the quintic Hermite polynomial $h$ with initial two-jet
$$
\big(P,V+dP,A+2dV+d^2P\big)
$$
and terminal two-jet zero. Replace the old Hermite displacement in this channel by $e^{-ds}h(s)$, extended by zero past $w$. Differentiation shows its actual entrance two-jet is $(P,V,A)$ and its terminal two-jet is zero. This construction leaves the original $\Gamma$, the modes through $m=12$, the seam position and tangents, and the full cylindrical receiver unchanged. It defines one complete $C^2$ bridge position. The new input changes the interior high-frequency propagation and requires its own metric and geometry estimates.

On the independent `d729` regeneration the repaired $(p,q)=(-.14,.02)$ field had sampled maximum curvature $5.45567176185$, support above $.12712946$ and Gram peak about $.07508$ on 71 shifted radial by 2048 fundamental-period angular samples plus radial endpoints. With the alternative exact R351-turning receiver, on 37 shifted radial by 2048 fundamental-period angular sites the four observed $(\tau,K,W)$ triples were $(0,5.19746,.19)$, $(.4,5.43405,.16935)$, $(.7,6.29804,.15560)$, and $(1,8.04481,.14344)$, with upper rounding for $K$ and approximate $W$. These values motivated a canonical `5db6` regeneration and independent shape optimization in `scripts/3f95_short_toroidal_true_solve.py`, source `623baa595c81d3fd0d51025fa58f34b81cc04cdb`. That program evaluates the actual regenerated canonical field before freezing one metric and testing a same-target nested successor. Only the first table is a completed canonical runner result here. Neither the table nor the local diagnostic establishes a continuous curvature or Gram enclosure for an upper arch.
