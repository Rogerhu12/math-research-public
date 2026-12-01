# Moving Frenet annuli on the recovered exterior

The target is the complete fixed R447 metric `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. The annular position archive is `f1058e0d5df175ffb5a9d9b5ad0d7a16873488c490c0eacf987190d40033662d`. The exterior archive is `3f5b5e6cfbdac65ed436ddfb9581def18f80f36e547a15555e5b03e73b435dc9`, with the actual exterior coefficients `7ea073bc770f280d4176ec1a0ce1b0e95ab4dbb24dfb4ec28484a0b9d0ae2519`. Reproduction of this first exterior accepts its four genuine fitting steps as in the associated three-stage signed-native fixture. The exact construction also accepts a newly reproduced exterior and gives it its own physical identity.

On each incoming wing the virtual ruling radius becomes exactly $51/50$ at and beyond $v=3/50$. At the join $v=41/50$, the material longitude is therefore the original Frenet parameter. With $E$ the moving orthogonal frame and $\Omega=E^TE_u$, the angular derivatives of each of the three meridian traces use

$$
(Ea)_u=E(a_u+\Omega a),\qquad
(Ea)_{uu}=E(a_{uu}+2\Omega a_u+\Omega^2a+\Omega_u a).
$$

The position trace includes the true centerline and its two angular derivatives. All three traces use the finite coefficients of the same position. Each shoulder has an axial translation determined by the arithmetic mean height of 36 equispaced angles at the cut. Its departure from the shell of revolution is joined by one quintic Hermite polynomial in signed meridian arclength, with the lower side reflected in the horizontal midplane. The translation tapers to zero with two zero derivatives at the outer equator. The shell on either side receives the reflected departure from the actual moving shoulder via three interior trace stations and the second profile in `3f95_strong_waist_reflected_trace_exterior.py`. This defines the closed parent `2aed1dff85d9da763a44014b8fea83eb51f9a47490e83ed357c912c25713e47d`.

In seven phases and 47 independently offset angular samples, the largest difference at the incoming join among $P,P_v,P_u,P_{vv},P_{vu},P_{uu}$ was $1.735\times10^{-18}$. The seven axial translations ranged from $-0.001115459662828$ at the start to $-0.001401634819767461$ at the end. The independent six-chart seam routine gave a maximum position difference of $2.23\times10^{-16}$, arclength and all second derivative differences at most $7.00\times10^{-15}$, and a central finite difference residual of $4.34\times10^{-8}$. Its $41\times83\times9$ whole-family observation saw a Gram defect of $0.019389519571626816$ and maximum absolute curvature $2.632956517875341$.

The physical solver in source commit `4e6d281b9382b250568521f201110182d1cf7950` used 14 quintic spans and angular modes through six, with all three Cartesian components. At each of five physical phases it took seven accepted updates. Four sampling grids gave 27,014 stations, and the complete coupled normal matrix from the first three gave 17,070. The code evaluates the collocation matrix as a tensor product, applies the transpose in reverse order, and keeps the contact rows from the original nonlinear evaluation. Independent normal matrix products matched the assembled band to roundoff. Each accepted phase update was checkpointed. The $h=3\pi/12$ checkpoint resumed after the executor was interrupted.

The resulting archive `bacd02cec08ed643d86539ab4618815d8121513c1470a9bf68645c9a8b6f50d3` defines the continuous five-node cubic-in-time position family `2319d2edac01e53db64da2144f04ce3288e03b3bfaf46f67ba240c08ae4a521d`. The $57\times109\times15$ independent observer found the following.

| Quantity | Measured value |
|---|---:|
| Maximum relative Gram defect | 0.010159794847538099 |
| Maximum absolute principal curvature | 2.868599195069789 |
| Minimum signed principal curvature on the selected positive intrinsic curvature sets | −0.06666838502805789 |
| Positive-curvature target deficit under the specified curvature budget | 0.07310327139824396 |
| Endpoint labeled displacement lower estimate from real positions | 0.18689100891209565 |

The curvature peak occurred in chart 1 at $x=0.13160714285714287$, $u=0.01516034619989203$, $h=\pi/3$. All four fitting grids had allowed the final endpoint step, whose maximum sampled curvature there was $2.70228797267023$. The independent peak and the negative signed principal curvature identify two remaining defects. No full-family thickness or convergence claim follows. The first radial cell of each untouched incoming annulus retains its own full-angle, full-time bound $3.367006\times10^{-8}$ and exact R449 rim join. R455's all-annulus result belongs to the different Cartesian archive identified in that theorem.

The production commands use local coefficient archives, including an optional extracted `c.npy` whose full bytes are compared against the member of the compressed archive on each load.

```sh
python scripts/3f95_strong_waist_exact_foot_closed_return.py foot-straight-512.npz exterior.npz --cache c.npy --grid 41 83 9
python scripts/3f95_strong_waist_tensor_return_steps.py foot-straight-512.npz exterior.npz outer.npz checkpoints --cache c.npy --fit 14 6 5 7 --grid 57 109 15
```

