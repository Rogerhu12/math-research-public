# Whole positive-cap form bounds in the turning-circle density

Use the phase-corrected degree-96 field, its true physical metric and its two actual R484 inner caps from [R495](../results/R495-all-frequency-robin-bounds-for-the-two-positive-polar-caps.md). This section concerns the mixed weak operator obtained by adjoining those caps to the specified shell. In the transported angle of [R498](../results/R498-the-actual-curvature-angle-and-a-certified-common-radial-sturm-response.md), define
$$
 a_0(\phi)=\frac{q_0}{w_0W_0(\phi)},\qquad
 L_0=-a_0^{-1}\partial_\phi(a_0\partial_\phi)
 \quad\text{in }L^2(a_0\,d\phi).
$$
Write $\widehat\Lambda$ for the whole positive Dirichlet-to-Neumann **form** transported from the material trace to this Hilbert space. This definition includes the boundary Jacobian. Both coefficients $a/a_0$ and $d/d_0$ equal one at $t=0$, where $d_0=a_0/q_0^2$ and $t$ points from the turn into the positive cap. The angular operator $L_0$ has its complete spectrum, including zero.

There are explicit increasing functions $D_-(s),D_+(s)$ such that
$$
 D_-(L_0/q_0^2)\ \preceq\ \widehat\Lambda\
 \preceq\ D_+(L_0/q_0^2).
$$
The interval table gives outward bounds for $[D_-(s),D_+(s)]$ at the indicated $s=\nu^2$. This enclosure of the complete variable-coefficient polar form includes all angular mixing, its potential and the distant regular pole. Its spectral basis is that of $L_0$; it gives quadratic-form bounds on arbitrary sums, not individual Fourier entries of the actual coupled operator.

| $\nu$ | South | North |
| ---: | ---: | ---: |
| $1024$ | $[201.7924,203.0337]$ | $[126.8339,134.7904]$ |
| $2048$ | $[322.3523,323.6126]$ | $[206.3378,214.4206]$ |
| $3360$ | $[448.2172,449.6350]$ | $[282.8950,291.1730]$ |
| $4096$ | $[511.3880,512.9087]$ | $[318.4908,326.8526]$ |
| $8192$ | $[811.2862,813.4337]$ | $[467.1958,475.7703]$ |
| $32768$ | $[2042.3230,2048.4645]$ | $[1002.3311,1011.2365]$ |

The range is wider than that of the radial reference alone, especially on the northern side. In particular these bounds do not certify the small observed return gap at $j=1120$.

## Actual coefficient bounds

The [joint residual and polar receipt](2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) gives $|F|<1.885\cdot10^{-9}$. Its whole positive-side bounds are $b=-B_{22}>.5507$, $W>.6444$ in the south and $b>.4724$, $W>1.1246$ in the north. Write $b_*,W_*$ for these lower endpoints, $F_*$ for the residual bound. The [geometry transfer](../results/R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) gives $|v_\tau|/w<2.105$ by its normalized radial derivative bound, the reference gradient $<2.104$ and its metric ratio. It also gives $\|\nabla^2_gv\|<17.015$ from the reference bound $17$ and the whole Hessian transfer $.014748$. The complete gradient has norm $<2.105$ as well by the Euclidean norm of the two derivative errors $.000096762$ and $.000013190$ plus the reference metric ratio. Thus $\|B\|<18.02$.

Let $L=1/16$. On the two root-relative intervals of that length the directed metric calculation gives $0<u<.086$ south and $0<u<.390$ north. There $.997<w<1.003$ and $1\le w<1.85$ respectively. Indeed $w=1$ at $T=0$. Until the southern root, $u$ decreases from $\sqrt{1-.998^2}<.064$; then it increases up to the northern root where $u<.390$. The southern interval extends at most $.023$ to the left of $T=0$, with $|u|<.086$. The frozen Hermite chart at $T=.8$ has $u_*<.331522$ by direct interval evaluation. R494 bounds the whole physical slope correction by $.000061756$, so $u(.8)<.332$. Up to that midpoint the part after the first root has $u<.332$ by monotonicity. From $.8$ to $1.662$ the slope is at most $.390$, attaining its maximum at the second root. Thus on the northern collar $\log w<.040\cdot.064+(.8-.0396)\cdot.332+(1.662-.8)\cdot.390<.60$, which proves $w<1.85$. Let $w_*,w^*$ denote the corresponding conservative lower and upper constants.

In (8) of R498 put $H'=R/Q$ in increasing $\tau$. The following bounds hold on each positive cell:
$$
 -uF_*/b_*^2-E\ \le H'\le u(18.02)/b_*+E,\quad
 E=\frac{F_*(2.105)w^*}{b_*W_*},\qquad
 |D_{c_0}\log W|\le
 \frac{2(2.105)}{w_*b_*}\left(k+\frac{(w^*)^2F_*}{W_*}\right).
$$
Indeed $H'=u B_{11}/B_{22}-Fv_\tau/(bW)$ and $\det B=KW+F$ with $K\ge0$. The last bound follows from (4). Start both log coefficients at zero. On each closed time cell integrate the two interval velocities $\varepsilon(-u-D_{c_0}\log W\pm H')$ and exponentiate their running upper and lower envelopes. Denote the resulting constants enclosing $a/a_0$ by $A_\pm$ and those enclosing $d/d_0$ by $C_\pm$ on that cell. This transport is valid for every actual angle simultaneously, as it uses only pointwise bounds along the unprojected drift. The shell potential in these coordinates is $V_{\rm form}/a=-(2k+3w^2F/W)/b$. Its possible positive error and that of its signed lower bound cost at most $\epsilon=10^{-6}$ in units of $a_0$ throughout. This last inequality is tested with the actual maximum of $A_+$.

## Variational reduction, including low modes

The true whole positive cap inside the far edge $t=L$ has lower form bound $-a(L)\zeta(L)$ in the transported angle by R495. One can take $\zeta\le1.276$ south and $\zeta\le3.043$ north. Thus the incoming lower comparison ends with the scalar Robin coefficient $-b_F=-\max_\phi[a(L)/a_0]\zeta_{\max}$, replacing the ratio by its directed endpoint upper bound. The upper comparison sets the far trace to zero and extends by zero to the genuine pole.

Divide the form density by the fixed measure $a_0\,d\phi$. Projection onto the complete orthonormal basis of $L_0$ now diagonalizes both *bounds*. For every coefficient $z(t)$, $\int|z|^2\le2L|z(0)|^2+2L^2\int|z'|^2$. Consequently the lower comparison has derivative weight $A_--2\epsilon L^2$, potential $\kappa(sC_- -2A_+/b_*)$, and the additional near-boundary constant $-2\epsilon L$. The upper comparison has derivative weight $A_+$ and potential $s\kappa C_++\epsilon$. On a cell the actual nonnegative $\kappa$ has its full directed range. For the computed $s$ the factor $sC_- -2A_+/b_*$ is positive on every cell, allowing its minimum to be multiplied by the curvature floor. At smaller $s$, use the signed minimum of the product. All replacements preserve monotonicity in $s$.

The lower problem has a finite minimum even on the zero angular channel. For zero entrance trace, $\sup|z|^2\le L\int|z'|^2$. Before the $\epsilon$ conversion the derivative reserve is at least
$$
 \min A_- - L\left[b_F+\int_0^L2\kappa A_+/b_*\,dt+\epsilon L\right].
$$
For the displayed lower comparison after the conversion use $2\epsilon L^2$ in place of $\epsilon L^2$. The difference is only $\epsilon L^2$. The resulting coefficients have reserves greater than $.5275$ and $.4808$ on the south and north at the stated mesh size. Thus obtaining a finite variational bound on a high trace cannot hide an unbounded negative contribution from an unobserved low extension.

For a cell of length $h$ with derivative weight $A>0$, constant potential $c\ge0$, and far response $D$, the near response is
$$
 \frac{D+cb}{1+Db/A},\quad b=h\,\frac{\tanh\sqrt{h^2c/A}}{\sqrt{h^2c/A}},
$$
including the Dirichlet limit $A/b$. The lower calculation permits a negative far Robin coefficient and checks positivity of every denominator. Variational monotonicity then permits separate outward evaluation at the coefficient extrema. For points with small $s$ one may use the variational definitions or the real trigonometric continuation if a cell potential is negative. The reported high spectral points require only positive hyperbolic transfers.

Finally, the map $h\mapsto\sqrt{a_0}\,h$ changes the angular Rayleigh numerator to $\|(\partial_\phi-\tfrac12(\log a_0)')(\sqrt{a_0}h)\|_2^2$. It preserves the parity subspace. The singular-value variational inequalities therefore give, with $\ell_j$ the ordered even threefold eigenvalues of $L_0$,
$$
 \left|\sqrt{\ell_j}/q_0-3j/q_0\right|
 \le \|\partial_\phi\log a_0\|_\infty/(2q_0)
 <\begin{cases}15.23&\text{south},\\12.42&\text{north}.\end{cases}
$$
Indeed $(\log a_0)'=-W_\phi/W$, and (4)'s material angular derivative formula gives a bound $(2.105)\sqrt{1+(P/Q)^2}/\sqrt{W_*}$ for the middle quantity. At a root $(P/Q)^2\le18.02/b_*+F_*/b_*^2$. No derivatives of the angular curvature are used. The actual mean $q_0$ is still required for conversion back to material $j$.

[Directed checker](2026-12-06-e68bc6c3-R498-positive-cap-form-envelope.mjs) · [Exact output receipt](2026-12-06-e68bc6c3-R498-positive-cap-form-receipt.json) · [Reproduction entry](2026-12-06-e68bc6c3-R498-positive-cap-form-replay.mjs)
