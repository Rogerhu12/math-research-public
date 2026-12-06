# Complete material derivatives of the density transport on the physical negative band

The scalar, time and metric are those of R497 and R513. The additive constant may be any real $|c|\le 2.39490\,10^{-8}$. The southern positive-metric correction in R511 is disjoint from this band. Write $x=3\theta$. All circle maps and angular derivatives below use normalized period $2\pi$. Denote by $f_t$ either physical foot starting at the southern turning circle, and by $Q=-wC/\sqrt W>0$ the angular density, where $S=B_{ss}$, $C=B_{\theta\theta}$ are measured in the conformal orthonormal frame. Set
$$ A=uS/C+Fv_\tau/(CW),\qquad I_t(x)=\int_{t_S}^t A(s,f_s(x))\,ds. $$
The off-shell density identity of R505 gives $Q(t,f_t)f_{t,x}=Q_S(x)\exp I_t$. The same identity holds at the two simple roots by continuity. R505 bounds every terminal suffix by $[-.385036,.015657]$, and consequently every initial prefix lies in $[-.400693,.400693]$. Write $q_S=\langle Q_S\rangle$, $d\phi/dx=Q_S/q_S$.

## Continuous angular bounds

The independent outward calculation gives
$$
 \int \sup_x |A_x|/Q < .917590,\quad
 \int \sup_x |A_{xx}|/Q^2 <24.97461,\quad
 \sup |(\log Q)_x|/Q <12.66904.
$$
Here each supremum applies to the full quotient. There are 2950 scalar/bubble time intervals and 256 closed angular cells in every interval, including both turning circles. The data are the exact degree-seven/nine twice-integrated field at commit R497. The scalar kernel checks its two independent input hashes, obtains the exact dyadic Hermite acceleration and its two balanced primitives using interval arithmetic, and adds both central bubble primitives. The metric window source uses the R505 radius/slope allowance on the true cut-to-cut clock. The azimuth $y$ is the real Möbius angle, $dy/dx=J=(1+a^2+2a\cos y)/(1-a^2)$, $a$ the dyadic .43. Every one of the 97 Fourier coefficients is integrated over the entire angular cell by the directed trigonometric table and its derivative Lipschitz radius. Derivatives through fourth order use $(J\partial_y)^n$. Reflection fills the complementary semicircle.

R497 gives $|F_0|<1.885\,10^{-9}$ and R506 gives $|K|<2.4765$. Thus $F=F_0-2Kc$ obeys $|F|<1.21\,10^{-7}$. The exact angular degree of $F_0$ is at most 196 in $y$. Bernstein's real trigonometric inequality, $|J|<2.51$ and $|J J_y|<2.7$ give $|F_x|<9.29\,10^{-7}$ and $|F_{xx}|<.000459$ for every $c$ in this range. The numerical checker propagates all derivatives through $A C=uS+Fv_\tau/W$ and intersects strict $W,C$ denominators with R505. The true cut positions lie strictly inside the first and last included intervals. All integrands used for upper estimates are nonnegative.

For clarity the angular Bernstein estimate follows here directly from finite Fourier interpolation. Put $t_j=(2j+1)\pi/(2n)$ for $0\le j<2n$. For every trigonometric polynomial of degree $n$,
$ T'(x)=\sum_{j=0}^{2n-1} \frac{(-1)^j T(x+t_j)}{4n\sin^2(t_j/2)}.$
Indeed the discrete Fourier weights on modes $-n+1,\ldots,n$ are $(2n)^{-1}\sum ik e^{-ikt_j}$. Differentiating the finite geometric sum at $t_j$ gives the displayed real weights; the omitted mode $-n$ follows from $e^{-int_j}=-e^{int_j}$. Substitution $T=\sin(nt)$ at $x=0$ gives the sum of absolute weights exactly $n$. Apply this identity twice to obtain both real derivative bounds used above.

## Transfer in the actual curvature angle

Let $Y_t=\partial_\phi f_t=q_S e^{I_t}/Q(t,f_t)$ and $L_t=\partial_\phi\log Y_t$. Then
$$
 L_t=-(\log Q_t)_x(f_t)Y_t+\int_{t_S}^t A_x(s,f_s)Y_s\,ds.
$$
In particular there is no southern density derivative in this formula. At the northern endpoint
$$
 (L_N)_\phi=-(\log Q_N)_{xx}Y_N^2-(\log Q_N)_xY_N L_N+
 \int_{t_S}^{t_N}\left(A_{xx}Y_s^2+A_xY_s L_s\right)ds.
$$
All constants in these formulas are priced by the attached receipt using the full R515 turning density and the R506 means, widened by the relative factor $1\pm 4\,10^{-8}$ since $W$ changes by $2c$ and $W>.63144$. In the southern curvature angle $0.61469474<Y_N<1.37925206$, $|Y_N'|<2.315575$ and $|Y_N''|<121.91820$. The northern change $x(\phi_N)$ has first derivative in $(.82492009,1.23987316)$ and absolute second and third derivatives below $.333745$ and $.637368$. For an odd northern label $H_N$ with $H_N(f_N(x))=H_S(x)+\mathrm{const}$, define $h_S(\phi)=H_S(x(\phi))$. Then
$$
 h_S'=H_N'Y_N,\quad h_S''=H_N''Y_N^2+H_N'Y_N L_N,\quad
 h_S'''=H_N'''Y_N^3+3H_N''Y_N^2 L_N+H_N'Y_N(L_N^2+(L_N)_\phi).
$$
The northern curvature-coordinate formulas use $dx/d\phi_N=q_N/Q_N$ directly. To recover the southern original material coordinate compose with $\Phi_S(x)$, whose first three derivatives are $Q_S/q_S,Q_{S,x}/q_S,Q_{S,xx}/q_S$ using R515. Scaling a normalized label $h(x)$ to its physical angular version $h(3\theta)/3$ leaves its first-derivative bound unchanged and multiplies its second and third derivative bounds by 3 and 9.

The estimates hold for the actual two feet and the specified closed parameter interval. The label transfer uses whichever true northern label and derivative bounds are independently available. It does not infer an analytic conjugacy from a numerical near-conjugacy.

The [field integral](2026-12-07-e68bc6c3-amplitude-negative-band-density-jets.py), [metric windows](2026-12-07-e68bc6c3-amplitude-density-gradient-metric.mjs), [transfer arithmetic](2026-12-07-e68bc6c3-amplitude-negative-band-density-transfer.mjs) and [short receipt](2026-12-07-e68bc6c3-amplitude-negative-band-density-jets-receipt.json) are available with this note. Reuse the scalar input and `r508_physical_material_integral` generator recorded in [R515](2026-12-07-e68bc6c3-R515-physical-turning-density-derivatives-receipt.json). Run the metric-window source on `meta.json` and pass the resulting temporary JSON with the scalar input directory to the Python observer.
