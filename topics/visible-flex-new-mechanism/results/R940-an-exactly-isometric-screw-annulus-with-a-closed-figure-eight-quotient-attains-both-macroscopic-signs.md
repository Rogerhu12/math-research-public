# An exactly isometric screw annulus with closed transverse loops and two macroscopic witnesses

A continuous family on \([-.35,.35]\times(\mathbb R/4\pi\mathbb Z)\) realizes exactly one positive metric and both signs of macroscopic registered displacement. Its screw translation between the two complete boundary curves grows from 0 to .875. The initial image has diameter in \((6.9590079302,6.9596856658)\). At the terminal pitch the image has diameter below 6.701693861. Four real initial–terminal material pairs prove a proper-rigid displacement above 2.3871789673; a separate six prove an improper-rigid displacement above 2.1428106946. Each exceeds .30 of the initial annulus diameter. The unmarked Hausdorff displacement exceeds .128657035.

These claims concern the actual **annulus**. It is embedded for a positive range of pitches by the explicit initial separation and compact openness. The full parameter range is an exact family of regular immersions. The finite whole-family rolling-radius values below are samples. A certified tube over the entire finite motion and two moving disk fillings are both open.

## Exact period closure under arbitrary pitch in a finite interval

Let \(w\) have period \(4\pi\). Set \(R_0=12/5,\ A=1,\ b=8/5,\ p=7/20,\ L=7/20\) and
\[
 r_0(w)=R_0+\sin w,\quad E=r_0^2,\quad
 K=\cos^2 w+b^2\sin^2(w/2),\quad l=p\cos(w/2).
\]
Here \(K\) denotes a positive metric coefficient. For \(0\le h\le5/4\) choose
\[
 \omega(h)^2=\max_{w\bmod 2\pi}
 \frac{r_0^2(r_0')^2}{(E-h^2)K},\qquad
 r_h=\frac{\sqrt{E-h^2}}{\omega}.
\]
The unique maximizer \(w_*\) in one period is nondegenerate. At \(h=0\) it is zero. At the terminal pitch the certified frequency lies in \((1.2072553228006,1.2072553228013)\). Define
\[
 \zeta_h'=\operatorname{sgn}\sin((w-w_*)/2)
       \sqrt{\frac{E}{E-h^2}\left(K-(r_h')^2\right)},\qquad
 U_h'=l-h\zeta_h'/E,\qquad \zeta_h(0)=U_h(0)=0 .
\]
The smooth nonnegative radicand has precisely a nondegenerate double zero at each \(w_*+2\pi j\). The prescribed sign makes the root smooth through each zero, jointly with the pitch. Both derivatives change sign under \(w\mapsto w+2\pi\), so both signed integrals over \(4\pi\) are exactly zero.

The true world map is
\[
 X_h(s,w)=\left(r_h\cos[\omega(s+U_h)],\
 r_h\sin[\omega(s+U_h)],\ \zeta_h+h(s+U_h)\right).
\]
In cylindrical coordinates its squared differential is
\[
             E(w)(ds+l(w)\,dw)^2+K(w)\,dw^2
\]
for every \(h\) and \(s\). Thus the first form and all the transverse period conditions hold on the actual world, including both closed mouths. The determinant \(E K\) is strictly positive.

## Why the root branch is global

Use \(x=-\tan(w/2)\) and \(q=16h^2/25\). Put
\[
 B=1+x^2,\quad P=12B-10x,\quad Z=1-x^2,\quad M=25Z^2+64x^2B .
\]
The maximized rational function is \(N/D\) with \(N=400P^2Z^2\) and \(D=(16P^2-625qB^2)M>0\). On \(x<0\) one has \(r_0\ge R_0\), and the ratio to its value at zero is at most one. For \(x\ge2/5\) the same ratio is largest at the largest pitch, since \(r_0\le R_0\). At \(q=1\), the polynomial \(N(0)D(x)-D(0)N(x)\), cleared of denominators after \(x=2/5+u\), has nine strictly positive integer coefficients.

On \([0,2/5]\times[0,1]\), set \(S=N_xD-ND_x\). The signed numerator \(2SD_x-S_xD\) for strict concavity has degree at most 22 in \(x\) and 2 in \(q\). On each of 64 equal rational rectangles the substitution \(x=(a+bu)/(1+u), q=(c+dv)/(1+v)\) gives only strictly positive coefficients after clearing positive denominators. The code checks their integer signs. For \(h>0\) the derivative at \(x=0\) is positive and the value at \(2/5\) is smaller than at zero. At \(h=0\) the derivative is zero there with negative second derivative. This proves the claimed unique smoothly varying maximum and validates the square-root branch.

## The crossing and the finite macroscopic certificates

Initially \(\omega=1,\ U_0=2p\sin(w/2),\ \zeta_0=2b(1-\cos(w/2))\). The meridional quotient \((r_0,\zeta_0)\) is a regular figure-eight. Its sole double point is \(w=\pi,3\pi\): equality of the cosines forces either the same argument or \(w_2=4\pi-w_1\), and equality of the radii then requires \(\sin w_1=0\). The corresponding physical angles differ by \(4p=1.4\), while the entire axial angle interval has length \(2L=.7\). All angles fit in an interval of width 2.1. Thus the two lifted crossing arcs are disjoint, and the actual initial compact annulus is embedded. Smoothness gives a positive interval of embedded motions. The quotient curve's zero weighted period is consistent with this physical separation.

The directed endpoint enclosure uses 147,456 intervals in \(w\). At the final pitch a rational bisection of the exact integer derivative numerator encloses the root. The integrands of both primitives are integrated by interval rectangle sums, including both possible signs on any interval meeting the double root. At time zero the formulas above are explicit. The initial image lies in a ball about \((2.49,0,3.2)\) of doubled radius below 6.959685666; the maximum over \(s\) in each \(w\) interval uses \(|s+U_0|\le L+|U_0|\). The two actual feet at \((L,\pi/3),(-L,7\pi/3)\) have distance above 6.9590079302. The terminal enclosure uses a ball about \((-.055,-.6,2.431)\), 576 periodic angular samples, 49 axial nodes, and the complete true material derivative bounds \(|X_s|\le3.4,\ |X_w|\le\sqrt{1+b^2+(3.4p)^2}\). The resulting diameter decrease gives the stated Hausdorff lower bound by the triangle inequality.

The two lists of positive integer weights are in the source and data. They refer to the three stations \(-L,0,L\) at \(w=4\pi j/72\) and normalize to total weight one. For each sign, centering prices the optimum translation exactly. The centered squared error is the sum of the two centered second moments minus twice the maximum unit-quaternion correlation. The interval \(4\times4\) positive-pivot check tests the full quaternion sphere, with one preset reflection for the negative sign. No sampling of the unknown rigid pose enters the lower bounds.

The same actual family gives positive sampled rolling radii .8130 or larger on the tested grid, evaluated from each foot's normal and each other true foot. These do not enclose all directions, near-diagonal pairs, pitches or both future disks. Any future completion retaining these material feet and initial diameter below \(2.1428106946/.30\) can inherit the two marked bounds. The unmarked diameter bound for a completion also requires control of its terminal caps.

[Explicit motion, global integer maximum certificate and directed geometry](../scripts/r940_construct_an_exactly_isometric_screw_annulus_whose_closed_figure_eight_quotient_has_lifted_crossings.js) · [Signed material lists, enclosures and separate sampled two-foot prices](../computations/20261212-certified-screw-annulus-closed-transverse-loop-and-two-macroscopic-witnesses.json).
