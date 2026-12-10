# The two moving positive Dirichlet-to-Neumann maps for arbitrary turning height

On either wing give the current true turning circle arbitrary Dirichlet height and eliminate the whole positive interior, including its genuine polar disk. Write $\Lambda$ for the outward variational conormal. Use the curvature angle $x_\theta=Q/q$ of the [two incident pressures](2026-12-10-e68bc6c3-R634-the-two-incident-curvature-pressures-of-the-genuine-body.md); all scalar coefficients along the specified closed path vary with $\lambda$. Denote $D_n=(1+n^2)^{1/2}$ for physical frequencies $n=3j$. Identify the height $H^{1/3}$ and pressure $H^{-1/3}$ spaces with $L^2$ by the diagonal weights, so the represented map is $T=D^{-1/3}\Lambda D^{-1/3}$. The following are operator bounds on the entire stated bands, with the actual first-order scalar multiplier included.

| End | $\Re(QTQ)$ lower bound | $\|QTQ\|$ upper bound | $\|P_{\lvert j\rvert\ge24576} T P_{\lvert j\rvert\le354}\|$ | Reverse block |
|---|---:|---:|---:|---:|
| South | .684392 | 4.141264 | .00002350738 | .00002350740 |
| North | .070585 | 1.561710 | .000001815263 | .000001815264 |

Here $Q=P_{\lvert j\rvert\ge355}$; the lower bounds multiply $I$ on its range. In particular both compressed positive blocks are invertible on their full infinite-dimensional spaces by coercivity. In the two-line Hardy norm (squared weight $\cosh(2ns)$), on the common width .00005 the whole maps cost $<846.243/329.548$; the corresponding $QTQ$ maps cost $<13.109/5.723$. At the larger respective widths .00022/.000275 those high blocks cost $<19.350/102.138$. The same-width estimates preserve the Fourier order, from height $1/3$ to pressure $-1/3$. These are genuine positive components of the moving two-ended boundary equation. The negative propagator and its interaction with both height rows enter that separate equation.

**The high real lower bound.** For a boundary frequency $n$ in $Q$ set $\ell=.60 D_n^{-2/3}<L=.005999$. In the real transported coordinates let $v=e^{-\int\zeta}u_n$, where the radial ground profile obeys $|\zeta|\le g$. Integrating against $2t/\ell^2$ on $[0,\ell]$ gives the exact trace formula
$$
 u_n(0)=\int_0^\ell(2t/\ell^2)v\,dt-\int_0^\ell(1-t^2/\ell^2)v'\,dt .
$$
The two dual factors for $\sqrt t\,v,v'$ are $\sqrt2/\ell,\sqrt{8\ell/15}$. Use the positive weights $A_-,k_{\min}D_-$ in the previous proof. The lower bound for the whole real symmetric form on arbitrary nonzero height retains .9977 times the ground gradient squares and the debit $-\beta\|h\|^2_{L^2_\theta}$, with $\beta=1.722050/1.398932$. Indeed the zero-height radial deficit is below .000022; the original two-term estimate spends $101(.000022)<.0023$ on the radial part and has already included the homogeneous part in $\beta$. The angular and real disk squares stay positive. All generated interior harmonics remain in the form. [Nonzero-height ground identity](2026-12-10-e68bc6c3-R634-positive-ground-estimates-on-the-complete-measured-correction-box.md) · [Both repaired true caps](2026-12-10-e68bc6c3-R634-the-genuine-caps-of-a-closed-material-correction.md)

Temporarily take the coefficient of the nonsymmetric first-order term to be zero, keeping all current scalar and metric coefficients. For its map $T_0$ put $a=.60,\ n_0=1065,\ m=w_*(.47)/(1.02\sqrt{1.740})$. The preceding trace and the trial $(1-t/\ell)_+$ give the two bounds
$$
 L_0={.9977e^{-2gL}\over(8/15)a A_-^{-1}+2(1+n_0^{-2})D_-^{-1}/(k_{\min}a^2)}
      -{\beta\over m D_{n_0}^{2/3}},\qquad
 U_0={A_+\over a}+D_+ k_{\max}a^2/12+V_+a/(3D_{n_0}^{4/3}).
$$
For the upper bound use the minimum of the symmetric energy over extensions of the given height; the positive zero-height form establishes this minimum. South gives $L_0>.693349,\ U_0<4.132307$; north gives $L_0>.074012,\ U_0<1.558283$.

**The real first-order term.** Write $B_\kappa=B_0+\kappa K$ and $D(z)$ for the full zero-turn comparison energy. On the varying physical cutoff the coefficients of $K$ on the radial and angular derivatives are below 1200 and 620000. The prefactor costs $1.01/(.898^2\cdot.387)$; the radial numerator is at most $66(5.01)$, the angular numerator $66/.005+66(3/.00114)$. This uses the exact angular derivative of $(1-\chi)\log(-C)+\chi\log(-C_A)$, its absolute logarithms $<3$ on .00114, and the original full $b_b$. Off the cutoff the term vanishes. [Scalar first-order formula](2026-12-10-e68bc6c3-R633-a-bounded-output-with-the-exact-physical-derivative.md)

On $t\le L$ use the previous collar zero-height Hardy estimates. On $L<t<.021$ use the original $800000$ physical gradient price and the stronger local value price $.021[7.29e^{26(.021)}/(2W_*(.023))]^{1/2}$. The latter follows by integrating the actual radial ground square from the turn. For $t\ge.021$ the whole value price is 400, the angle derivative price $\ell_*^{-1/2}$ and the time derivative price $.023^{-1/2}+3.14/\sqrt{\ell_*}+400g$, where $\ell_*=(K_{\min}-F_{\max}/W_*)/(12.254\sqrt{7.29})$ with the respective .25/.004 outer curvature bounds. Cauchy on the two test factors, at $|\kappa|<1.22\,10^{-14}$, gives $\|\kappa K\|_{D\to D'}\le\delta<.0025970/.0023020$. Here $D$ in the operator subscript uses the square root of the comparison energy. [Whole wings and outer curvature](2026-12-10-e68bc6c3-R634-the-energy-of-the-two-positive-body-forces.md)

For a unit high height write the solution $u_i=H+v_i$ with $H$ the trial tent and $i=0,\kappa$. Dirichlet orthogonality gives $\|v_0\|_D^2\le(U_0-L_0)/c_0,\ c_0=.999978$; the perturbed equation gives
$$
 \|v_\kappa\|_D\le\|v_0\|_D+
   { \delta\|v_0\|_D+|\kappa|\|K(H,\cdot)\|_{D'}\over c_0-\delta}.
$$
The exact difference of the two boundary actions on $h,g$ is $\kappa K(u_\kappa(h),u_0(g))$. Expanding with the tents on both sides, keep the three terms containing a tent and $\delta\|v_\kappa\|_D\|v_0\|_D$. The bounds below give complete changes $<.0089570/.0034268$. They control the antisymmetric part as well.

**Translated weak forms.** For an input or output band $|j|\ge J$, use $H_n=(1-tD_n^{2/3}/a)_+$, with $a=L$ for unrestricted data and $a=.60$ for $J\ge355$. For unit $H^{1/3}$ datum the $L^2$ prices of the height, $t$-derivative and $\sqrt{k}$ times the angle derivative are
$$
 h_0=\sqrt{a/3}D_{3J}^{-2/3},\qquad h_t=1/\sqrt a,\qquad h_x=\sqrt{k_{\max}}a/\sqrt{12}.
$$
Both $H$ in $L^2_tH^{1/2}_x$ and $H_x$ in $L^2_tH^{-1/2}_x$ cost at most $h_b=\sqrt{a/3}D_{3J}^{-1/6}$. In the notation of the incident-pressure estimate the weighted gradient norm of the sheared tent costs
$$
 e_H=\sqrt{(\sqrt{A_+}h_t+\nu\gamma\sqrt{D_+}h_x)^2+D_+h_x^2}.
$$
On zero-height data the corresponding multiplier is $\mathcal Z=(\sqrt{4+\nu^2\gamma^2}+\nu\gamma)/2+g\sqrt{A_+}Z$, the triangular shear norm plus the ground slope. Thus the symmetric part paired with a zero-height test costs $u_A\mathcal Z e_H+V_+Zh_0$. Pair two tents by $u_Ae_H e_G+V_+h_0g_0$.

For the first-order term retain its direction. With $b_0=400j_+,\ b_1=1.001\,10^8,\ b'_1=2b_1/(h/j_+-s)$, the three additional bounds before multiplication by $|\kappa|$ are
$$
\begin{split}
 K(H,z)&:\ b_0(h_t+\nu h_x)Z+b_1h_xZ_b/\sqrt{k_{\min}},\\
 K(z,G)&:\ b_0(t_u+\nu x_u)g_0+b_1g_xZ_b/\sqrt{k_{\min}}+b'_1 Zg_0,\\
 K(H,G)&:\ b_0(h_t+\nu h_x)g_0+\sqrt{b_1(b_1+b'_1)}h_b g_b .
\end{split}
$$
The middle estimate integrates the angular term by parts. For the last one, multiplication by the angular coefficient costs at most $\sqrt{b_1(b_1+b'_1)}$ on $H^{1/2}$ by the $L^2,H^1$ multiplier bounds and interpolation. It therefore acts on the full two nonzero tents. Eliminating the zero-height solution adds the product of its two oriented test bounds divided by the contour coercivity $c$. The transposed estimate interchanges the two roles.

For bands $|j|\le354$ and $|j|\ge24576$, the real off-diagonal gains multiply the corresponding single-line bound by $\sqrt2 e^{-3(24576-354)s}$. Use the adjoint for the reverse arm. This retains derivatives of the angular coefficient and both full polar graphs before projecting the outer row. [Directed numerical calculation](r508_physical_material_integral/r634_dirichlet_to_neumann_bounds_in_curvature_angles.mjs)


From this directory run `node r508_physical_material_integral/r634_dirichlet_to_neumann_bounds_in_curvature_angles.mjs` with no parameters. Here the quoted mixed entries bound operator norms; both real compressions keep all zero-height interior modes. In the formulas the letter $Q$ denoting the projection is distinct from the scalar used to define the transported angle.
