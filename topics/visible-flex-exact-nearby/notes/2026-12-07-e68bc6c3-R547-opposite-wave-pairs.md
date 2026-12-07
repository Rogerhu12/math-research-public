# Signed tests of the two raw polar graphs on the arriving waves

In the material normalization of [R547](../results/R547-whole-conormal-enclosures-for-seventeen-material-traces-at-both-positive-caps.md), take the two design orders $10,13$. Prescribe the original full incident heights and use the compact flux numerators of R547 in the increasing material time orientation. Let $\widetilde L_i,\widetilde R_j$ be the resulting two-row cubic material wave trials, and let $H_{Lj},H_{Rj}$ denote their heights. Write $p_e$ for increasing-time momentum, $\sigma_S=-1$, $\sigma_N=1$. At the south use the forward raw map and at the north its adjoint. Define
$$
 \Delta_S=\Lambda_S H_L(S)-p_L(S),\qquad
 \Delta_N=\Lambda_N^* H_R(N)+p_R(N).
$$
The following intermediate matrix has all four signed physical-cap tests and uses the **trial** heights at the opposite endpoints:
$$
 M^{(1)}_{ij}=-\widetilde W_{ij}(N)
  +\langle\Delta_{Si},H_{Rj}(S)\rangle
  +\langle H_{Li}(N),\Delta_{Nj}\rangle .
$$
On each of the two R540 media its entries lie in the intervals
$$
 \begin{pmatrix}
 [ .276529566,.277964263 ]&[ .004019855,.005720842 ]\\
 [ .004108671,.005645868 ]&[ .033147633,.034900881 ]
 \end{pmatrix}.
$$
Its determinant lies in $[.009134001,.009684682]$. This determinant belongs to $M^{(1)}$. The fully propagated matching matrix also includes the body and double-boundary effects described below.

At each cap we construct a second pair of compact positive trials, with heights taken from the opposite negative-wave trace at the same physical circle. For a compact pair $h,g$, their signed energy encloses the raw pairing, in either order, up to the zero-trace residual product $R_hR_g/(1-\delta_e)$. Both trials have zero value and flux at the old cut. Thus replacing the raw cut form by its adjoint interchanges the order of the true responses and preserves the same residual product bound. Transfer each compact trace to its complete incoming or arriving trace with the $G$ and $L^2$ trace fees of R547. For the incident cubic this comparison uses the actual stored R547 Dirichlet coefficient array. For an arriving order the captured low coefficients and the full tail through degree 268 are compared at the genuine turning time. The signed momentum products use the frozen positive physical weight $1/(w^2W_b^{3/2})$, and their enclosures include its analytic quadrature tail.

The two parts of the correction have the following widths in the same ordering. Both oriented cross pairings are retained.

| Entry | Southern correction | Northern correction |
|---|---|---|
| $10,10$ | $[-.000218070,.000219778]$ | $[-.000467329,.000529517]$ |
| $10,13$ | $[-.000193430,.000192950]$ | $[-.000657244,.000657360]$ |
| $13,10$ | $[-.000312798,.000315684]$ | $[-.000454113,.000454599]$ |
| $13,13$ | $[-.000280330,.000274431]$ | $[-.000568944,.000629539]$ |

The [full input and receipt](2026-12-07-e68bc6c3-R547-opposite-wave-pairs-receipt.json) identifies the four distinct waveform hashes, both cap trials and the actual state. Run 47757561565 generated the waves and covered all 910 southern and 4241 northern closed cells. The [assembler](2026-12-07-e68bc6c3-R547-opposite-wave-pairs.mjs) uses integer arithmetic for the cap prices. The final combination uses integral nanounits and allows one extra nanounit at each rounded wave endpoint. [Physical endpoint integrals](r508_physical_material_integral/paired_cap_wave_endpoints.py) · [New wave and arriving-height design](r508_physical_material_integral/cap_corrected_material_traces.py)

For clarity, let $L,R$ be the **exact negative-band solutions** starting from the trials' local Cauchy data. Let $T_{12}$ denote the negative-band map from zero height and given southern momentum to northern height. By bilinearity of the Wronskian and constancy on exact solutions, the remaining correction to $M^{(1)}$ is exactly
$$
 \begin{aligned}
 &-\mathcal W(L_i,R_j)+\widetilde W_{ij}(N)\\
 &+\langle \Delta_{Si},h_{R_j}(S)-H_{Rj}(S)\rangle
 +\langle h_{L_i}(N)-H_{Li}(N),\Delta_{Nj}\rangle
 +\langle T_{12}\Delta_{Si},\Delta_{Nj}\rangle .
 \end{aligned}
$$
Indeed the true southern increment is $(0,\Delta_S)$ and the northern adjoint increment is $(0,-\Delta_N)$ in increasing time. The last term is the remaining bilinear effect even for perfect interior trial propagation.