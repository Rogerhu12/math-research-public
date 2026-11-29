# R814. A thick two-cap metric with two exact bending modes and a nonzero second-order relative tilt

We use the complete two-cap material of the adjacent topic, with $a=.075$, $b=.22$, outer rigid cap fixed in its world frame, and inner rigid handle allowed its own position and orientation. The reference is the rotational graph $X=(r\cos\varphi,r\sin\varphi,Z(r))$, $Z'=W>0$ on the open annulus, with the unchanged true dyadic collars and the original rigid pieces. The material metric on the annulus is $g=(1+W^2)dr^2+r^2d\varphi^2$. All perturbations of $W$ below are chosen **once in constructing one reference**. In its subsequent material rotation all phases use this one $g$.

**Result.** There is a choice of the central profile, arbitrarily close in value and integrated coefficient transfer to the original R759 strict solution, with the following simultaneous properties.

1. Both real modes $j=2,3$ are exact matched infinitesimal bending fields of the full two-cap assembly in its original inner-cut normalization.
2. The physical second-order relative tilt of the inner handle for the standard nonzero mixed mode is nonzero.
3. The cap-to-cap determinants in modes $4,5,6$ are all nonzero. The forced second-order position and its common material jets therefore extend through both original infinite collars, with a rigid second-order position on each cap. This gives a genuine bending through second order of the same closed surface, with a moving relative cap orientation.
4. The horizontal reference retains the original thick geometric bounds, including $D<1$, $\operatorname{reach}\ge .03$, and an open grip of diameter at least $.201$. For sufficiently small nonzero bending parameter there is a physical closed $C^2$ trial with nonzero relative tilt and a uniform cubic Gram remainder. The proof supplies no macroscopic finite angle or exact nonlinear embedding.

The finite modifications here address the actual signed **tilt** functional. Merely splitting high linear eigenvalues, or proving a nonzero common vertical translation, would not give it.

## Input and a short Euler interval in one original plateau

Use the adjacent [R745 reference and global geometry](../../visible-flex-new-mechanism/results/R745-three-broad-shoulders-two-positive-valleys-and-actual-kernel-matching.md), [R759 strict two-valley root](../../visible-flex-new-mechanism/notes/2026-11-28-r759-original-thick-two-valley-strict-double-kernel.md), [R776 forced cap regularity](../../visible-flex-new-mechanism/results/R776-the-forced-first-harmonic-and-second-order-true-cap.md), [R780 physical Wronskians](../../visible-flex-new-mechanism/results/R780-physical-wronskians-and-the-real-two-kernel-second-order-shape.md), and [the R780 natural bounds reported in R793](../../visible-flex-new-mechanism/results/R793-correlated-sixth-mode-and-the-two-real-axial-quadratics.md). At the selected original root the two signed matching equations have invertible Jacobian in the two valley variables (the preconditioned strict contraction of the R759 root). Use the same actual regular lines at the two cuts, including their true relative multipliers when extended into global solutions. The original strict intervals for $\Delta_4,\Delta_5$ lie in $(2.90\cdot10^6,3.89\cdot10^6)$ and $(1.78\cdot10^7,4.69\cdot10^7)$ respectively; no sign is required of the original $\Delta_6$ or total tilt.

Use $x=\log r$, $\ell=(\log W)_x$. Each source mode satisfies
$$
 (W f_r)'=\frac{j^2 W'}r f,\qquad
 f_{xx}+(\ell-1)f_x-j^2\ell f=0.                                   \tag{1}
$$
Choose an open subinterval of the actual constant-height plateau at $r=.145$ (or $.188$), disjoint from the outside true collars. The plateau value of $W$ is the same for all nearby valley parameters. At the original double root $f_2(r)$ on this plateau is a nonzero affine function. It cannot satisfy $r f'_2=2f_2$ on an interval. Choose a point where both $f_2$ and $r f'_2-2f_2$ are nonzero.

Replace the constant profile by $W=C r$ on a small neighborhood of that point, with a smooth interpolation back to the plateau on both sides. For specificity multiply the old $W$ by $\exp((x-x_*)\chi((x-x_*)/\delta))$ where $\chi=1$ near zero, has support in $(-1,1)$, and $|\chi+z\chi'|<5$. Such smooth cutoffs follow by smoothing a piecewise linear cutoff with a constant central plateau. The new values converge uniformly to the old values, and the changes of the ODE coefficients in (1) have $L^1(dx)$ norm tending to zero. The two valley derivatives of the shooting maps also converge, by the finite-interval variation-of-constants formula, since the modified patch is independent of those variables. The unchanged infinite tails still provide exactly the original cap data. The implicit-function theorem (or stability of the same local inverse in these finite parameters) restores both true roots by nearby valley parameters. It preserves the two already-separated higher determinants. In the Euler subinterval the new globally normalized solutions therefore have the form
$$
 f=f_2=Ae^{2x}+Be^{-2x},\qquad g=f_3=Ce^{3x}+De^{-3x}.              \tag{2}
$$
Here and below the letters in (2) denote amplitudes, distinct from the slope constant in $W=C_0r$. For a small enough insertion $B\ne0$ by the choice of the original point and convergence of the real central states. At least one of $C,D$ is nonzero by uniqueness.

The short insertion keeps the global geometric inequalities: at $r>.14$ and $W<.677$ (choose the insertion sufficiently short using the original strict margin), its slope $|W_r|<5(.677)/.14<24.2$. Thus the new $|A_r|$ for $A=W/\sqrt{1+W^2}$ is below the old $31.12$ budget there. Values of $A/r$ retain their original global bound $7.47$ there by a wide margin. Elsewhere the original valley interpolation has the old global derivative bound for all nearby positive valleys. $0<W<.677$ remains true and the exact collars and the two rigid caps stay unchanged in their own frames. The reference inner height follows its true integral of $W$ from the fixed outer cap. These are exactly the bounds used for the whole-body offset separations, grip diameter and total diameter in R745, which therefore hold for this new horizontal reference as well.

## Variations which leave both complete endpoint states unchanged to first order

Choose $h\in C^\infty_c$ in the interior of the Euler interval and vary $W$ to $W e^{t h}$. Start each normalized mode from its unchanged left cap. At $t=0$ equation (1) gives
$$
 (D_x^2-j^2)\dot f_j=h'(j^2 f_j-f_{j,x}).                           \tag{3}
$$
Both components of its entrance state are zero. The two independent terminal-state functionals are integrals of the right hand side against $e^{jx}$ and $e^{-jx}$. For each component of (2) they involve $\int h'$, $\int e^{2jx}h'$ or $\int e^{-2jx}h'$. Therefore the four actual moment conditions
$$
 \int e^{4x}h=\int e^{-4x}h=\int e^{6x}h=\int e^{-6x}h=0           \tag{4}
$$
give $\dot f=\dot f_x=\dot g=\dot g_x=0$ also at the exit. Both variations vanish everywhere outside the chosen patch by the unchanged ODE. In particular both world-normalized rays and their actual outer multipliers are stationary to first order. Along any one such direction the two valley parameters that restore the exact double root have derivative zero by the invertible original Jacobian. The following derivative consequently is the derivative on the actual manifold of double-root materials.

## Derivative of the complete two-cap tilt

The actual signed second-order tilt is a fixed choice of sign times the true full integral
$$
 I=\frac12\int_a^b\frac{r f_r g_r-9 f_r g-4 f g_r+12fg/r}{W r^2}\,dr .    \tag{5}
$$
This is R780's physical first harmonic: the two cap orientations are subtracted, both cap-end $K$ terms vanish, and the outer half must use the same actual global ray amplitudes as the inner half. The overall sign does not affect nonvanishing. Since the profiles and both rays have zero variation off our patch, there are no uncontrolled exterior or normalization terms in $\dot I$. On the patch the integrand in (5) times $dr$ is
$$
 \frac1{2C_0}e^{-3x}\mathcal B(f,g)\,dx,\qquad
 \mathcal B(f,g)=f_xg_x-9f_xg-4fg_x+12fg .
$$
For a pair of powers denote $B(p,q)=pq-9p-4q+12$ and $z=p+q-3$. After using (3) and (4), its contribution to $2C_0\dot I$ is
$$
 D(p,q)\int e^{zx}h\,dx,\qquad
 D(p,q)=-B(p,q)-z\left[
 \frac{(4-p)B(3-q,q)}{(3-q)^2-4}
 +\frac{(9-q)B(p,3-p)}{(3-p)^2-9}\right].                         \tag{6}
$$
Indeed the explicit $1/W$ factor gives $-B(p,q)$. For the $\dot f$ term integrate its derivative once by parts, yielding $B(3-q,q)\int e^{(q-3)x}\dot f$. Integrate (3) twice by parts against that exponential. Both endpoint terms vanish by (4) and its entrance and exit interpretation. The remaining integral of $h'$ equals $-z\int e^{zx}h$. Interchanging the two slots with the corresponding coefficients gives the other summand in (6). None of its four possible denominators vanishes.

| $p$ | $q$ | $z$ | $D(p,q)$ |
|---:|---:|---:|---:|
| $2$ | $3$ | $2$ | $0$ |
| $2$ | $-3$ | $-4$ | $36$ |
| $-2$ | $3$ | $-2$ | $-12$ |
| $-2$ | $-3$ | $-8$ | $-120$ |

The $z=-4$ term is killed by (4). The remaining density on the space (4) is
$$
 -12BC e^{-2x}-120BD e^{-8x}.                                       \tag{7}
$$
It cannot be the zero functional because $B\ne0$, $(C,D)\ne(0,0)$, and the distinct exponential functions with exponents $-2,-8,4,-4,6,-6$ are linearly independent on every open subinterval. More constructively choose $h=\prod_{\lambda=\pm4,\pm6}(D_x+\lambda)\phi$ for a smooth nonnegative bump $\phi$ in that subinterval. This always obeys (4). After integration by parts its pairing with (7) is a nonzero linear combination of the same two different exponentials tested against $\phi$. A sufficiently small support away from a zero gives a nonzero integral. This construction can use only part of the Euler patch, leaving another open part untouched.

If the current signed tilt already differs from zero, retain it. Otherwise choose a sufficiently small nonzero $t$ in this direction and restore both exact spectral roots by the two valley variables. Formula (7) gives a strictly nonzero tilt at the resulting fixed profile. The full integral depends continuously and differentiably on these central controls: both true tails are unchanged in their own normalizations, their finite contributions are scaled by the ordinary differentiable global shooting multipliers, and the intervening compact integral obeys ordinary ODE parameter dependence. No inference about the sign of the original unresolved R759 tilt interval is used.

## The sixth harmonic and the physical second-order field

The two originally open fourth and fifth gaps survive all sufficiently small choices. If the sixth is already nonzero, retain the new metric. If it is zero, let its nonzero resonant global solution on the untouched Euler subinterval be $F=A_6 e^{6x}+B_6e^{-6x}$. The derivative of the sixth matching determinant is, up to a nonzero normalization constant,
$$
 \int F h'(36 F-F_x)\,dx .                                           \tag{8}
$$
This follows from the Wronskian of (3) with the homogeneous $F$ at resonance; $W/r=C_0$ makes its conversion to the physical current in this patch a constant nonzero multiplier. After integrating by parts the density in (8) is a nonzero combination of $e^{12x}$ and $e^{-12x}$. Specifically the derivative before its overall minus sign is $12(36-6)A_6^2e^{12x}-12(36+6)B_6^2e^{-12x}$. The cross term is constant. This density is independent of the four constraints (4), so another compact perturbation preserving both low states to first order opens $\Delta_6$ after the exact two-valley correction. It can be taken arbitrarily small to retain the already nonzero total tilt, fourth and fifth gaps, and the strict geometric margins. All of these conditions now hold in one and the same actual material, including its infinite original ends.

For that material, take the real mixed $j=2,3$ displacement $U$ in the two phases used in (5). Its exact first-order traces die in both original flat caps. Angular multiplication produces only the zero, first, fourth, fifth and sixth harmonics at quadratic order. The regular R776 cap particular solutions on each half remain available because no modification touched either infinite collar. For $j=4,5,6$ the two regular lines are transverse, so variation of constants joins the two particular solutions uniquely through the entire central interval. Equivalently use R780's physical formula $(L_-U_+-L_+U_-)/\Delta_j$. In the first harmonic the true cap motions admit the relative tilt from (5) and its independently integrated horizontal translation; the axisymmetric mean admits the true relative vertical translation. No fixed-height or parallel-inner-cap condition is imposed. The resulting continuous position $V$ and its full compatible jets extend onto the true rigid pieces by R776/R780's cap reconstruction. The outer cap can be fixed in space by choosing the global Euclidean frame. Hence on this closed material
$$
 2\,\mathrm{sym}(dX\cdot dU)=0,\qquad
 2\,\mathrm{sym}(dX\cdot dV)+dU\cdot dU=0 .
$$
There is an actual finite expression $X+\epsilon U+\epsilon^2 V$. Its Gram difference from $g$ equals $2\epsilon^3\mathrm{sym}(dU\cdot dV)+\epsilon^4 dV\cdot dV$. On the rigid inner cap replace its infinitesimal second-order pose by the corresponding exact Euclidean pose with rotation $\exp(\epsilon^2 S)$ and the designated translation. The position difference is $O(\epsilon^4)$ in $C^2$ and can be extended across a fixed smooth cuff collar by applying the same ambient affine correction to the reference position with a smooth radial cutoff equal to one beside the true interface. This makes the cap exactly rigid and preserves the uniform cubic estimate. The actual relative tilt is nonzero of order $\epsilon^2$, and original strict normalized reach and diameter margins persist for sufficiently small parameters. For the reach persistence one can, for example, apply the signed-offset comparison of R807 to the original embedded reference with $\rho$ strictly between $.03D$ and its reach, using additionally a curvature bound with a strict $\rho$ margin. R745's $D<1$ and reach lower bound $.03$ supply the needed open margin. The same estimate holds uniformly for the compact angular conjugacy orbit near its common horizontal reference.

In the finite orbit use on the annulus $R_\alpha F_\epsilon(r,\varphi-\alpha)$. The outer cap stays fixed in its outer frame. If $E_\epsilon$ is the actual inner cap rigid installation in that frame, the inner cap world motion about its own circular rim is $G_\alpha=R_\alpha E_\epsilon R_{-\alpha}E_\epsilon^{-1}$ (in frames centered on the appropriate original axis). Applying $G_\alpha^{-1}$ to the whole configuration puts the actual inner open grip back in its fixed world frame. The cap metric is rigid and all annular phases act by the same intrinsic rotation on the same fixed $g$. No valley parameter varies with $\alpha$.

The proof selects genuine nonempty open sets of central bump and shooting parameters; it supplies neither a certified numerical value for them nor a lower bound on the attainable finite angle. In particular a uniform cubic bound at small amplitude does not show convergence under refinement at a fixed macroscopic amplitude. The remaining nonlinear problem is to obtain a single finite tilted annulus with all three actual metric rows, both cap poses, the required whole-image held displacement and the full normal tube simultaneously. A formal continuation which spends a fresh metric at each material-rotation phase does not address it.
