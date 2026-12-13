# A continuous thick sphere with exact material area and sub-ppm integrated half-trace

**Proved.** On a single connected closed material sphere there is a fixed metric $g$ and a family of $C^2$ embeddings $Z_t$ continuous in $C^2$, with $Z_{1/2}^*e=g$, such that at **every** time
$$
 \begin{aligned}
      dA_{Z_t}&=dA_g,\qquad D_0<2.986436,\\
      \operatorname{reach}(Z_t)&>.2987413>.10003271D_0,\\
  \frac1{|M|_g}\int_M\left(\tfrac12\operatorname{tr}_g Z_t^*e-1\right)dA_g
                       &<.562\cdot 10^{-6}.
 \end{aligned}
$$
At one and the same time $t_*$ we have
$$
             \delta_{\rm mat}(0,t_*)>.30018576D_0,\qquad
                         \delta_{\rm E}(0,t_*)>0.
$$
The first equality is pointwise in the material variables. The scalar bound is on an integral of a nonnegative function. This does not give the required operator norm: for area ratio one an excess $z$ in the half-trace corresponds to eigenvalues $1+z\pm\sqrt{2z+z^2}$.

## Strict diameter of the original input

Use [the initial position verifier](https://github.com/Rogerhu12/math-research-public/blob/c87181a27e8336d77084c471e98df5b3acf70b19/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c87181a27e8336d77084c471e98df5b3acf70b19/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49179202622, archive 16704590360 SHA-256 efd67e5b8eb565e42b11d015841232c117fae3426caa0c2d8c9668fc8772bacc. The output disks.json SHA-256 is 455883d69d100499b5a5380724c5b653226b7975fd028963f4afec4d0eec5d95. On the [actual affine-link input](./R940-the-repaired-first-and-last-43-pieces-are-within-106-ppm-of-the-frozen-middle.md) use disk zero, including the first vector of the first link block in addition to the three original layers. This is exactly the initial position, since the quarter corrections are zero at the starting clock and the two compact repairs affect only vertices 32 and 41. The equality to the initial layer-three field is tested on input.

Reconstruct the three Cartesian coordinates as radial degree-five Bernstein rows with angular Taylor intervals on each of $240$ panels in a quadrant and $102$ radial spans. Form the squared length by exact polynomial multiplication with interval coefficients as in the affine-link test. For each trial radius divide by the physical scale and square. An angular box passes if, on it, every degree-ten radial coefficient is strictly below the resulting bound, allowing recursive interval de Casteljau bisection to depth 14 and requiring both children to pass. The outer angular bisection goes to depth at most 12 with the same rule. Early returns detecting a large endpoint only reject a trial. Although the configuration supplies a list of radii, the first entry $1.493218$ passed on **all 24480 original panels** (counter passed0). The field outer in the summary is the separate preliminary check parameter. The three mirrors cover the other sectors, so $D_0<2\cdot1.493218$. This also improves the original unscaled [106 ppm motion](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md) to reach $>.10004332D_0$.

## One common metric and one time interval

Use the [exact registration and area bounds](./R940-the-actual-142-piece-sphere-has-exact-area-registration-and-integrated-half-trace-under-0562-ppm.md). With its notation put $Z_t=c_t G_t$ and take the metric of $c_{1/2}X$ on the original middle sphere $X$. Since $c_t^2\lambda_t=A_0/A_*$, the area forms agree identically. Its estimate (1) gives exactly the asserted integral. At zero the factor is one, so the diameter is unchanged. With $\epsilon=.000106$ the scaled reach is bounded below by
$$
            .298773\sqrt{(1-\epsilon)/(1+\epsilon)}>.2987413.
$$
The last number exceeds $.10003271(2.986436)$.

At the terminal pose the scale is again one by exchange, and the same opposite axis marks give half-chord increase $>.8964855613>.30018576(2.986436)$. This strict inequality persists in an interval next to the endpoint. Section 5 of the [transport proof](./R940-transporting-the-Poisson-source-gives-exact-area-forms-and-sub-ppm-integrated-trace-on-the-normalized-movie.md) shows that in every such interval there are images not congruent to the starting one: the normalized intercept is analytic and nonconstant on the last affine link and its values cannot all be critical radii on the starting image. The re-registration preserves the axis labels and every normalized image. The compact rigid-alignment argument gives the positive unmarked test at a time in that same interval. All tube conclusions use the physical images over the continuous interval.

This is a common material area construction, with exact maps specified by the transport equation. Neither decay of uniform strain to zero nor a one-ppm all-direction certificate is supplied by the half-trace estimate.
