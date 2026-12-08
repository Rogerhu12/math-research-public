# Continuous radial loss in midpoint and jump coordinates

On every cell of the R580 meridian grid write the degree-six finite part as
\[
v(t)=a_0+(2t-1)a_1+\sum_{k=2}^6\frac{P_k(2t-1)-P_{k-2}(2t-1)}{2k-1}a_k,\qquad
a_0=(v_L+v_R)/2,\quad a_1=(v_R-v_L)/2 .
\]
Here \(t\in[0,1]\) and each control contains all 355 angular coefficients. Only the jump differentiates to a nonzero endpoint contribution. This prevents a constant trace from paying a radial-gradient error twice.

For each of the four material multipliers take a cubic in \(x=2t-1\), determined by its dyadic coefficient arrays. The samples at \(x=-1,-1/2,1/2,1\) select these arrays. On each common certified time cell write \(x=A+Bz\) and collect the four exact powers of the reference cubic in \(z\). The difference from the stored time cubic has its uniform Wiener norm bounded by its four Bernstein controls, plus the bank error and the true locked-state change. The endpoint samples are used only for choosing the polynomial. Its error enclosure uses the complete common refinement.

In the [complement calculation](2026-12-08-e68bc6c3-R581-omitted-radial-schur-form.md) retain each power \(x^i\), \(0\le i\le3\). For each radial shape \(b\), the four quantities needed are the exact distances to degree at most five of \(x^ib'\), \(x^ib\), and their two primitives. Their squared values are obtained by rational shifted-Legendre projection. The remaining nonpolynomial errors obey the same Poincaré inequality and the same true coefficient bounds as in that calculation. Its weighted Cauchy inequality consequently gives a diagonal cost \(g_k(j)\) on the new coordinates. On the original endpoint block the actual cost is
\[
\tfrac14\begin{pmatrix}g_0+g_1&g_0-g_1\\g_0-g_1&g_0+g_1\end{pmatrix};
\]
this is the exact change of basis for one Fourier index. All radial harmonics above degree six and the genuine physical angular multipliers remain covered. In the continuous lower bound multiply these costs by \(1+1/8\) to include the two inhomogeneous sources.

Run 47959532843 evaluated every one of the 4,119 cells in four parts. The accepted index intervals were [0,1029), [1029,2059), [2059,3089), [3089,4119). The checker identifies their binary tapes by SHA-256 before the scalar field elimination. At the example cell [6.417013508617424,6.417064468266082] the old left and right bounds at \(j=354\) were each about \(2.02\,10^{-6}\). The new bound on the common endpoint value is below \(1.87\,10^{-8}\) and the price on the half jump is below \(5.85\,10^{-6}\). This cell illustrates the change of coordinates. The four complete tapes supply the actual global bounds.

[Radial source](r508_physical_material_integral/material_terminal_midpoint_complement.py) · [Complete field and borders](2026-12-08-e68bc6c3-R581-continuous-material-dilation.md)
