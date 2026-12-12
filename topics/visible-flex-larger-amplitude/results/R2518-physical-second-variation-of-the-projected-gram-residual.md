# R2518. Second variation of the projected Gram error on two physical spheres

On R2386 fine (sections 0–3) and R2486 B (sections 4–7) keep the respective initial positions and use exactly the same physical moving spaces and training grids. Let $r,J,Q$ be the residual, derivative and homogeneous quadratic increment of the whitened Gram. On the space with the same single waist row held, use
$$
 H=J^TJ+\mu\operatorname{diag}(\max((J^TJ)_{ii},10^{-6})),\quad
 p=r-JH^{-1}J^Tr.
$$
Inverses here are constrained. With $\sigma=r,p$ separately seek negative directions of $2\langle\sigma,Q(v)\rangle$ relative to $v^THv$. Each trial uses 22 preconditioned Krylov vectors, orthogonalizing twice in the actual Gram derivative norm plus the penalty. Recompute the three lowest Ritz quotients directly. A value below $-1$ would give negative second variation of the corresponding penalized least squares objective with offset $\sigma$. The projected pressure is a diagnostic, and the finite steps below always start from the actual $r$.

For the three lowest Ritz vectors test both $sv$ and $sv-s^2H^{-1}J^TQ(v)$. Form all five vector coefficients through degree four, take their small Gram matrix and solve the degree-seven stationarity equation. Include zero. Retain the best training residual norm among the real roots within ten times the balancing length specified in the program. Measure the physical positions again with seven radial probes per cell at .383, $4L+9$ interior longitudes and axes.

The columns give the minimum Ritz values for the two stresses, the training norm ratio of the best pressure-selected step, and independent spectral errors (dimensionless, before and after each selection). Use $\mu=4\,10^{-15}$. All sections also ran at $6\,10^{-14}$.

Section|Time|Raw|Pressure|Ratio|Before|Raw step|Pressure step
---:|---:|---:|---:|---:|---:|---:|---:
0|0.015225383132953851|-0.00112803|-0.000242546|0.99932668|2.14431e-11|2.28886e-11|2.19796e-11
1|0.776|-0.0410657|-0.0207028|0.99999837|2.13643e-10|2.14037e-10|2.14085e-10
2|0.856|-0.0128597|-0.00668314|0.99999983|2.58743e-10|2.58733e-10|2.58544e-10
3|0.916|-0.0213986|-0.00933581|0.99999828|2.29284e-10|2.29428e-10|2.29604e-10
4|0.015225383132953851|-0.00165764|-0.000659724|0.99993574|3.33648e-11|3.31233e-11|3.30676e-11
5|0.856|-0.00549247|-0.00132943|0.99995819|1.06568e-10|1.06568e-10|1.07638e-10
6|0.972|-0.00717586|-0.00484422|0.99991413|1.53159e-10|1.53159e-10|1.55255e-10
7|1|-0.00256765|-0.00278569|0.99997446|8.92597e-11|8.92595e-11|8.92595e-11

The largest measured cancellation against the penalized positive term is about 4.11 percent at .776 on the first reference. On B at .972 the pressure selects a nonzero second-order retraction at both penalties, but the peak increases above $1.55\,10^{-10}$ on the independent grid. At the earliest B clock the pressure step reduces the independent peak slightly. A negative Ritz quotient alone gives no certificate of improvement, and this search cannot exclude negative directions outside the test spaces.

[Complete solver and input identities](https://github.com/Rogerhu12/math-research-public/blob/e391b4b923c2126756398864ce6496117e7ed6c4/.github/workflows/larger-6b811939-physical-pressure-and-second-variation.yml) · [Public run 48943843940](https://github.com/Rogerhu12/math-research-public/actions/runs/48943843940). Section, positions NPZ SHA-256, artifact and ZIP SHA-256

~~~text
0 6d09bdc1b5ce7f8e7c525543726ad6c233273be569674171380f1952c9567872 16603889556 c9223486eac094423241c16e16c072b8ac1f4c8c9defc50d0eb17cb05e603afe
1 a8b98805ecf4c085e978dfda0cdee8dcd7cbe159de29e49d6e424852922e0925 16604412402 f4476677e534c302747f8baaccb96000a59b6eb9146ea631cf1885184846ca38
2 157b030f7d59025c85a289b842d9a643ce3254d59439897e057132aa8daa4b77 16604482274 39c4310b99c2c5c3b7424b267c8d9617c170e8b069940b509a60be15642a4985
3 c8d54c5dc65cb5d8bd859d8357f59d69843d66e2ed7e79de7cdc676037ad521a 16603378926 9f3b8b3b73adeb5344488540fd3ebfde1df912a438a79d350af4279ce9f8e41c
4 57153c2a3bf37171250f328980af6b0fbd5866be70f4dbe9d3c60ffcdc5452c7 16605110073 9453409a9d482d0b3ab915dc065821aff4a0257f2c1a5d3a21ebd9224213bf3c
5 a63b303e60bf00c8b574a725b889b5615369d2ee32869a1651e9aefdbe21ccd5 16605045554 a36e7eb078be452de0179c377ab613d11582b68a7d200db9fde6f5fc5fe35c1f
6 e977f49262422e4571c82159fcbc9ccb6d6da6229439f437b851fe2537372e2b 16605480239 bf585cfbdd7a90d075e22762e1185707575aba89f4ee8bbc13a8846ea9dab9f9
7 d128864abfd0a3d7b709987975b67b797f4ea8e93bdba7e37ad00b0e617cbdf6 16605410129 e38773317a0531eb686e47038246076d916f7640fc530709f07c916af3820560
~~~
