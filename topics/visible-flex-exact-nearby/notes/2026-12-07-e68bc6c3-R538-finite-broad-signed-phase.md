# Finite signed-phase bounds on the two R536 candidates and their entire shooting interval

In the notation of R536 let
$$
 v_x=v_b+q_m+x d a_m,\qquad w_x=w_b e^{xd},\qquad |x|\le 10^{-6},\quad m=3,7 .
$$
Here $x$ is the physical broad-shell amplitude, $q_m$ is the certified scalar quintic, and $a_m$ is the stated angular polynomial. Use the specified smooth unit convolution of the three-step density. Let $b_*$ denote the original R515 signed finite-part mean at $v_b+c_*$ and the actual R517 metric. Its positive-cap control is absent on the whole negative band. Then
$$
  |b(v_x,g_x)-b_*|<13646 .
$$
At the actual irrational-rotation points of R536 the bounds improve to $5249$ for $m=3$ and $9259$ for $m=7$. The calculation includes the scalar and the metric at their finite values. All turning circles are fixed during the comparison. [Definition of both candidates](../results/R536-two-nonlinear-physically-locked-trials-with-complete-projected-weak-error-bounds.md) · [Complete directed prices](2026-12-07-e68bc6c3-R538-finite-broad-phase-receipt.json)

## The actual quintic with the original metric

First vary the scalar on the segment from $v_b+c_*$ to $v_b+q_m$. Its derivative is $z=q_m-c_*$. R536 bounds its supremum by $9.246\,10^{-11}$, each orthonormal Hessian component by $1.007\,10^{-9}$, and its two first derivatives divided by $w_b$ by $2.048\,10^{-11}$ and $2.437\,10^{-12}$. The angular Bernstein inequality applies on every fixed material circle with degree at most $21$ in the ordinary physical angle. The two root collars are contained in open polynomial pieces. The upper bounds for $|\partial_\tau^j q_m|$, $j=3,4,5$, there are $.000141,1.9381,10081$. [Material quintic germs](2026-12-07-e68bc6c3-R536-quintic-turn-germs.md)

Within inward distance $1.99\,10^{-5}$ of either root, write the differential of the signed integrand in the R537 regularized form
$$
 t^{-5/2}\left(\sum_{j=1}^5 B_j Z_j+t B_6 z_{\tau\tau}\right),
 \qquad (Z_j)=(z,z_\theta,z_{\theta\theta},z_\tau,z_{\tau\theta}).
$$
The coefficient evaluator now encloses the jets at every scalar on this segment, adding the actual quintic derivative ellipsoids by coordinate boxes before evaluating $W,B,Q$ and their two material derivatives. The resulting finite-part prices use the two boundary jets at $t=0$, the integral of $t^{-1/2}|(\sum B_j Z_j)''|$, and the integral of $t^{-1/2}|(B_6 z_{\tau\tau})'|$. There are sixteen closed time cells and 512 closed angle cells on each side. The signed mean changes by less than $1.758\,10^{-6}$ in the south interval and $2.389\,10^{-6}$ in the north interval. The metric root and coordinate are independent of the straight-segment parameter. [Root-collar calculation](r508_physical_material_integral/finite_quintic_phase.py)

Integrate the ordinary scalar differential on the remaining 7594 closed material intervals. Along the whole segment use $W>.6309$, $-C>.3879$, $|B_{ss}|<8.153$, $|M|<1.142$ and $|C|<7.526$ for $C=B_{\theta\theta}, M=B_{s\theta}$. These follow by adding the stated first and second derivative prices to R496. The determinant change and the $K\,\delta W$ term give $|F|<5\,10^{-8}$ there. In particular $|\det B|/W\le |k|/w^2+5\,10^{-8}/W$. With these coefficients, the true scalar differential of the complete material density, including its $W_\theta$ term, integrated over all cells is smaller than $.000137189$. The total effect of the finite scalar change is below $.00014134$. The integrand on the middle annulus uses only the first two derivatives of the scalar itself.

## Finite change of both coefficients and curvature in the broad shell

Write $t=r_N-\tau$, $q=-k$, $t_0=1/65536$, $T=h(a+4\ell+\varepsilon)$, $h=a=1/256$, $\ell=7/32$, $\varepsilon=1/1024$. Off $[t_0,T]$ both new changes $xda_m,xd$ vanish identically. In this interval $q>2t$ and $|q'|<2.275$. Up to distance $.00002$ these follow from the original northern root jet. The rest is covered by 119 closed members of the signed R537 middle grid; they give $q/t>2.00435$ and $|q'|<2.272$. Thus the new positive quantity $\widehat q$ is at least $ct$, where $c=1.952$ at the two R536 endpoints in absolute amplitude and $c=1.933$ throughout the larger shooting interval. It is below $.01$ everywhere in the shell.

In physical material coordinates write the integrand as
$$
 A (q')^2 q^{-5/2}+B q' q^{-3/2}+C_0 q^{-1/2}+D q^{1/2},
 \qquad A=Q/32 .
$$
The choice of sign for $q'$ only changes $B$. For both old and new states $Q<2.20$, $|B|<1$, $|C_0|<5$, $|D|<4$. For example the original physical shell gives $w>1.59065$, $|p|<2.10$, $|v_\theta|<.235$, $|B_{ss}|<.061$, $|M|<.220$, $|C|<1.09$. These bounds retain the complete quintic and finite shell changes. With $w<1.593$, $W>.6309$, $-C>.3879$ they give $|\det B|<.116$, and hence all four coefficient bounds by the displayed R529 material formulas. Using $|d|\le h^2\ell^2$, $|d'|\le h\ell$, $|a_m|<2.319475$, $|a_m'|<.788364$, $|a_m''|<3.131726$ in the exact expressions for $C,W$ gives $|\widehat A-A|<10^{-8}$ on the full parameter rectangle. The program reports the tighter actual difference separately.

Let $t_i=h(a,a+\ell,a+3\ell,a+4\ell)_i$, and $b_i=(1,2,2,1)_i$ denote the magnitudes of the four jumps of the unsmoothed $d''$. The curvature slope changes by $\pm x d'''$. The four jump intervals are disjoint, and their normalized smoothing density $\rho$ satisfies $\int\rho^2\le\|\rho\|_\infty<5.91/(h\varepsilon)$. Thus, for $p>0$,
$$
  \int |d'''|(ct)^{-p}\le J_{p,1}=\sum_i b_i(ct_i)^{-p},\quad
  \int |d'''|^2(ct)^{-p}\le J_{p,2}=\frac{5.91}{h\varepsilon}\sum_i b_i^2(ct_i)^{-p}.
$$
For the bump in the question, the dimensionless peak-to-integral bound $5.91$ already follows by integrating on $[1/3,2/3]$, where the bump is at least $e^{-1/2}$. Write $I_p=\int_{t_0}^T(ct)^{-p}dt$, $L=2.275$ and $E=2L|x|J_{5/2,1}+x^2J_{5/2,2}$. Before the common mean normalization by $3\pi$ the principal difference costs at most
$$
 10^{-8}(L^2 I_{5/2}+E)+\frac{2.20}{32}\left(E+\frac52 L^2|x|I_{7/2}\right).
$$
This is the exact squared-slope difference estimate with both the mixed and quadratic terms; the denominator difference follows from the mean value theorem on $q,\widehat q\ge ct$. The three other terms together cost at most $2(L I_{3/2}+|x|J_{3/2,1})+10I_{1/2}+.8T$. All integrals are ordinary finite ones since the profiles vanish in a neighborhood of the true turning circle. After normalization the two shell prices are $5248.695,9258.575$; for the entire rectangle the price is $13645.000$. Adding the preceding scalar price proves the claims. [Whole middle and compact physical shell calculation](r508_physical_material_integral/finite_quintic_bulk_and_shell.py)
