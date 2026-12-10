# The locked R1511 core with an explicit oscillating right profile

This is a new literal input and its original fixed budget. It does not supply a nonlinear isometric disk, a completed left cap, an all-frequency inverse, or the final closed movie. The actual core is the compact R1511 core. The new right profile replaces the non-explicit tail selections by stated functions and four finite controls. The old plateau-only fits had zero slope on the entire locked core and tested a different input.

## One stated physical profile

Let $A=7/5$, $a=\sqrt{18/5}$ and $T=23/20$. Solve
$$
r_{XX}=2a r_X+(X^2-A)r,\quad r(T)=1,\quad
r_X(T)=q_-+(q_+-q_-)/4,
$$
where $q_-=a-\sqrt{a^2-A+T^2}$ and $q_+=a-\sqrt{a^2-A}$. Set
$$
\lambda=\frac{1/4}{e^{2aT}r_X(-T)},\quad
r_{\rm phys}=.6r,\quad w_{\rm phys}=.48\lambda e^{-2aX}r_X .
$$
The two locked vertical modes are $f_2=e^{aX-X^2}$ and $f_3=Xe^{aX-3X^2/2}$. The source derives both physical radial derivatives from this same ODE. Its floating integration and inverse interpolation evaluate these declared functions; they are not a physical interpolation definition or a directed error proof.

On $.601<r<.609$ a flat-ended exponential step blends the core's normal slope $\nu=w/\sqrt{1+w^2}$ to a positive baseline $\nu_b$. Add the rounded trapezoid with corners $.615$, $.615+.96/2.68$, $1.403-.96/2.68$, $1.403$. Its height is $.96$ and slope $2.68$. Each positive-part function is convolved with six uniform kernels of total half-width $.0002$; the source gives the finite truncated-power formula and its exact expressions off the transition.

The four controls are
$$
\log w\longmapsto\log w+\sum_{\ell=1}^4\alpha_\ell
\left(1-\left(\frac{r-c_\ell}{.00055}\right)^2\right)_+^6,\quad
(c_1,c_2,c_3,c_4)=(.6097,.6110,.6123,.6136),
$$
with $-10\le\alpha_\ell\le10$. They lie in the weak positive interval after the exact core blend and before the strong lobe, preserving five derivatives at their ends.

Set $R=1.425$, $R_t=1.405$, $L=n_0(R-R_t)$ and
$$
n=\frac L{R-r},\qquad \ell(n)=-n^{5/2}+n^2\sin(2\pi n).
$$
On $r\ge R_t$ use the new literal tail
$$
w(r)=\frac{\nu_b}{\sqrt{1-\nu_b^2}}\,
e^{\ell(n)-\ell(n_0)}.
$$
A flat-ended exponential cutoff multiplies the log-slope change between $1.4032$ and $R_t$ to join the positive baseline.

| Original word | $n_0$ | $\nu_b$ |
|---|---:|---:|
| n3-b10 | 3 | $10^{-10}$ |
| n3-b12 | 3 | $10^{-12}$ |
| n4-b10 | 4 | $10^{-10}$ |
| n4-b12 | 4 | $10^{-12}$ |

This tail is positive and extends smoothly by zero at $R$. Indeed $\partial_r=(n^2/L)\partial_n$ and every fixed derivative is bounded by a fixed polynomial in $n^{1/2}$ times $\exp(-n^{5/2}+n^2)$. It vanishes faster than every power of $R-r$, so its primitive joins a constant graph height with all derivatives. This flatness statement supplies neither a quantitative curvature bound on the finite beginning nor an endpoint-flat solution line for a height equation.

The different Morse-cell construction in [Hu, Sections 5.1--5.8](https://hexagonmath.org/pdf/2611.00534v1) and [its exact source](https://hexagonmath.org/api/v1/works/2611.00534v1/source?path=05-flat-end-chain.tex) uses freely selected amplitudes to avoid all matching resonances. No such selection or inverse is silently attributed to this sine tail.

## Original budget and its exact meaning

Literal [actual_r1511_outer.py](../scripts/r1511-explicit-outer/actual_r1511_outer.py): 14032 bytes; Git blob 0a70e12a293c8ae62aef4a8cd343c671a1e160f9.

Original [Actions run 48476900892](https://github.com/Rogerhu12/math-research-public/actions/runs/48476900892), trigger 32da831b760ccff532c834279be866bc4e68b8c8, workflow .github/workflows/larger-6b811939-r1511-outer-transfer.yml. Each of the four words has all three predeclared seeds $(0,0,0,0)$, $(6,-6,6,-6)$, $(-6,6,-6,6)$, with max_nfev=100 and the source's fixed tolerances. All original jobs run to their natural return; there is no shortened replay.

For $k=w'/w$ the exact linear equation and world first field are
$$
f_j''=k(j^2f_j/r-f_j'),\qquad
V_j=A_j\cos(jq)e_r-\frac{A_j}{j}\sin(jq)e_q+f_j\cos(jq)e_z,
$$
$$
A_j=\frac{w(rf_j'-j^2f_j)}{j^2-1},\qquad A_j'=-wf_j'.
$$
The solver transports the angle and log norm of $(f_j,f_j')$ and the four exact control-angle sensitivities. At each finite cut $n=7,9$ it imposes the Dirichlet line $f=0$ and transports inward. Agreement is only a truncation sensitivity check, not proof of a true endpoint-flat line at $n=\infty$.

The fitting residual is the sine of the angle between this transported line and the actual core Cauchy line. Rescaling by their cosine gives a Cauchy seam of exactly that relative two-vector size. A nonzero reported seam is retained.

Each return gives modal amplitudes and radial first/second derivatives, reference curvature samples, and all three Gram components and principal curvatures of $F+\epsilon V$ for $\epsilon=-.01,-.03,-.06,-.1$. These finite first fields are not nonlinear isometries. The world jets come from the displayed field on each represented piece. The geometric sample interval $.6\le r\le1.405$ excludes the core interior and the infinite tail. A maximum there is not an entire disk or closed-body bound. Every numerical array remains in its original Actions artifact.

The source and original budgets are frozen. Changing the core scale, mode choice, left cap, weak profile or continuation equations creates a new input. Advancement still requires controlled actual full modes, a compatible left cap, a finite nonlinear full-metric solution, and geometry on that same complete material disk.

## Rule reads and execution

A fresh terminal partial clone and actual pull--rebase read 295bcb794e85e0340f4c18965fa217e5c6b3e634 at 2026-12-10 05:13:51.945841 UTC. The root, topic and closed-surface READMEs had no differences from baseline 399122ec09e684825d76d850988b2650ded6e9c2. Their blobs remain b9484a599d60e395cafa7258690df32bca330fc2, ae89a2f979b9505f32f3c8fe44a30b97d63e249e and 0fcd0958b4c11d310601a8add083087d6c038b90.

The terminal then lost its exec-server transport before publication. The authorized native ordinary-git publisher performs another real partial-clone/pull/read and records its exact head here and in HANDOFF. This publication performs no research calculation.

Publication rule read: 2026-12-10 05:22:42 UTC at f3e57789b953f0bb1f5ab1ca40b2a543fc71c85a, native 48478969658. Every non-fast-forward refusal is followed by a new pull, rule comparison and ordinary push.
