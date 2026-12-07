# Transport of the certified smooth particular trial through the physical phase border

Use the exact R516 lock and frozen R517 auxiliary profile, with $|c_*|<8.959390\,10^{-11}$, $|\nu_*|<7.860204\,10^{-10}$, $|\kappa_*|<5.019300\,10^{-14}$. Let $N_m$ denote the particular Newton solution in R528 for the smooth northern profile with $h=a=1/256$, including the physical rotation row, both genuine raw cap derivatives, and both gauge rows. The actual physical phase residual at this anchor vanishes. All meridional degrees of freedom and the material angular cosines through $m=3$ or $7$ enter each calculation. The parameter norm uses $(16\delta\eta,\delta\kappa)$ and the scalar norm is $H^1(d\tau\,d\theta/(2\pi))$.

| $m$ | $\lvert\delta\xi\rvert$ | $\lvert\delta\eta\rvert$ | shifted original-block product norm in $N_m$ | $\lVert\delta\log(w)''/w_*^2\rVert_\infty$ |
|---:|---:|---:|---:|---:|
| 3 | $2.896101\,10^{-6}$ | $8.489715\,10^{-10}$ | $1.451688\,10^{-8}$ | $2.700817\,10^{-6}$ |
| 7 | $1.984776\,10^{-6}$ | $5.624951\,10^{-10}$ | $9.851249\,10^{-9}$ | $1.815513\,10^{-6}$ |

The shift in column four adds back $c_*1+\kappa_* e_\kappa$ to the original-block coordinates of the correction. It leaves all space and time derivatives of the scalar unchanged. These are bounds on particular solutions of the two linear systems.

Write $n_b$ and $n_*$ for the source responses before adding the phase row, at the original and locked operators respectively. The [directly validated smooth trials](2026-12-07-e68bc6c3-R487-specific-material-newton.md) give $\|n_b\|<5.833365\,10^{-9},3.889043\,10^{-9}$ and $|(n_b)_\eta|<3.576717\,10^{-10},2.367832\,10^{-10}$. Apply these tighter inputs in the [signed reverse identity](2026-12-07-e68bc6c3-R487-transported-particular-traces.md). If $h_\nu=-B_*^{-1}b_{\nu,*}$ and $M_m=4690.576,3091.614$, then
$$
n_*+c_*1+\kappa_*e_\kappa=n_b+\nu_*h_\nu+e_m,\qquad
\|e_m\|\le M_m(2.541980\,10^{-13}+5.694558\,10^{-7}\|n_b\|).
$$
The [true southern-control responses](2026-12-07-e68bc6c3-R487-positive-response-at-the-lock-receipt.json) cost at most $6.629865,5.022889$ in product norm. Their physical $\eta$ components cost $<.3628333,.2637453$ by charging the trial's coordinate and $1/16$ of its validated total error. The norm of $c_*1+\kappa_* e_\kappa$ is below $3.100245\,10^{-10}$. Hence $\|n_*\|<1.256252\,10^{-8},8.939890\,10^{-9}$. The [true phase border](../results/R528-two-full-radial-borders-with-the-actual-physical-rotation-row.md) gives $|\delta\xi|\le2.266145\|n_*\|/|S_m|$ with $|S_m|>.0098299358,.0102072440$. Its compact trial and complete error give $\|h_\xi\|<.000781874,.000615376$ and $|(h_\xi)_\eta|\le M_m E_m/16$, $E_m=1.538362\,10^{-7},1.795445\,10^{-7}$. Applying $N_{m,X}=n_*+\delta\xi h_\xi$ gives the third and fourth columns. In the last column use the certified whole-clock price $1833.044332|\delta\eta|$ and the shell price $|\delta\xi|/1.59065983^2$. None of these changes rebuilds a Gram matrix or changes the actual parameter at which it was computed.

[Exact rational calculation](2026-12-07-e68bc6c3-R487-phase-bordered-specific-trial-transport.py) · [Directed scalar receipt](2026-12-07-e68bc6c3-R487-phase-bordered-specific-trial-transport-receipt.json)
