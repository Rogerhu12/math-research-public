# Physical common-metric quadratic corrections on the two complete modal meridians

The [finite-order existence proof](../results/R1680-two-shared-meridian-controls-for-independent-phases.md) permits sufficiently small design amplitude and uses an exact complement inverse. This finite numerical search tests explicit physical components and actual finite amplitude with fixed spline orders. The original [workflow](https://github.com/Rogerhu12/math-research-public/blob/74808ab4e96f5570f75fb450fac215deb87e8dbc/.github/workflows/larger-6b811939-coupled-mode-strain-on-two-complete-meridians.yml) and the [complete 10503-byte source](../scripts/r1680/coupled_physical.py) fix the inputs; source Git blob f512d32a202f6f4c9c7cc9402fe22cbe48bebf21. Both words in [run 48673558174](https://github.com/Rogerhu12/math-research-public/actions/runs/48673558174) completed.

The original R1600 $P$ is altered by $64\lambda y^3(1-y)^3$ on $.23<x<.93$, with $y=(x-.23)/.70$, and smoothly joined to the exact constant $B=.5704$ from $x=5$ to $x=6$. The positive second mode is retained exactly. The second angular frequency ranges over $14,18,22,\ldots,90$ until the stated stopping rule; its even or odd waist data are propagated to the left edge of the changing interval, and a separate regular polar solution is propagated to the right edge. Seventeen values of $\lambda$ in $[-.075,.075]$ find brackets, refined with the tighter ODE propagator. A second independent matching cut $x=1.1$ audits the selected profile. This is a numerical root, separate from the rigorous eigenvalue-counting existence result. Job 149605597458 selected the even weight $m=38$, $\lambda=.015427137810255242$, with relative overlap discrepancy $3.59\,10^{-12}$. Job 149605598164 selected the odd weight $m=18$, $\lambda=.004034428774130489$, with discrepancy $8.13\,10^{-13}$.

For all three relative phases $0,\pi/4,\pi/2$ and both actual hemispheres, the fraction of the high infinitesimal field is $.36/m^2$. For the odd high mode the south half is evaluated by the phase plus $\pi$ as required by the true reflection parity. Each finite correction solves for the full tensor $-dY^\top dY$ at the five forced angular weights $0,4,m-2,m+2,2m$, including the mixed component and the constant component. Its regular center chart permits both horizontal polar powers $j-1,j+1$ and the vertical polar power $j$. The two radial spline settings are 10 and 17. The independent full physical audit evaluates the actual differentiated position $X+A Y+A^2Z$ against the common rotational $g_X$ at $A=.01,.05,.10,.20,.332$. No additional cubic profile controls are imposed in this budget.

| radial setting | even $m=38$ at $A=.332$, three relative phases | odd $m=18$ at $A=.332$, maxima of the two actual hemispheres |
|---|---|---|
|10|.347756, .351549, .352457|.282040, .281973, .279966|
|17|.286106, .286755, .286505|.282978, .287116, .288473|

At setting 17, zero phase and $A=.05$, the directly evaluated even state's error went from .005589 for $X+AY$ to .000752 after the correction; the odd north state's error went from .005633 to .000740. These numbers concern finite fields and grids. The complete meridian errors at $A=.01$ remained above $5.7\,10^{-6}$ at setting 17, and the macroscopic tests did not pass. The curvature and tube of these corrected finite states are not certified.

| job | coupled_branch.json SHA-256 | coupled_branch.npz SHA-256 |
|---|---|---|
|149605597458|4387c4e858f5737ee47daee8a5a8d0f3f8418639602394908490393118a2d7ca|3b17d5f8b8e852c6371cf905feee2b3655a220688461e0ef10b9cfc2019b6b4a|
|149605598164|2078d8ed6bdaaeb8af3a1cb2e5acb3b439d7954a13010daac5dfb131ee088843|622e3313c25c8c3fc04345afd70790d7e34645e665338d0f82b02efcd006ec6c|
