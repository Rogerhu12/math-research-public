# A global longitude and a material witness for the nine-phase b11c return

The finite annulus archive f1058e0d5df175ffb5a9d9b5ad0d7a16873488c490c0eacf987190d40033662d and exterior archive 3f5b5e6cfbdac65ed436ddfb9581def18f80f36e547a15555e5b03e73b435dc9 define the closed parent 2aed1dff85d9da763a44014b8fea83eb51f9a47490e83ed357c912c25713e47d. All the fields below use the same original normalized full b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db metric. Each new field extends the literal controls of its parent.

## Material coordinates across the true moving rim

Write $R=51/50$, $y=-v\sqrt{2-v^2}$ and $r=1+3y/4+y^6/5$. The virtual ruling radius is $\rho=R+(r-R)(1-10t^3+15t^4-6t^5)$ where $t=\min(1,v/(3/50))$. Over 600 rational subintervals of this transition, monotonicity of the gate and $r\ge1-1.061v$ give $\rho>0.987186635918$. At material radius one R449 gives $d_1^2>0.5089684$ and $J_1>0.6707418$ uniformly over all phases and angles. In the continuation use

$$
d^2=R^2+(1+\beta^2)(\rho^2-R^2),\quad s=\frac{\rho^2-R^2}{R+d},
\quad J=R+s(1+\beta^2-\partial_\theta\beta).
$$

The upper bound $1+\beta^2\le (R^2-0.5089684)/(R^2-1)$ gives $d>0.417166356624$. If $1+\beta^2-\partial_\theta\beta\ge0$, apply $s/s_1\le[(R^2-\rho^2)/(R^2-1)]\,2R/(R+d)$ to the known $J_1$. For the opposite sign $J\ge R$. This proves $J>0.211785038570$ throughout. The material angle is $\phi=\theta+\arg(R+s-i\beta s)$, with $R+s>0$ and $\partial_\theta\phi=J/d>0.207632390755$. Its lift has degree one, so each material longitude has exactly one ruling foot. Beyond $v=3/50$ the longitude is identically the foot angle. The rational consumer is 3f95_strong_waist_straight_foot_chart_cover.py. This certifies the actual inverse used at every radial row of the finite surface.

## Nine-phase Cartesian position field

The actual first overlay archive bacd02cec08ed643d86539ab4618815d8121513c1470a9bf68645c9a8b6f50d3 defines 2319d2edac01e53db64da2144f04ce3288e03b3bfaf46f67ba240c08ae4a521d. The new stage uses 22 meridian spans, eight Fourier frequencies and nine phases. Four fitted grids contribute 80,374 sites per time. They include the previous independent narrow-curvature witness and both radial sides of the physical joins. The symmetric normal matrices use three of these grids with 54,045 sites. At all nine phases the seven accepted increments are genuine position controls. The resulting overlay is c188ef501ec05c2aad71abe26bd3622699b921b06b83ac3678bc10db37bff602. Its complete field identity is 17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472. At the final phase the independent grid measured normalized Gram 0.009251093862802786, maximum absolute principal curvature 2.801690222100823 and positive-curvature budget debt 0.05724309392315003. A separate eighteen-time return check includes points between these fitting phases. Its sampled Gram is 0.009254543031666854 and curvature 2.8006698090284026, with signed curvature budget debt 0.08020249224993645. These observations leave the whole-surface tolerance and curvature conditions open.

The equator is the midpoint of the reflected original meridian. The reflected-jet extension, the axial translation gate and the local mark modifications vanish there. At the two endpoint phases the interpolated Cartesian Fourier controls equal the original fitted endpoint rows. In particular the radial B-spline is evaluated at its exact midpoint and the six azimuths are integer multiples of $\pi/3$. In 3f95_strong_waist_exact_foot_equator_material.py the R417 base radius intervals, exact binary rational control coefficients, rational de Boor evaluation and signed intervals for $\sqrt3/2$ enclose the actual positions. For any three labels, their centered RMS radius is the norm of the triple after orthogonal mean subtraction, divided by $\sqrt3$. It is invariant under translations and all orthogonal maps. Its change between phases lower-bounds the maximum aligned material displacement, by the triangle inequality and norm-one centering. Labels $1,3,5$ on the nine-phase closed field give

$$
\delta_{\mathrm{mat}}\ge 0.185774910098674088515577.
$$

This bound holds for either determinant of the registration. An initial diameter below 3.71549820197348 would suffice for the five-percent criterion on this field. A whole-diameter and normal-tube payment for this field is still required.

A local reproduction uses the commands below after regenerating the two parent archives as in the preceding f105 closed-return note. The optional cache is the verified decompressed c.npy member of the stated f105 archive.

```sh
python scripts/3f95_strong_waist_straight_foot_chart_cover.py
python scripts/3f95_strong_waist_tensor_return_steps.py foot-straight-512.npz exterior.npz outer22.npz checkpoints22 --cache f105-verified-c.npy --previous outer14.npz --fit 22 8 9 7 --shoulder-nodes 18 --grid 89 153 19
python scripts/3f95_strong_waist_exact_foot_equator_material.py exterior.npz outer14.npz outer22.npz
```
