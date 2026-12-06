# Fourth-order whole twofold branch, spatial residual and negative-region characteristics

The [whole twofold reference model](./2026-12-06-e68bc6c3-amplitude-twofold-whole-sphere-resonant-branch.md) has a fixed continuous-curvature version. This note records a different polynomial in the radial coordinate and a different spatial development for that model. Every numerical value below is a floating diagnostic.

## A single frozen finite solution

The selected input uses the R460 radial positive metric up to $w=1$, the seven baseline rates and radii in the reference model, $48$ upper spline intervals, five knots per negative segment, and the original upper control multiplier $.2$. At $18$ cosine/sine harmonics of $2\theta$, $\epsilon=.665$ and $62$ lower radial cells, there are $349$ full radial nodes. The negative and central Hermite metric segments have two collocation subdivisions each. The northern analytic tail occupies $120$ cells over conformal length $5.8$. The western and eastern endpoint frames are related by half-turn and reflection symmetry. The angular period condition on the fundamental wedge is $V(0)\cdot V(\pi/2)=0$.

The Legendre–Lobatto three-stage rule uses the endpoint derivatives $F_l,F_r$ with each cell rescaled to $[0,1]$:
$$
Y_c=(Y_l+Y_r)/2+(F_l-F_r)/8,\qquad
Y_r-Y_l=(F_l+4F_c+F_r)/6.
$$
The block Newton equations differentiate the interior collocation point as well as both endpoint fields. They impose polar regular signs on the two finite cuts and $a_1=1$ at the seven-segment exit. The lower positive donor ODE is integrated with substeps of length $\le .002$ in $\log w$ for metric evaluation. The sharp reference and the cubic Hermite smoothing prescribe distinct radial metrics.

On this fixed model $\gamma=.7960793578891888$ and the maximum retained equation residual before coefficient rounding was $8.06\cdot10^{-13}$. All $349\times36$ modal coefficients, the exact input parameters, and the polar cuts are archived in [the compressed seed](./2026-12-06-e68bc6c3-amplitude-twofold-regular-18-mode-seed.json). Each binary64 coefficient is rounded to the nearest $10^{-12}$. The file includes both polar rows and every modal radial value, which allows a diagnostic to use the frozen seed directly.

## Independent checks

On every cell the cubic Hermite interpolant uses the two endpoints and the independently evaluated two endpoint derivatives. The Codazzi observer samples the continuous radial polynomial at five positions per cell and uses 177 angular points. It differentiates the unprojected rational term by the chain rule. The angular mean is recovered from the frame period and differentiated in its actual $(u,Y)$ direction. The largest observed unprojected physical $Q$ and $P$ Codazzi residuals are $.010257$ and $.022163$. The sampled integral of the angular supremum is $.002701$. Integrating the accumulated ray defect against the remaining physical meridian length gives $.015532$ on the most affected sampled ray. These are sampled diagnostics without interval padding.

Radial fourth-order Runge–Kutta develops $X,U,V,N$ separately on each material meridian, using three subdivisions in every collocation cell and the cubic modal interpolant at the Runge–Kutta stages. At 121 subdivisions of the quadrant the independently differentiated spatial row has maximum $|X_\theta-wV|=.006950$. The northern terminal parallel differs by $.000225$ from its reference planar circle after choosing its mean height. The lower finite-cut initialization uses the nonumbilic quadratic Cartesian graph of its polar second form.

The developed image has sampled gap $.47549948$ under rotation by $\pi/2$, fitted enclosing-ball diameter $8.93994088$, positive centered support $>2.4974$ and sampled maximum absolute principal curvature $<1.564$. The ratio is $.0531882$. The nearest-neighbour query compares the rotated witness to the entire sampled image. Mesh covering, polar truncation, coefficient error and existence of an actual surface remain to be bounded. For orientation, if a continuous surrogate with these two geometric bounds were certified and an actual surface lay within $d$ in symmetric Hausdorff distance, it would suffice that $2.1d<.47549948-.05(8.93994088)$, or $d<.01357$. This estimate does not certify that $d$ has been achieved.

For the same fixed radial metric and $\epsilon=.665$, changing the angular truncation to $14,22,26$ gives sampled ratios $.0531933,.0531876,.0531889$. The corresponding development defects are $.02895,.003771,.001999$. The sampled unprojected $P$ residual is nonmonotone, respectively $.02349,.07463,.04699$. Low retained residuals and convergence of a geometric diagnostic do not yet establish convergence in the norm needed for an infinite-dimensional inverse.

## Characteristic return and a radial control

In the region $k<0$ the two material characteristic speeds of the linearized Codazzi system are
$$
\frac{d\theta}{d\tau}=-\frac{P\pm\sqrt{-k}}{Q}.
$$
The code follows one direction from one turning parallel to the other and the opposite direction back. The lift has period $\pi$. Composing interpolated numerical lifts supplies a rotation-number diagnostic. Introduce a radial parameter $t$ by replacing the outer radius $2.6$ by $2.6+.15t$ and the upper log-control multiplier $.2$ by $.2-.14t$. On the 12-harmonic full nonlinear branch at $\epsilon=.665$, $t=.35077105$ gives an estimated rotation $-.46487794$. This is close to $-1/(2+1/(6+1/\varphi))$, $\varphi=(1+\sqrt5)/2$. This diagnostic does not prove a Diophantine rotation number, compute turning-point phases, or establish invertibility at arbitrarily high frequencies.

The [portable fourth-order solver and both independent observers](./2026-12-06-e68bc6c3-amplitude-twofold-fourth-order-closed-image-and-ray-return.mjs) accept the argument `check-seed` to read the frozen profile without Newton iteration. The nonlinear continuation can instead be run with positional arguments `18 .665 0`. The twofold polar quadratic remains nonumbilic, and an exact regular polar return, a fixed open grip, full nonlinear existence and the cap-to-cap reach estimate remain outstanding.