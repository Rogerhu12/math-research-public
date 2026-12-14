# R3561. A material witness inside piece 4

With the initial metric of R2698, the true price of the R3485 motion on the closed fourth piece lies in
$$
 (.57582651380741,.697418)\ \text{ppb}.
$$
The upper bound is R3481. The lower bound is attained as a strict inequality at an interior clock. In particular it survives any replacement confined to piece 9.

[Point calculation](https://github.com/Rogerhu12/math-research-public/actions/runs/49353130431). Take the zero-based shoulder cell 580 among the 1125 intervals in the R3349 partition for piece 4. With local coordinate in $[-1,1]$, longitude in radians and clock in the original time domain, take respectively the binary64 values
$$
 .24977647816722684,\qquad .7308566242726255,\qquad .09862899716526331 .
$$
The clock lies strictly between $.08333333333333333$ and $.16666666666666666$. The choice used the 17 cells inspected in R3481. None of their measured grid maxima serve as a lower bound.

Use the R2151 position and the old B endpoint offsets with affine time weights, including the three static layers and the $(164,107,62)$ endpoint fields. Include the seven interior displacement columns of the degree-eight piece with their cosine-grid cardinal weights. Add the R3179 piece-4 correction of artifact 16654831295 using its own knots and $(180,123,66)$ basis. Here the 17 values define the not-a-knot cubic spline sampled at the 33 time nodes for the degree-32 interpolant. Include $W$ and the R3362 degree-eight field with columns $Z_{i,1}-Z_{i,0}$ for $32\le i\le40$ of artifact 16666379906. The reference at zero includes $W$ as well. The script subtracts the negative of these updates, forming coefficient differences in ball arithmetic.

At this material label form both complete Gram matrices $G,g$ from the two chart derivatives. Set $D=10^9(G-g)$, $m=\operatorname{tr}(g^{-1}D)/2$ and $r=\sqrt{m^2-\det D/\det g}$. The 640-bit balls in FOURTH_PHYSICAL_MAX give
$$
 .25997619059428560<m<.25997619059428561,\qquad
 .31585032321312758<r<.31585032321312759 .
$$
Thus $.57582651380741<m+r<.57582651380742$. As in R3421, omit the ranking discount $10^{-10}$. Report SHA-256

    deb79096fb98507b4b9ccdd21af1ae2c8bed89c806e2b003026ab38e99527b37
