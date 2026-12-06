# The same two nonlinear weak equations along the physical phase parameter

Use the R511 tests, the same fixed Cartan field $U$, and the **physical** scalar $v_b+c$. For each stated $c$, fill both polar disks at their shifted Dirichlet means by the real R484 graphs. Their nonconstant Dirichlet data do not vary. The output multiplication and change of angular variables in R501 stay respectively one and the identity because the scalar shift has zero gradient. The positive collar control $\nu$ has no support at either cut or in the negative band. The actual center difference, nonconstant amplitude anchor, and complete optical foot for each $c$ agree with the corresponding ones at $\nu=0$. In particular the material phase observes the same $c$ in this result and in R505.

For every $|c|\le10^{-7}$ the two full nonlinear weak projections of R511 have a unique simultaneous zero $(\nu(c),\kappa(c))$ in $|\nu|\le9\cdot10^{-7}$. Both functions are continuously differentiable. The following strict bounds use nested physical intervals; uniqueness on the largest one identifies the roots obtained on the smaller rectangles.

| Range of $|c|$ | Bound on $|\nu(c)|$ | Bound on $|\kappa(c)|$ | Minimum margin at the two metric faces |
| --- | --- | --- | --- |
| $10^{-8}$ | $8.53636\cdot10^{-8}$ | $8.787\cdot10^{-12}$ | $6.9587\cdot10^{-9}$ |
| $4.465\cdot10^{-8}$ | $3.81442\cdot10^{-7}$ | $7.513\cdot10^{-11}$ | $9.3553\cdot10^{-9}$ |
| $10^{-7}$ | $8.62305\cdot10^{-7}$ | $3.099\cdot10^{-10}$ | $2.07508\cdot10^{-8}$ |

The respective half-widths used for the two metric faces are $10^{-7},4\cdot10^{-7},9\cdot10^{-7}$. This assertion gives no value of $c$ at which the phase closes and no conclusion that the associated multiplier vanishes.

## Real second-variation estimates on the support

Write $S=(p^2+a^2)/w^2$, $e=d'p/w^2$, $h=d'a/w^2$, $h_2=d''/w^2$, $H(s,c)=W+(1-e^{-2sd})S+2c$ where $s=\nu$. Set
$$
 D=e^{-2sd}\{A+sB+s^2D_2\}-(2+X+C)+e^{2sd}-(K-sh_2)H,
$$
$$
 A=KW+F+1+X+C,\qquad B=e(X-C)+2M_1h,\qquad D_2=-e^2-h^2 .
$$
Then the weak body is precisely $w^2D H^{-3/2}$, and $D_c=-2(K-sh_2)$, $D_{sc}=2h_2$. These formulas follow by multiplying the physical Gauss equation by $e^{2sd}$ and expanding the determinant before applying any interval estimate. The support lies in the exact southern spherical segment $K=.998^2$. The [directed price calculation](2026-12-07-e68bc6c3-R487-two-actual-weak-rows-along-the-phase.mjs) covers its 1024 closed cells in $x\in[0,1]$; each uses the explicit $u,w^2,d,d'/w,d''/w^2$ formulas of R507 including both flat ends. All scalar field bounds used in these formulas are the real whole-annulus R511 inputs.

In each cell let $V=H$ and use partial subscripts for $s,c$. In absolute value and after removing the common positive weight $w^2V^{-3/2}$ the second and mixed derivatives of the body are bounded respectively by
$$
 |D_{ss}|+3|D_s||V_s|/V+
 |D|[(3/2)|V_{ss}|/V+(15/4)(V_s/V)^2],
$$
$$
 2|h_2|+3|D_s|/V+3|K-sh_2||V_s|/V+
 (15/2)|D||V_s|/V^2 .
$$
For $|D|$ use $|F|+2K|c|+|s|\sup|D_s|$. The value and derivative bounds for the quadratic $A+sB+s^2D_2$ use the explicit three coefficients above. Integrating these positive upper bounds with $|U|\le2.105$ gives $|\partial_{ss}\langle U,f\rangle|<506.381$ and $|\partial_{cs}\langle U,f\rangle|<542.454$ throughout the largest parameter box. No uncertain signed coefficient is replaced by zero.

## The shifted polar fillings and the base scalar slope

At either cut $C$ and the annular derivative $p_b$ stay fixed under $c$ and under the interior positive control. The raw conormal row is, up to its prescribed outward sign,
$$
 D_b(c)[p_b-P(c)],\qquad
 D_b(c)=D_b(0)\{W_b/(W_b+2c)\}^{3/2}.
$$
Here $P(c)$ is the entire nonlinear cap's returned normal derivative. R506 gives the two total zeroth-order mismatches below $3.741336\cdot10^{-12}$ and $1.976420\cdot10^{-10}$. Its full bounds for $|D_b(0)-a_*|$ are $.000571536$ and $.000050975$, with $a_*<.225624,.1435$. Thus on the stated scalar range $|D_b(c)|<.3$ and $|\partial_c D_b(c)|<1.426$. The full true mean column of R484, as priced on these physical traces in [the cap row proof](2026-12-06-e68bc6c3-amplitude-final-physical-constant-cap-rows.md), gives
$$
 \sum_{S,N}\|P(c)-P(0)\|_{1.01}<.0002 |c|.
$$
For this wider $|c|\le10^{-7}$ the true cap center satisfies $|d_0(c)-d_0(0)|\le |c|/(.99919\cdot2.09)<4.80\cdot10^{-8}$ at both cuts. Since $T$ scales inversely with $d_0$ for a fixed nonconstant physical trace, the shifted normalized inputs remain below $.001182$ and $.000140$ respectively, within the R484 radius $.00296745$. The R484 differential formula bounds the local mean slope by $1.001w\rho/(|u|d_0^2)$ and the nonmean $|D_\theta|$-slope by $.00027 w\rho/|d_0|$. Substituting the R494 physical cuts and this enlarged center interval still gives mean slopes below $.000160,.000029$; the two nonconstant slopes together contribute less than $.000001$. The analytic norm here includes the mean and the entire nonconstant angular trace. The cap proof bounds the mean and $|D_\theta|P^\circ$ separately, so dividing the latter by three suffices.

R504 gives $|\partial_c\langle U,f(0,0)\rangle|<.000174515$ **including the two cap derivatives**. To use this signed cancellation at finite $c$, charge the cap Lipschitz constant twice, once for the cap difference quotient and once for its derivative at zero. Their sum before multiplying by $2\|U\|_\infty$ is at most $.3(.0002)+1.426(2.02\cdot10^{-10})$. The annular scalar second derivative bound follows immediately by differentiating $w^2(F-2Kc)/(W+2c)^{3/2}$ twice and using the total material area bound $2.966(11.970)$. It is $<7007.470$ after multiplication by $U$ and integration. These facts prove
$$
 |A(0,c)|\le 2.105886\cdot10^{-16}+.000777490\,|c|,\qquad
 |A_s(0,c)|<.000077223 .
$$
The area equation has the exact body $G(s,0)-2c(u_S-u_N)$, because the integral of $d''$ on the collar is zero. At the cuts the identity $H(s,c)^{3/2}D_b(c)=-C_b$ cancels the scalar-dependent normalization. The two area cap jumps consequently vary by at most $.3(2.105)^3(.0002)|c|$.

## Elimination along the compact physical interval

With $r=\sqrt{2v_b}$, the baseline geometric density satisfies $d\mu_\gamma=w_b^2\sqrt W\,r^{-3}d\tau d\theta/(2\pi)$. The area pairing of the multiplier at zero therefore has absolute value at most
$$
 \int (W^{3/2}/r)|Z|d\mu_\gamma \le (\sup r^2)\int |Z|d\mu_\gamma<4.4311(4.001).
$$
The last bound uses R504's actual near-round area. For $c,s\ne0$, multiply the density bound by $e^{2sd}(C_s/C)^\chi[(W_s+2c)/W]^2[2v_b/(2v_b+2c)]^2$. For the axial multiplier only the half power of the $W$ ratio occurs. R511's logarithmic estimates of the real positive factors bound their $s$ derivatives. Together with the base scalar slope, the mixed derivative, the real second metric derivative and the unchanged R507 area slope (the [8192-cell central integral](2026-12-06-e68bc6c3-amplitude-refined-central-mean-column-receipt.json) gives $G'(0)<-.474089798$; the proved $|G''|<127.483411$ gives $G'(s)<-.473974$ throughout), this yields on the stated box
$$
 |B|>1.1372921,\quad |R|<17.729232,\quad
 |\kappa|<3.098003\cdot10^{-10},\quad |\partial_s\kappa|<.000468648 .
$$
Eliminate $\kappa=-A/B$. The two face values of the remaining area equation have opposite signs with margins $>2.07508\cdot10^{-8}$ and its $s$ derivative is $<-.46566510$. Dividing its residual at $s=0$ by this last slope gives the sharper uniform root bound in the statement. The nonzero derivative proves the parameter dependence by the ordinary implicit function theorem; uniqueness lets the local functions agree across the whole closed interval. All area and energy pairings throughout use $d\theta/(2\pi)$.

[Short directed receipt](2026-12-07-e68bc6c3-R487-two-actual-weak-rows-along-the-phase-receipt.json)
