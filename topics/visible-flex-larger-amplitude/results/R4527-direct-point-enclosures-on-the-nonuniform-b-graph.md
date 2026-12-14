# R4527. Direct point enclosures on the nonuniform B graph

Keep the initial B surface, the direct R3719 arc and the simultaneous R4523 realization. Use [49357377212](https://github.com/Rogerhu12/math-research-public/actions/runs/49357377212). On strips 89 and 58 use the R4159 additions, also retained by R4171. On 781 use the R4171 addition. Apply the following lower bounds individually whenever the indicated **entire** strip and the common underlying fields are kept.

Write $S$ for the increasing common partition of the R3979 direct arc, including the nonuniform knots. For the indices $(i,a,b,c)$ take
$$
 t=(1-\cos(a\pi/480))/2,\qquad
 x=S_i+(S_{i+1}-S_i)(1-\cos(b\pi/284))/2,\qquad
 \phi=c\pi/4608.
$$
| Source | $(i,a,b,c)$ | Direct above | Physical above |
|---|---|---:|---:|
| R4171 | $(781,287,157,1672)$ | $.4016422869$ | $.4016372869$ |
| R4159 | $(89,290,107,2152)$ | $.4029349258$ | $.4029299258$ |
| R4159 | $(58,288,174,1335)$ | $.4017473748$ | $.4017423748$ |

These interior times have full weight. Include all the indicated clocks when making the common R4523 choices. The time $t$ here runs from zero to one on the direct piece. There is no clock interpolation error charge in these point tests.

**Point evaluation.** Use the initial map $X$ and the R3719 uncorrected moving map $Y$. The 43 position columns consist of the initial position correction, the two affine endpoint corrections, seven low interior columns at degree eight and all 33 high columns at degree 32. The degree-eight endpoint values of the low addition vanish. Use the cosine interpolation nodes in each of these two blocks. The native rational time field and original spectral corrections have their own clocks. Take the first two derivatives of R4495's point formula in the material chart. For the spectral radial variable use the twice differentiated Chebyshev recurrence. For the radial splines take the constant, linear and quadratic coefficients of de Boor evaluation with argument $x+2^{-85}s$, multiplying the last two by $2^{85},2^{171}$ respectively. This is evaluation of polynomial coefficients, so it involves no finite difference. Use exact differentiation of the trigonometric factors.

Take R3979's cubic controls with its binary64 multiplier and the local additions exactly as in the referenced definitions. Use the 17 time factors $(T_j(1-2t)-T_{j+2}(1-2t))/2$, $0\le j\le16$, on the underlying controls. With $G=g_X$, $N$ from $Y_x\times Y_\phi$ normalized, compute
$$
 E=10^9(g_Y-G)-\mathcal L_VG-2h(N\cdot D^2Y),\qquad
 m=\tfrac12\operatorname{tr}(G^{-1}E).
$$
The direct column is a lower bound on $|m|+\sqrt{m^2-\det(G^{-1}E)}$ by Arb. The physical column pays $.000005$ by R4523 after the material inverse. No floating grid allowances are used in the direct column.

SHA-256 of coupled-report-0.json

    7566a25c6d0cfb68939362b3f250d45a37bd95d4ddbb164ba8ead3b8f6588fba
