# R2687. Free normal height recovers less than one tenth ppb in the full .972 transfer between the two initial spheres

For a material normal displacement of an immersion $X$, choose the convention $II=-dX^{T}dn_X$. Then
$$
g_{X+f n_X}=g_X-2f II_X+f^2 III_X+df\otimes df .
$$
In particular, transporting the same height from $E$ to $Y$ cancels $df\otimes df$ exactly. If $F_0^{B}=(E+f n_E)\circ\phi$, the transported metric error is precisely $\phi^*(g_Y-g_E-2f(II_Y-II_E)+f^2(III_Y-III_E))$. This identity uses the same material diffeomorphism on both sides.

For the actual R2698-to-B transfer R2667 supplies the material displacement $D=F_0^B-E$ and the polar field $A=Y+QD$. At time .972 two held meshes give $\max |n_E\cdot D|=3.32577,3.32220$ and $\max |D|=3.33146,3.32753$, in units of $10^{-9}$ length. Restore $A$'s full derivative including $(dQ)D$. Write $R=W(g_A-g_B)W^T$ and $B=WII_YW^T$, where $Wg_BW^T=I$. At each point fit a signed height $k$ by minimizing $\|R-2kB\|_{op}$ over the interval $|k|\le\|R\|_{op}/\|B\|_{op}$, which contains an unconstrained minimizer when $B\ne0$. The Frobenius minimizer gives a second physical direction. The maximal spectral heights are below $6.88\cdot10^{-10}$ on these meshes.

Project the three actual world-position fields $(Q-I)D$ and the two $k n_Y$ separately into the rim-, waist- and pole-constrained 40-pair quintic Cartesian spline space. Angular least squares is followed by a sparse radial solve using the exact coefficient identifications of the physical basis. The held error below is the complete recomputed Gram, including derivatives of the projected heights.

| Actual .972 field | Shift .317, ppb | Shift .863, ppb |
|---|---:|---:|
| R2634 original B position | .022608 | .022952 |
| Full polar transfer, projected | 14.06530 | 14.05787 |
| With spectral normal height | 13.97273 | 13.97325 |
| With Frobenius normal height | 14.52437 | 14.52513 |
| Five-field fitted combination | .022688 | .022748 |

The first-order pointwise spectral model predicts 13.97942 and 13.97157 ppb. Its improvement is small even before the spatial fit. R2671 independently bounds the stronger R2663 member of the **original** B family by $1/52$ ppb. These transfer experiments concern the displayed fields at one time and provide no lower bound for arbitrary pairs of real embeddings.

[Workflow and input hashes](https://github.com/Rogerhu12/math-research-public/blob/84c7085b7aba7c7c3cd5e24d6451e0849d7b92e3/.github/workflows/larger-6b811939-relax-the-true-normal-height-in-the-transfer-to-the-original-b-sphere.yml) · [run 48971874822](https://github.com/Rogerhu12/math-research-public/actions/runs/48971874822). The output SHA-256 values are `2925d8c350a2ed24ac18c584ff9f829af1234300d628fba89ddcd6f8fd78e1a8` for the spatial fields and `6df2e1a3a0431d05cd5e85711966402822e58b596121f53990e92dfe609d3629` for the complete report.
