# Physical meridian and spherical-shoulder computations

All numbers below are independent finite diagnostics at $b=.004$, $d_0=2.9430145053315812\,10^{-6}$. In the direct potential family the four reported exit values are changes of $w,\log r,\log h,z$ at $x=3.2$. The fifth observation is the change of the signed integrated-mean-curvature difference of the two marked spatial endpoints on the shoulder, including its south reflection. Both endpoint tensors and extrinsic curvatures were differentiated on each actual perturbed spatial mother. The whole annulus remains the outstanding metric interface.

## Compact meridian reparametrizations

In run 48777692113 the two original reparametrization directions each completed amplitudes $.004,.012,.024$. They use the exact $G_\psi,z_\psi$ transport from R1880 and numerically integrate the independent $h_\psi$ equation before measuring the $h,h'$ exits and the signed integrated-mean-curvature row. The row restricted to the two-exit kernel had finite norm $.01121694$, compared with a two-step central-difference discrepancy below $2.95\,10^{-8}$. At the first positive requested amplitude, the two measured exit errors already reached $.0284$ and $.1119$. The narrow perturbations gave sampled maximum curvature between 32 and 286 in these original attempts. The complete controls and Newton histories remain in their original archives.

## Broad direct potential

Run 48778878533 uses ten compact Legendre controls in the physical potential on $.05<x<3.15$, with an exponential flat cutoff. Two-sided differentiation at $8\,10^{-5}$ and $4\,10^{-5}$ and extrapolation on all ten directions gave normalized five-row singular values $2.137862,.633339,.165175,.033598,.003971$. The curvature-integral row restricted to the four-exit kernel had norm $4.51129\,10^{-7}$, with finite-difference discrepancy $3.424\,10^{-12}$. Every amplitude was advanced through three continuation values. The last diagnostics use 14 Gauss points per original radial panel and 151 angles, and finer physical ODE integration. The actual supremum diagnostic of $|\delta P|$ differs from the continuation coordinate because transverse components were included.

| Direction | Amplitude | Sampled $\max\lvert\delta P\rvert$ | Largest sampled endpoint $\lvert S\rvert$ | Change in the integrated difference |
|---:|---:|---:|---:|---:|
| 0 | .001 | .00100105 | 2.67914 | $-1.51\,10^{-12}$ |
| 0 | .004 | .00401792 | 2.78122 | $-6.04\,10^{-12}$ |
| 0 | .009 | .00910082 | 3.05552 | $-1.36\,10^{-11}$ |
| 0 | .016 | .01636635 | 3.50112 | $-2.43\,10^{-11}$ |
| 1 | .0015 | .00150182 | 2.67233 | $-9.72\,10^{-13}$ |
| 1 | .005 | .00502063 | 2.77858 | $-3.23\,10^{-12}$ |
| 1 | .012 | .01212470 | 3.03695 | $-7.72\,10^{-12}$ |
| 1 | .021 | .02140652 | 3.38623 | $-1.34\,10^{-11}$ |

At $.004$ and $.005$ the independent exit maxima were $6.94\,10^{-13}$ and $2.99\,10^{-13}$, with sampled endpoint relative Gram disagreement below $3.55\,10^{-15}$ in both cases. The local finite curvature diagnostics still allow a thick completion for these two perturbations. Larger listed amplitudes cross the $3.014$ design value.

## Coupling to the entire shoulder

Run 48779971781 started from those two changes and the positive original R1880 spherical shoulder. At each of its 12 and 18 continuation steps it coupled actual changes of the meridian to the Cartan transport of the entire annulus. It projected the measured five moment rows out of the meridian update, solved them again after each trial, and required positive projection on an additional set of angles and times. 6 and 2 steps were accepted, respectively. The final independent evaluations used 93 or 101 radial intervals, 109 or 113 angles, and 21 times. They gave

| Direction | Relative $E$ | Relative $f$ | Relative $G$ | Cap-rim position mismatch | Minimum radial projection gap |
|---:|---:|---:|---:|---:|---:|
| 0 | $6.22\,10^{-15}$ | .011348 | .093717 | .012762 | .040276 |
| 1 | $6.11\,10^{-15}$ | .011569 | .091965 | .012487 | .043936 |

The five condition discrepancies at the final physical inputs were respectively $(2.42,-3.52,0,-1.84,-1.39)10^{-10}$ and $(1.79,-3.13,0,-2.08,-.634)10^{-9}$ to the displayed precision. The exact radial development pays the $E$ equation. Both original budgets retained positive projection but fell short on each of the other two metric components.

## Reproduction

Use the producers for the reparametrized meridian, direct physical potential, and joint shoulder, together with the R1880 sphere transport and the fixed Dirichlet cap. The retained producer files provide the three new physical optimizations and both directed rank stages. The original workflows record the immutable dependencies, native input artifact checks, and parameters. The direct family used DOP853 with relative tolerance $2\,10^{-11}$ in the fit and $2\,10^{-12}$ in the final evaluation. External outputs are identified here by their archive digest.

| Run | Output | Archive | Bytes | SHA256 |
|---:|---|---:|---:|---|
| 48777692113 | compensated-physical-meridian-1 | 16518833260 | 2998 | 6ce76934126440f691b0895b668b8a140a8c65ddd576506cb7448720d60beffb |
| 48777692113 | compensated-physical-meridian-0 | 16518253793 | 2948 | fb97693b07485943f3357a59c0fb331eac38624286df76f09b2c052318531a8b |
| 48778878533 | broad-physical-meridian-0 | 16518574355 | 3411 | 179d52b68c7972595d55469fd4dd6f4fed8f7ea8e2dd74fc5ba18fbdeef98e26 |
| 48778878533 | broad-physical-meridian-1 | 16518149529 | 3439 | f44e0a790fb9baa1ab9b1b746dba765b89f11d05235451bd56befa536df3ef07 |
| 48779971781 | coupled-broad-potential-spherical-shoulder-0 | 16521220545 | 4851 | dad46a51152ab238b07773f8812389833a21dfc070b995f0a5048c81a376c7e2 |
| 48779971781 | coupled-broad-potential-spherical-shoulder-1 | 16520790939 | 4431 | 9c81e95d44ed656c1c984b7a575e42d6fdcfeedb2cc3698307e4c73e279b096e |

## Directed fixed-boost impulse response

Run 48781048090 used Python 3.12, python-flint 0.8.0 and SymPy 1.14.0. Use `local_fifth_rank.py` with `SECTION=0` through `6` and the R1736 `actual_endpoints.py` and R1600 `directed_geometry.py` modules. It restores the selected first R1736 potential before forming its Taylor coefficients. The first five outputs enclose the angular sums at the real boost knots. The final two enclose the angular and complex-boost contours. Place these original `fifth-control.json` results under `parts/0/` through `parts/6/` for `combine_fifth_rank.py`. It evaluated the interpolants on 128 closed boxes and reported zero unresolved boxes. All eight original jobs completed.

| Output | Archive | Bytes | SHA256 |
|---|---:|---:|---|
| fixed-boost-response-0 | 16521617534 | 339 | 9ab5deb1510976903526d8bcb138bf9175cf2841238a622461383d5ffb7e97dd |
| fixed-boost-response-1 | 16521315956 | 342 | 52c7e675d8b44cab58098bd37b3e6618803cd0f985c7c5a0b0cdfafe0f52a79d |
| fixed-boost-response-2 | 16521657506 | 342 | 583f22c24cb8bac0d4f20f808cd1214647a3592a593cb0afcaf520bc457e0330 |
| fixed-boost-response-3 | 16521916150 | 344 | 58943d8c3740cd9c315f9e9147848e1b35b2f9e4b8b3dee2d5be6283f70c463a |
| fixed-boost-response-4 | 16520676381 | 342 | 8d4e8ca25198173ef967a2ea14c268cb0a6786f3440f70fd992b38c45278e968 |
| fixed-boost-response-5 | 16521786150 | 366 | 036467b32b9ec5c08d0f3b12355cdf3c8a171cab6f559f9ad79e11ad0cf58000 |
| fixed-boost-response-6 | 16521411065 | 360 | be830e94838c87489239720ac3b2cd13f37dfb9954251d151f8a7fa40635cc6f |
| full-fifth-rank | 16520576608 | 4293 | 9a578dcc4009d49e1b10b14586ef274a7b4a3fb9c4ee1c9e477b5e6e4b7f0083 |
