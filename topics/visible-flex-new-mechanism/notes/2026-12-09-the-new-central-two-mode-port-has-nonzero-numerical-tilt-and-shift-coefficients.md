# New central 2/3 resonance: actual mixed rigid-port integrals

This is a new central input, not the original even-mode Hu donor. It is not yet a finite flat-ended annulus or a nonlinear closed family. The exact mixed-height formulas and horizontal primitive are in [the two-mode port result](../results/R940-two-resonant-angular-heights-and-the-quadratic-rigid-pose-of-an-inner-flat-port.md), with the horizontal cancellation added at 99db640f. No repeated old flex computation is used here.

## Actual new calculation

Native run [48285315592](https://github.com/Rogerhu12/math-research-public/actions/runs/48285315592), job 148238291947, trigger ad38c9ebd144263bfcfdd475e218bda161df109c completed the newly specified central integrals. Its source blob is 7ceed92b9ffaa8b13c0d3db42fc0f5690a7cd01b and config blob 3c06fe09860388698d92505931e0459a3c11aee4. The artifact is 16273886778, 4115 bytes, SHA256 1076514792f8351518cd7590b4a09ec78af9b89644c2432a99f078f73e2ecdcd; the main output SHA256 is 3344af2825a95adf49823b59408d966afc60e6d6b7c38243ab7febb1591c8b5d.

The central parameters are A=7/5, a²=18/5, alpha=8/5, P=exp(-2aX). The positive increasing radius is

r(X)=exp(aX-X²/2) integral_0^infinity t^(alpha-1) exp(-t²/2+sqrt(2)Xt) dt,

and w(r(X))=lambda P r_X, u_X=lambda P r_X². The two exact height modes are f2=exp(aX-X²) and f3=X exp(aX-3X²/2). At this stage r approaches 0 and infinity at the two ends.

Both 48- and 96-point Gauss rules per cell were evaluated with four cells per unit X, for cutoffs L=3,4,5,6. Independent projection of the true Cartesian first variations at 32 angles agreed with the polar mixed tensor to 4.27e-16; the exact linear-mode differential identities had numerical residual below 3.37e-13.

| Central cutoff | Vertical tilt coefficient | Vertical shift coefficient |
| --- | ---: | ---: |
| 3 | 0.105344542096745 | 0.23368498673137 |
| 4 | 0.106546781768178 | 0.233685340915194 |
| 5 | 0.106547456655681 | 0.233685341065779 |
| 6 | 0.1065474566935301 | 0.2336853410657917 |

The exact horizontal primitive removes the complete horizontal contributions, rather than interpreting their tiny truncated values as a new effect. Thus the full central candidate has tilt proportional to 1/lambda and a constant lateral translation term. These floating values by themselves are not directed full-line bounds.

## The next genuine proof computation

The new source r940_enclose_the_whole_central_two_mode_port_with_arb_taylor_cells_and_both_infinite_tails.py uses 384-bit Arb arithmetic, true Taylor ODE cells of length 1/128 and order 30, and explicit Gaussian bounds for both infinite tails. Its inputs are the exact central model above; it is not a refinement of an already proved finite donor. It encloses r, r_X and the two integrals jointly and includes the omitted primitive origin in the shift error.

The new task is to prove nonzero complete central coefficients, then retain them under actual finite-tail matching and the nonlinear construction. It does not establish the closed metric family, the 0.3 material motion, or the global 0.1 diameter reach requirement.
