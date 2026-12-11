# R1990. Resolving the angular discrepancy by the two metric rows along the actual developed meridians

**Exact reduction with a branch condition, and a numerical test on the four physical R1978 inputs.** We can remove the normal component of the three-component angular residual in an exact solve even at certain zeros of the normal acceleration. Small sampled metric errors alone do not justify this elimination in an approximate solve.

## The two branches

Use [R1982](R1982-signed-frame-and-position-return-through-the-positive-collar.md), now starting from the cap at $X=3.2$ and integrating towards $x=0$. Set $E=g_{xx}$, $v=\sqrt{g_{qq}}$, $a=g_{xq}/v$, $h=\sqrt{E-a^2}$, $s=\sqrt E$. Use the complete oriented cap frame $(T,D,N)$ and its actual position as initial data. For any two scalar rates $l,m$ evolve
$$
 T_x=\omega D-lN,\qquad D_x=-\omega T-mN,\qquad N_x=lT+mD,\qquad
 H=P_x=aT+hD,\quad
 \omega=\frac{E_q/2-a v_x}{hv}.
$$
The expression for $\omega$ follows by dotting $(vT)_x$ with $H$ in a true realization. Orthonormality and $|H|^2=E$ are preserved for arbitrary controls. Write $\Delta=P_q-vT$, $r=H\cdot P_q-av$ and $u=|P_q|^2-v^2$. In this paragraph take smooth data up to the cuts, with at least $C^1$ discrepancy and $C^1$ acceleration on the meridian. A shorter formula than the curvature primitive is available without supplying **any** angular shape row. Indeed
$$
 H\cdot\Delta_x=E_q/2-a v_x-hv\omega=0,\qquad
 r_x=H_x\cdot\Delta .
$$
Decompose $\Delta=\alpha H/s+\beta B+\gamma N$ with $B=(hT-aD)/s$. Put $w=H_x\cdot B$ and $k=H_x\cdot N=-(al+hm)$. Then the exact equations are
$$
 \alpha=r/s,\qquad
 \beta=\frac{s}{2hv}(u-|\Delta|^2)-\frac{a}{h}\alpha,\qquad
 k\gamma=r_x-\frac{E_x}{2E}r-w\beta.
$$
For $r=u=0$ and $w^2+k^2>0$ the only possibilities are zero and
$$
                  \Delta_*=-\frac{2vh}{s}\frac{k(kB-wN)}{w^2+k^2}.
$$
This follows from the line $w\beta+k\gamma=0$ and the circle $\beta^2+\gamma^2+2(vh/s)\beta=0$.

Suppose $k$ at the cap is nonzero and its interior zeros are finite and simple, on any fixed meridian. Then exact vanishing of the two metric rows forces $\Delta=0$ along this entire meridian. At the initial point the true cap fixes the branch. Wherever $k\ne0$ the two alternatives are disjoint. At a simple zero with $w\ne0$, the derivative of $\Delta_*$ has normal component $2vh k_x/(s w)\ne0$, so a $C^1$ switch from the zero branch is impossible. If $w=0$ there, the one-sided limiting length of $\Delta_*$ is $2vh|k_x|/(s\sqrt{k_x^2+w_x^2})>0$, also preventing a switch. Continue through the finite list and use continuity at the waist. It suffices for the meridian hypothesis to hold on a dense set of angles. This argument imposes no sign restriction on the meridian acceleration across the whole shoulder. The hypothesis is not presumed of arbitrary controls. For instance the formula with $r_x$ shows why a uniform small residual estimate using just the two pointwise row values would require further work.

## Test from the complete polar rim

Use [R1978](R1978-the-real-cartesian-cap-joined-to-a-free-intermediate-waist.md), including its physical value of $d_0$, complete radial Cartesian cap archive and four actual final states. Evaluate the connection directly from the reference positions as $\omega=D\cdot P_{xq}/v$. To initialize, use the evaluated surface's own $T=P_q/|P_q|$, $N=(P_q\times H)/|P_q\times H|$, $D=N\times T$, and
$$
 l=-N\cdot P_{xq}/|P_q|,\qquad m=(-N\cdot P_{xx}-(H\cdot T)l)/(H\cdot D).
$$
Start with $(x/X)$ times the true cap rates and project the difference into Chebyshev coefficients of degree at most $d$ vanishing at $X$. Use sine frequencies $1,\ldots,M$ for $l$, cosines $0,\ldots,M$ for $m$, imposing odd and even half-turn parity respectively at the waist. These are constraints on rates only.

For each material angle solve the linear integral collocation system of order $3n$ using the exact antiderivatives of the cardinal polynomials with lower limit $X$. Reuse its factorization for the three world components and all derivatives with respect to radial controls. Integrate $H$ to obtain the positions. In this first solve penalize $\Delta/v$ itself, the frame mismatch under $(T,D,N)\mapsto(-T,D,-N)$ at the waist with weight $b$, a smoothed excess of $\sqrt{l^2+m^2}/s$ over $2.966$ with weight $.35$ and rate $100$, and the half-chord deviation from $1.332-.664t$ with weight $.08$. The rate excess only measures the candidate normal's radial derivative. It is not the curvature check.

Run 48776447142 at 44ece357d2d1d0b362110999e357558eec97bf31. Use [the source expansion](../scripts/r1990/source.py) as in R1978, with SECTION zero through three in order. Each section loads the corresponding R1978 archive and checks the old accepted count. All new steps returned. At centered spacing $10^{-7}$ the two scaled directional checks of gradient and quadratic form were below $10^{-9}$.

| Section | $t$ | $d,M$ | $n,n_q$ | $b$ | Accepted |
|---|---|---|---|---|---|
| 0 | 1/2 | 14,11 | 41,60 | .15 | 42 |
| 1 | 1/8 | 15,12 | 43,64 | .15 | 38 |
| 2 | 1/24 | 15,12 | 43,64 | .15 | 38 |
| 3 | 1/2 | 21,16 | 54,80 | .55 | 48 |

Redevelop each final field independently at $121$ by $192$. Differentiate the computed **positions** in both variables, without using the exact radial equation as a substitute. Normalize the mixed error by $sv$ and the diagonal errors by the corresponding reference entries. The last column uses the two principal curvatures of these positions.

| Section | Radial | Mixed | Angular | Waist position parity error | Peak absolute curvature |
|---|---|---|---|---|---|
| 0 | $4.58\,10^{-11}$ | .00114315 | .02319242 | .00142884 | 3.27354 |
| 1 | $4.92\,10^{-11}$ | .00067187 | .01726594 | .00417278 | 3.22226 |
| 2 | $4.78\,10^{-11}$ | .00016701 | .00697758 | .00198381 | 3.11865 |
| 3 | $4.27\,10^{-11}$ | .00074562 | .02106667 | .00090076 | 3.46954 |

The radial column is rounded up. The waist is centered by subtracting the mean. The corresponding second angular waist discrepancies were .12182, .06798, .04106 and .07261. The cap two-jet discrepancies stayed below $1.02\,10^{-8}$ in this check. These fields fail the other two metric tests and the waist join. The exact implication above cannot promote any of them to a solution.

Uncommitted output archives with SHA256 in section order

- 16518317181  43443cffd4701e64010a941b8c29e751620175bc247d3c1ccd5daaee181f3986
- 16518002476  02cb41a5500bf782873e17a67a824eb1ad2aeb433cd113ed29343e63479747ea
- 16518856929  6599e7e7d6488ad736f4baff7c6094787ca8d9361bbb3eb4c30b403fdf13461a
- 16519860755  614540dbf9e1708cd6a90ea200f0cf9b4a0343fcc0d278d74b7502c7bb14392d
