# R4351. Five pressure strips in the signed initial form

Use the same unpatched arc 36 and metric as in R4195 and R4251. Its full price is below $.405945$ ppb, without changing either endpoint or the initial surface.

Use [49350524275](https://github.com/Rogerhu12/math-research-public/actions/runs/49350524275) on all six refined portions of original strips $72,73,80,82,83$. Take $N=144,\ M=4752,\ L=576$ in R4195. Split each block of clock steps into successive groups of 15 with a possibly shorter last group, adjoining a last remainder of one or two steps to the previous group. Keep the original linear pressure weights. Thus every group has between three and 17 steps, and the extra sample on each side for the background is still on the original uniform local cosine-angle grid.

Let $F=W^tB_0W-I$ for the background initial Gram $B_0$ in the same frame as in R4195. Let $R$ denote its framed residual including pressure. At each filtered node instead of using the norm of the result $h$ use
$$
 s(h,F_*)=\max_\pm \lambda_{\max}(\pm h-.4F_*),
$$
with $F_*$ filtered by the same time-independent background rule, including the radial filter. The time filter leaves $F$ fixed. The angular filter uses reflection, including on the pressure seams where both one-sided pressure tests use the same smooth background filter. Constants are preserved. For $\|h\|\le .28$ the implementation may charge $\|h\|+.4\|F_*\|$ instead.

Denote the maximum reading by $A$. Keep $\delta$ of R4195 with the sharpened $.00016$ and increase the final $.00003$ to $.000031$ for the additional frame operations. Indeed the initial framed Gram is already evaluated in R4195, with $2\cdot10^{-7}$ in the frame defect bound. Multiplication by $.4$ and both filters amplify this by at most $.4(5/3)(5/2)$, and the remaining arithmetic on matrices of norm below $10$ fits $10^{-7}$ by the two by two eigenvalue formula. Use the same time and angular leakage $\ell$ as in R4195, including the pressure derivative charges, but excluding $.000051$. Put
$$
 D=\frac{A+\delta+.8Ke_r}{1-e_r}+\ell+.5K e(398,2M)+.000051 .
$$
Here $K$ bounds $\|F\|$ as in R4195.

To check the radial step fix the actual angle and time. Let $Z$ denote the interpolated residual as a radial polynomial, and $F_1$ the corresponding angular interpolant of the radial polynomial approximation to $F$. For positive cubic stencils interpreted by the R3227 filter mixtures, each signed eigenvalue at the radial tests is bounded by the same $A$ up to arithmetic, by convexity. The angular cubic interpolant has row norm $1.25$. In bounding the unknown radial maximum $S=\sup s(Z,F_1)$ the radial errors apply to the two polynomials $\pm Z-.4F_1$ separately. Their full norms are bounded by $S+.8\sup\|F_1\|$, using also the opposite sign. Thus one may use $.8Ke_r$ there with the following small adjustment. Before radial interpolation, the angular approximation differs from its target by at most $K e(398,2M)$ plus the radial approximation cost. In particular $\|F_1\|\le K(1+e(398,2M))+10^{-7}$. The excess $.8e_r K e(398,2M)/(1-e_r)$ and angular error $.4K e(398,2M)$ together are covered by $.5K e(398,2M)$ since $e_r<.00003$. The remaining $.8e_r10^{-7}/(1-e_r)$ costs below $3\cdot10^{-12}$. Charge this and the radial approximation of $F$ to the extra arithmetic reserve above. This proves the bound $s(R,F)\le D$ after R4195's returns, with no temporal cost for $F$.

The price bound in the pressure reference is therefore
$$
 \frac{.4+(D-.4)/(1\mp K)}{1-2.2\cdot10^{-9}},
$$
using $1-K$ if $D\ge .4$, and $1+K$ otherwise. This follows by division on each unit vector. In strip order $82,83,72,73,80_{\rm left},80_{\rm right}$ the six prices before the final scalar allowance are below $.405944427,.405018307,.402088829,.399065387,.310566251,.398929934$. The new maximum before the last scalar allowance is below $.405944427$. For the retained interior strips R4195 has no other original row at or above $.39$ except 26, whose reported bound is below $.408026$. Deduct $.00571$ there and keep the exterior and disk of R4251. This gives the claimed bound.

SHA-256 of the report

    cd262e5f1287a4228e76958e9a6bdf1fd064cda33206e0926b827531580508b1
