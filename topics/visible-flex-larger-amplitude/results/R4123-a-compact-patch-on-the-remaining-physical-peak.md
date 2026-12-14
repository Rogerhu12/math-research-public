# R4123. A compact patch on the remaining peak of R3979

Only strip 721 of R3979 changes in the linear test. Keep the same labels, initial embedding, metric, time interval and all unchanged arc and disk conventions. The actual full-motion price in ppb satisfies
$$
 .40834<M<.413025<.41411 .
$$
By R3979 this gives a nineteenth strict decrease.

Use the precise R3979 correction with an additive field. Write $u$ for the affine local radius on this strip, $t$ for the normalized time on 36 and $q$ for the quarter angle. Put
$$
 B=[4u(1-u)]^3,\quad A=4t(1-t),\quad
 w_\pm=\cos^{64}(q-179\pi/1000)\pm\cos^{64}(q+179\pi/1000).
$$
The added $(V_r,V_q,h)$ is
$$
 AB(12\cdot10^{-6}a w_+,12\cdot10^{-6}b w_-,.00076 c w_+).
$$
Use as $(a,b,c)$ the exact binary64 readings of $(-1,-1,-1)$ from [the signed run](https://github.com/Rogerhu12/math-research-public/actions/runs/49248349612). The training computation is only a selection device. These numbers have magnitudes at most one. Extend by zero radially and by the same reflections as R3979. These extensions are $C^2$, since the bubble has triple zeros at both ends and the angular parity holds at both mirrors. The support stays away from the waist and the disk. Use the same time cutoff for all fields.

**Geometry and realization.** The strip width exceeds $.014$. The angular absolute coefficient sum is at most two by the binomial theorem. The first two derivatives of $B$ in $u$ have magnitudes below $3.5$ and at most $24$, by differentiation (the first derivative has maximum magnitude $192/(25\sqrt5)$). Hence the added height and its two first derivatives have bounds $.00152,.38,.098$ and its second derivatives have bounds $187,24.4,6.23$ in the order $rr,rq,qq$. With R3522's $.22,5.4$ the additional intrinsic gradient and Hessian are below $1.8,4200$. The full bounds are therefore $.064,23,49000$. Velocity and its derivative stay below $.0066,.26$ by the same first derivative bounds with scalar $12\cdot10^{-6}$. Use R3979's realization unchanged. In particular the height halved meets R3518 and the velocity meets R3522.

**Enclosure.** Use the strip 721 test of R3979 with $276,2304,480$ intervals. The new radial degree bound is $72$, and $72/276<69/260$ so the same $.000070$ factor holds. The other degrees and secant factors still work. The small-height estimate in R4083 still holds with $.064$ in place of $.062$, since
$$
 5.78\cdot2\cdot.064\cdot4.81^2(6\cdot10^{-7}+1.02\cdot10^{-8})<.000011 .
$$
The absolute height mass remains below $.14$ since $.138272+.00152<.14$. For the additional windows one can take $10^{-11}$ in values and $10^{-9}$ in first derivatives before multiplying by the displayed small coefficients. Indeed the angles use fewer than ten roundings with magnitude below three and the powers use at most 64 multiplications with factors of magnitude at most one. The radial factors use Arb exports to binary64 and short products with inverse length below 72. This fits the R3530 arithmetic allowances for velocity and height, even charging an extra $.000001$ ppb on each side of the final signed test.

The linear price on this strip is below $.409961$. Indeed the signed result with $.000070$ for the combined return is below $.409958$. Here $k_0<.00654295,\ d_0<.000159657,\ d<.000001363$ in R3979, so even two extra $.000001$ charges divided by $1-\kappa$ fit. At raw indices $(287,93,824)$ in time, radius and angle the generalized norm is above $.40876619$. R4083's subtraction with the indicated return and these two extra charges gives above $.408464$. Use R3979's simultaneous finite selection convention with full weight for this witness. Pay $.00012$ in both directions on realization.

All other strips retain the R3979 linear bounds, with maximum below $.412904$. Thus on 36 the maximum after realization is below $.413025$, with the disk included by R3783. As in R3719 the exterior stays below $.371$ and arc 37 below $.367014$. This proves the comparison, preserving the two accurate intervals of R3807.

SHA-256 of the signed report

    a971b1e643b6a1fd7e96e688870f937170f58129840834a5456b3ecbb8c7b3b9
