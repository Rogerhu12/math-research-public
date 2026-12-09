# Ten actual polar incidences on the complete negative meridian

Fix the R607 meridian, its original metric, its two moving turning latitudes and the R614 type-fixed positive-wing form. In the negative band we use the same typed Jacobi principal part, the full potential including the actual Gauss residual, and the positive-$\tau$ material conormal. Write $\Lambda_e$ for the complete physical Dirichlet-to-conormal form at end $e$, including the full wing and true regular polar disk. In material angle $X=3\theta$ use $e_0=1$, $e_j=\sqrt2\cos(jX)$, $1\le j\le4$. The true southern and northern Cauchy data are respectively $(e_j,+\Lambda_S e_j)$ and $(e_i,-\Lambda_N e_i)$. Angular integrations below use $d\theta/(2\pi)$. Every returning intermediate angular order is retained.

We have constructed ten signed full-meridian trial waves, complete enclosures of their canonical volume defects, and the following whole-angular bounds for the pressure errors on their actual incident caps. In the $E_0$ energy at the common physical latitude, a pure incident pressure error on the south costs at most $(.816993,.219347,.228673,.250573,.290787)$; the five northern bounds are $(.307337,.141311,.150967,.180510,.204620)$. The pressure-error-to-pressure-error term of the northern $i=3$ and southern $j=2$ full physical Wronskian costs less than $.435540$. Neither pressure action is evaluated on a projected Dirichlet problem. The following sections give all 25 bounds and the formula which converts the saved curves to true signed boundary actions. These concern the uneliminated physical waves. Conditioning any such action on the exterior solution of the finite boundary problem additionally requires its two exterior arms.

## Signed curves and complete distributed errors

For every $E_0,E_1$ forcing integral the table includes the adjacent moving-root pad. Entries precede multiplication by the homogeneous gains. An incidence is propagated from its own end to the opposite end while retaining both Cauchy components. Both $\tau$-half names indicate integration over the corresponding *physical* half, regardless of launch direction.

| Incident cap | Physical half | Cost | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---:|---:|---:|---:|---:|
| South | South | $E_0$ | 0.003073 | 0.006238 | 0.007211 | 0.012626 | 0.023856 |
| South | South | $E_1$ | 0.002201 | 0.048948 | 0.098259 | 0.156438 | 0.249224 |
| South | North | $E_0$ | 0.011380 | 0.033974 | 0.078012 | 0.074420 | 0.104510 |
| South | North | $E_1$ | 0.008343 | 0.314503 | 1.057192 | 1.520376 | 2.988611 |
| North | South | $E_0$ | 0.005066 | 0.012094 | 0.011834 | 0.022442 | 0.059669 |
| North | South | $E_1$ | 0.004058 | 0.077079 | 0.119836 | 0.161348 | 0.214395 |
| North | North | $E_0$ | 0.019086 | 0.036571 | 0.042577 | 0.043590 | 0.042565 |
| North | North | $E_1$ | 0.010833 | 0.194366 | 0.423933 | 0.635651 | 0.816945 |

Each piece is a literal degree-three Bernstein polynomial in physical $\tau$, with 129 normalized real material cosine coefficients in height and pressure. Its nodal Cauchy pair agrees from both adjacent pieces, including the midpoint $5.45176731631273$. The named initial pressure is the projection through material order 128 of the earlier *full* P4 equilibrium primitive. The named coefficients at 129 through 771 have Euclidean norm below $2.2\,10^{-11}$ in each column. The remaining discrepancy is the true incident cap functional, charged below. The two short end brackets are extended constantly and paid up to the actual roots.

For positive-$\tau$ momenta denote the four actual signed weak coefficients by $d,s,g,v$; $d=CJ<0$. For a trial $z=(y,p)$ set
\[
 m=p+d y_\tau+s y_\theta,\qquad
 r=p_\tau-\partial_\theta(s y_\tau+g y_\theta)+vy .
\]
The residual $F=z'-{\cal H}_\tau z$ has components $(m/d,r+\partial_\theta(sm/d))$. In particular a negative latitude traversed backwards still uses the same momentum. The grid calculation uses all four named cubic coefficients, their angular derivatives and their compression tails. It intersects each time polynomial with the original 4119-element whole physical coefficient ledger. For the first three coefficient remainders, the real envelopes supply angular derivatives on the complete $.005$ physical strip via three lines and Cauchy. The ledger carries the actual $\chi F/C$ and full $3w^2F W^{-5/2}$ terms. The curvature in an ordinary closed cell is bounded from below using its actual signed potential, with the original $2\,10^{-7}$ perturbation allowance. Within $.0008$ of a turn the respective lower slopes $20.35,2.1964$ give the independent integrable bound. Integrating an unknown root pad costs at most $14\sqrt{h/\mu}$ times the full-cell RMS. Here the endpoint supremum-to-RMS factor $7$ covers every degree-six residual component. The squared central residuals have time degree at most 12. Seven bracketed Gauss nodes and the 2048 angular samples therefore integrate their named mean squares exactly in exact arithmetic. The source charges arithmetic envelopes and outward summation separately. All 3933 pieces and 62 sequential block hashes per side are replayable.

Use $\kappa=-w^2K$, $z_\tau=\sqrt\kappa$, $a=W^{3/2}/(-C)$ and $D=1/(w^2(-C)\sqrt W)$. The strong square has terms $D|y_\theta|^2+a|p|^2/\kappa+4|y|^2/a$. The primitive square has $|y|^2/a$, the primitive of $p-\bar p$ in $1/(\kappa D)$ and $|\bar p|^2/\kappa$, with the same permissible primitive constant as the R607 signed Perron comparison. The true $G_{1,e}$ are bounded by $(6.088852,1.923982)1.00040$ and $G_{0,e}$ by $(6.646967,2.180195)1.00052$. These price every inward subinterval by the existing nonnegative Perron rates. At the common section the skew pairing costs $.3951 E_0 E_1$, in either order. At an arbitrary slice preserve the mean using $z_\tau\max(1,\sqrt{\sup a}/2)E_0E_1\le2.5 z_\tau E_0E_1$. This follows by integrating the primitive term by parts and applying Cauchy--Schwarz as a single three-component estimate. [Physical energies](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md).

## True pressure on every frequency

Let $P_{e,j}$ be the named 129-coefficient primitive, and $d_{e,j}=\Lambda_e e_j-P_{e,j}$. For any real angular height $h$ the true Poisson variational estimate gives
\[
 |d_{e,j}(h)|\le r_{ej}\sqrt{(\Lambda_e h,h)+R_e\|h\|^2}+b_{ej}\|h\|.
\]
The pressure reader includes the previously retained face, full material and true polar contributions. Our $b_{ej}$ is the saved full-face allowance plus $.000000756$ south or $.000001949$ north and the literal pressure tail $2.2\,10^{-11}$. Here $(R_S,R_N)=(1.719,1.399)$ and $r_e$ is the full zero-turn energy remainder of the individual trial. For the first five heights a diagonal majorant of $\Lambda_e+R_e$ is $(1.38857,4.47646,8.21419,11.47309,12.73621)$ south and $(.68041,2.38537,3.17554,3.60891,3.84033)$ north. The checker verifies each diagonal against the original signed form, its entry radii and the absolute off-diagonal sums. For larger orders use the actual common tent of length $\ell=\min(.00589998,(6D_0/[9c_0j^2])^{1/3})$ and cost $k_j=R_e+J_0(D_0/\ell+9 c_0 j^2\ell^2/12+100\ell)$. The two installed triples $(J_0,D_0,c_0)$ are $(1.09360,2.361861,58)$ and $(1.004634968,.813586444,49)$. A common length chosen for the maximum order also bounds all modes of a dyad by Fourier orthogonality on the lift. All polar solutions after specifying this boundary height stay unprojected.

For positive $\tau_0,\eta$, bound the full positive energy by $(1+\tau_0)$ times the low diagonal plus $(1+1/\tau_0)$ times the high tent diagonal. Then the squared norm of the functional after division by the diagonal square root of
\[
 W=(1+\eta)r^2 k_{\rm combined}+(1+1/\eta)b^2 I
\]
is at most one. These are common ellipsoids for the whole angular pressure. The constants for different uses may be optimized independently for the same exact pressure.

We split the physical order into singletons zero through four, $5,\dots,7$, and full dyads from 8 through $2^{23}-1$. For a dyad $n\le |j|\le m$, inject its true pressure impulse by lifting it under the density drift from the actual root. In physical launch angle $x$ write $J$ for the flow Jacobian. With $A=19.7$, $D_-=1/52$, $D_+=4.7$ and $A_x=69000$, the strong and primitive costs at the common section are at most
\[
 s_e=G_{1,e}\{\ell[\sqrt {D_+}(A_x+3m A)+2\sqrt A]+\sqrt{A/\kappa_\ell}\},
 \qquad
 w_e=G_{0,e}\{\ell\sqrt A+(\sqrt{D_-}\,3n\sqrt{\kappa_\ell})^{-1}\}.
\]
For the constant replace the last primitive numerator $1/(3n\sqrt{D_-})$ by $1+21\ell$, since the primitive of its transported density minus one is the inverse drift displacement. Frequencies inside the propagation are unrestricted. Minimize strong and weak costs separately. These formulas follow by removing the transported density at the switch and integrating its exact height forcing before the switch. On any earlier inward slice, $z_\tau E_0$ costs at most $z_{\max,e}w_e$: the instantaneous transported primitive has the same numerator and $z_{\max,e}\ge\sqrt{\kappa_\ell}$. After the switch apply the complete inward gain. [Physical impulse construction](2026-12-08-e68bc6c3-R596-unweighted-interior-physical-green.md).

Here $a/J=wW e^{-\int H}/Q_s$ and $D/J=e^{-\int H}/(wWQ_s)$, so the whole-half input $w\le1.726,W<4.426,Q_s<5.225(1.00023),1/Q_s<1.976(1.00023),e^{|\int H|}<1.30,w>.89,W>.630$ supplies those three global constants. Strong switches are restricted to $\ell<.000299$. In these complete core intervals the real $H_\theta$ bounds are $1.028235,.144185$; $J<13.5$, $|W_\theta/W|<31$. The derivative of $a/J$ costs at most $A[13.5(31)+5.225(1.976)(1.00023)^2/.0037+.000299(13.5)(1.028235)]<69000$. The old full physical source gives $|c|<3$ and $\sup D^{-1}<49$ for the mean. [Signed turning density](2026-12-09-e68bc6c3-R617-signed-turning-density.md).

All switches use the original signed cubic mean potential, bounded on the *closed* interval between the two extreme possible true switch points. Each of the 24 original bank hashes is verified. Since $V_b=-2\kappa_b J_b$ and $.107<J_b<2$, the interval upper $v$ gives $\kappa_{\rm actual}\ge -v/4-2\,10^{-7}$ whenever this is positive. Intersect with the true lower collar slope times the prescribed root distance. The 153 binary-rational trial lengths are accepted only at a positive lower bound. The complete physical half suprema of $z$ obtained from all bank cells are below $2.905081,.935773$, respectively.

For a southern and northern dyad use $\min(.3951s_Sw_N,.3951w_Ss_N)$ and the published full $T_{12}$ norm at the smaller of the two cutoffs. Conjugate the resulting scalar matrix by the two diagonal $\sqrt W$ factors. For every positive rational vector $v$, its operator norm is at most $\sqrt{\max_i[(M^tMv)_i/v_i]}$. The floating-point power step only proposes $v$; the actual proof uses its exact binary rationals and outward 150-bit square roots/products. A single weak cost is $\sqrt{\sum_i W_i w_i^2}$. The same proof multiplied by $z_{\max,e}$ covers all earlier slices.

The remaining actual pressure above $2^{23}$ has $L^2$ norm below $1.394\,10^{-18}$ for each datum. Indeed the true physical map $X(Z)$ has $|X'|<3.391$ on $|\Im Z|\le.00048$ and real $X'> .919527(.8103879867)/(5.225(1.00023))$. Real conjugation cancels the odd Taylor powers in $\Re X'$. Integrating the Cauchy series on $a=.000096$ gives $\Im X(Z+ia)\ge a\inf X'-3.391a^3/[3(.00048^2-a^2)]>.0000091$. The same contour with the opposite sign treats the negative Fourier order. Apply the R619 translated **bilinear** Poisson form to both incident and testing physical heights on a common displaced contour. Its unrestricted norm is $<1034$ on each cap. No Frobenius multipliers occur for prescribed physical heights. In physical label angle the derivative of $e^{ijX}$ costs $3|j|3.391$ times its height. A tent costs $\sqrt{1/l+l/3}\|h\|_\infty+l\sqrt{60/12}\|h'\|_\infty$, $l=.005999$. The low input and its derivative cost $1.42$ and $1.42(12)(3.391)$. Including the two Fourier signs gives a complete high coefficient bound $10^6(1+j)e^{-.0000091j}$. The checker sums the squared geometric majorant from $2^{23}$, using a positive rational degree-160 Taylor lower bound on $\exp(.0000091\,2^{23})$. The numerical consumer rounds this $1.394\,10^{-18}$ estimate outward to $10^{-15}$ before forming the reported quadratic and single-arm bounds. The discarded angular tail is then priced on either leg by the whole $3089.379$ physical $T_{12}$ and the finite ellipsoid's maximum norm, with the tail-to-tail term included. [True trace normalization](../results/R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) · [Translated cap form](2026-12-09-e68bc6c3-R617-separated-physical-cap-bands.md).

The resulting two-pressure quadratic errors (northern rows, southern columns) are below
\[
\begin{pmatrix}
4.466426&1.011055&.875946&.818622&.877827\\
1.950046&.436579&.378451&.353775&.384761\\
1.946487&.421403&.375150&.353607&.388417\\
2.222354&.473736&.435540&.413925&.455440\\
2.396471&.527893&.475536&.468159&.515765
\end{pmatrix}.
\]

## Signed reduction for all physical forcing

Put $\omega(z_N,z_S)=\langle p_N,y_S\rangle-\langle y_N,p_S\rangle$. For the literal waves write
\[
 B_\tau=\langle d y_{N,\tau}y_{S,\tau}
 +s(y_{N,\tau}y_{S,\theta}+y_{N,\theta}y_{S,\tau})
 +g y_{N,\theta}y_{S,\theta}+v y_N y_S\rangle .
\]
Integration by parts on the complete material circle gives
\[
 \omega(z_N,F_S)=-\partial_\tau\langle p_S,y_N\rangle-B_\tau+
                  \langle m_Nm_S/d\rangle .
\]
Let $\Delta_e=z_e^{\rm true}-z_e$. Expanding the two true waves at the common section and integrating each linear volume insertion in the proper direction reduces the first term to
\[
 \langle p_N(N),y_S(N)\rangle-\langle p_S(S),y_N(S)\rangle+
       \int_S^N (B_\tau-\langle m_Nm_S/d\rangle)\,d\tau .
\]
The two linear polar errors are $-d_{N,i}(y_S(N))-d_{S,j}(y_N(S))$. The remaining signed terms are exactly
\[
 \int_S^m\omega(F_N,\Delta_S)\,dt-\int_m^N\omega(\Delta_N,F_S)\,dt+
                    \omega(\Delta_N(m),\Delta_S(m)).
\]
The signed expression uses a single pair of end traces and one full material integral. In its quadratic remainder split $\Delta_e$ into its initial cap-pressure response and the zero-data response to $-F_e$. This gives the two directional integral terms and the four choices at the midpoint; the preceding critical estimate accounts for the cap--cap choice. Arithmetic and coefficient changes of the signed integral, including both possible root-pad omissions, are independent of that remainder. The three original parameter coordinates, the two actual gauges, the physical phase and both exterior Schur arms remain in the global problem.

## Direct end terms against a complete exterior band

For a signed southern trial take its literal $(y,p)$ at the northern root; for a northern trial take these at the southern root. The direct end term on a pure opposite optical test $u$ is $\langle\Lambda_e h,y\rangle\pm\langle h,p\rangle$, with standardized physical height $h(X(Z))=m^{-1}(Z)d(D_Z)^{-1}u(Z)$. It is distinct from the two remaining volume terms in the mixed exterior arm. For every $|j|\ge J$ in the true exterior, including its infinite continuation, set $a=.00048$, $X_1=3.391$, $k_{t,e}=25,60$ and
\[
 f_J=\sqrt2 (1+J)^{1/6}e^{-aJ}/.44,\qquad
 \ell_J=\min(.005999,(6/[k_{t,e}(3J)^2])^{1/3}).
\]
Write $P_\infty$ for the sum of the absolute physical coefficients of $p$ on the shifted root chart with their real-cosine normalizations and factors $e^{aX_1 j}$. Define $Y,Y'$ by the same sum for $y$, with an additional $3X_1j$ for its physical label derivative. For any $0<l\le .005999$ let $L_y=[(1/l+l/3)Y^2+k_{t,e}l^2{Y'}^2/12]^{1/2}$. Then the two direct end contributions together on a unit standardized exterior input cost at most
\[
 f_J\left\{{\rm MU}_e L_y
 \left[3\sqrt{1/\ell_J+\ell_J/3+k_{t,e}(3J)^2\ell_J^2/12}
        +30000\ell_J\sqrt{k_{t,e}/12}\right]
       +3X_1P_\infty\right\}.
\]
For each exterior Fourier sign take the R619 translation toward decay of the high test, on the same contour as the prescribed full low test. Orthogonality separates its scalar and angular derivative norms before multiplication by $m^{-1}$. The R615 bound $d(j)^{-1}<(1+j)^{1/6}/.44$ and the R607 end-chart estimate $|m^{-1}|<3$ on $.00079$ give $|\partial_x m^{-1}|<9/(.00079-.00048)<30000$. Here $x=Z/3$. With the common width $\ell_J$ the diagonal multipliers for both the height and angular derivative achieve their upper bounds at $J$: beyond $J$ their logarithmic derivatives before the exponential are at most $7/(6J)<a$. The $\sqrt2$ combines the two signs. For the direct material conormal term the physical measure contributes $X_Z$, bounded by $X_1$; its product with $p(X(Z))/m(Z)$ is bounded on both contours. Thus both the incident normalization and the measure change are included. The [terminal reader](r508_physical_material_integral/r634_actual_terminal_arms.py) uses the actual opposite traces for all ten incidences and $J=45000,64000,68500,75000,2^{19},2^{28},2^{34},2^{48}$. These are physical pairings with the original standardized test, before any additional outside compensation in the finite Schur equations. [Original off-cone trace maps](2026-12-08-e68bc6c3-R607-optical-boundary-off-cone.md).

## Reproduction

The two actual physical incidences were measured by [the physical source](r508_physical_material_integral/r634_two_cap_incidences.py) in [run 48417218118](https://github.com/Rogerhu12/math-research-public/actions/runs/48417218118), jobs 148708511631 (south) and 148708511087 (north). Southern artifact 16340946012 has ZIP SHA256 b1c829e080a544e4d4a89ada323280a9770f886fe08b62deb78b8010419a5dff; northern artifact 16341481887 has 7f4c7eaf5c0a24a4106e3e9a5e78dc064365bf612a992716d1af1eac1a8c7cf6. The two small Cauchy/result NPZ hashes are 5c6615d51718d27871fb7ebbd093d95793c9642f3af4e8a71b9939157db708d9 and 7cbae3d8e1dd4bfddcca7c3d3b837c0f3a186e4e964f5abcf4770a154a2c2983. Each receipt preserves all 62 literal block hashes, every time span and its original angle convention. The original 24 signed-bank artifact is 16244027785, the whole coefficient ledger 16225684784, the ten actual polar traces 16336155492. The two jobs made actual pulls at 22:10:24.563311 and 22:10:42.152001 UTC south, 22:10:23.981790 and 22:10:39.271310 north, all at 8e87f794a691ae50bd66b7db7ebb5bdf980022c1. They read both unchanged instruction blobs b9484a599d60e395cafa7258690df32bca330fc2 and 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12.

## The signed result for all twenty-five original physical tests

The complete oriented body and both complete endpoint pressures give the following enclosures. The row is the northern test and the column the southern input. The mean is index zero. All 25 cells include full intermediate physical waves, both unrestricted positive wings, and both true free-pressure errors. Outward decimal rounding here is deliberately coarser than the archived intervals.

| north \ south | 0 | 1 | 2 | 3 | 4 |
|---:|---:|---:|---:|---:|---:|
| 0 | [-4.51218, 4.51263] | [-1.29048, 1.29157] | [-1.73900, 1.73626] | [-2.07864, 2.07671] | [-3.29809, 3.29673] |
| 1 | [-2.54812, 2.54780] | [-0.73461, 0.82325] | [-1.18970, 0.88676] | [-1.38160, 1.08550] | [-2.02084, 1.78737] |
| 2 | [-2.94132, 2.96476] | [-2.50086, -0.65523] | [2.81213, 5.36679] | [2.03288, 5.05416] | [0.42746, 5.02486] |
| 3 | [-3.58715, 3.59032] | [-1.72103, 0.52852] | [3.81193, 7.04071] | [-5.24862, -1.44229] | [-7.56603, -1.80351] |
| 4 | [-4.22066, 4.22071] | [-1.41527, 1.25398] | [-0.50341, 3.23586] | [-5.44002, -0.87669] | [-2.91557, 3.94293] |

Eight entries have a certified sign. The minor with northern modes 2,3 and southern modes 2,3 has negative determinant less than −11.805. Indeed the two positive off-diagonal entries have product greater than $2.03288(3.81193)$ and the first and last diagonal entries have product less than $−2.81213(1.44229)$. Their contributions have the same determinant sign. The same two northern modes on southern 2,4 have determinant less than −6.701. In particular the bare physical material action has rank at least two on these ten prescribed height directions. These are original normal and test trace pairings. The two exterior feedback arms in a Schur matrix and all parameter and gauge couplings must still be included before using its inertia.

The first exterior group starts at $J=45000$. The bounded sums of **direct terminal trial terms**, in increasing material mode, were 0.019065, 0.092399, 0.244140, 0.280914, 0.444808 for trials arriving from the south, and 0.017336, 0.039245, 0.042906, 0.005979, 0.027253 on arrival from the north. The artifact retains separate full-cap and physical-conormal contributions, and all eight infinite-threshold results. These direct numbers price the literal opposite trace in the displayed endpoint identity. They do not include the signed body response in the complete mixed arm.

[Run 48427805294](https://github.com/Rogerhu12/math-research-public/actions/runs/48427805294), job 148746015863, verified the original inputs and pinned sources at 68f1197e065a6f37d749f208aa135e76c7d675fb. Its genuine pulls were 23:10:28.815151 and 23:10:50.368290 UTC on 2026-12-09 at that commit. Both instruction reads returned the original root blob b9484a599d60e395cafa7258690df32bca330fc2 and topic blob 7e2b93d66ee7dc61b0962cd6f2545dceb01daf12. Artifact 16346161275 has ZIP SHA256 4d2b1d88bac3ccd9079cfab59b32eef46359e9d6a512ee6ead8bb030fc8689a1. The final complete signed costs JSON has SHA256 1ff8579b5b34036a6beb3b412727f6f0f3fc24c43297a090424658361ea78bf6. Its critical ledger uses the conservative $10^{-15}$ whole angular remainder and the complete boundary sum in the preceding proof.
