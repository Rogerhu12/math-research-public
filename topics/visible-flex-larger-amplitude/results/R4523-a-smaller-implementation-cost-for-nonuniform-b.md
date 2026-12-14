# R4523. A smaller implementation cost for the nonuniform B fields

Keep R4083's original reference surface, its initial metric and its finite list of simultaneous choices. Fix the realizations of R3979, R4123, R4159 and R4171 afresh within that prescription. The same strict whole-motion comparisons, R4151 path, endpoint and geometric conclusions hold. In these four tests the $.000120$ implementation allowance can be replaced by $.000005$ ppb. In particular the actual whole-motion price $M$ of this choice for R4171 satisfies
$$
 .4013387<M<.404159.
$$
The sharpened test applies also to later replacements on the direct arc of R3719 with the following bounds. This changes no preassigned initial surface. The improved lower bound concerns the realizations specified here.

Let $\epsilon=10^{-9}$. Use the same compact supports, cutoffs, witnesses and price tests as in R3979, with corrected linear upper bounds below $.5$ and above $.391$ and with
$$
 |h|<.064,\quad |\nabla h|<28,\quad |\nabla^2h|<80000,
 \qquad |V|<.0076,\quad |DV|<.85 .
$$
The first two derivatives of height are intrinsic to the initial metric, and the velocity bounds are in the material chart. These bounds follow from the controls and compact increments in the four stated results.

As in R3979 take the R3518 extension of $h/2$ and double the output. Its Hessian bound is $92000$ and its surface value error at most $4\cdot10^{-7}$. In R3518 the projected vector before doubling has norm at most $14\sqrt{1+10^{-9}}$ by the intrinsic length estimate. The gradient of the doubled extension on the carrier is thus bounded by
$$
 28\sqrt{1+10^{-9}}+2\sqrt{8\cdot46000\cdot2\cdot10^{-7}}<29.
$$
Use the smoothing and finite time selection of R3474, with value error below $4.1\cdot10^{-7}$ on the carrier and gradient below $30$ throughout the $4.01\epsilon$ tube. Indeed $92000(4.01\epsilon)<.001$ and the data for the finitely many fields vary continuously there. Choose all designated interior witnesses with full weight and the two R4151 endpoint realizations with the same zero collars. The R4151 interpolation preserves these bounds. Retain R3979's reach estimate unchanged.

On the normal labels $Y+pN$ use $p=\epsilon H(Y+pN)$ with the resulting height $H$. The implicit equation gives $|p|<.065\epsilon$. For any initial unit direction $w$ one has $|dY|<1.000001,\ |dN|<3.1$ by R3719, hence
$$
 |dp|\le\frac{30\epsilon(1.000001+.065\epsilon\cdot3.1)}{1-30\epsilon}<31\epsilon .
$$
Thus the total absolute price error in the normal numerator relative to the linear approximation is below
$$
 6.2(4.1\cdot10^{-7}+30\cdot.065\epsilon)
       +\epsilon\big(31^2+(.065\cdot3.1)^2\big)<.0000036 .
$$
Choose the smooth transverse labels to cost less than $.0000001$ more by the same uniform approximation as in R4151. Its mixed derivative requirements on the path can be satisfied simultaneously.

For $T=I+\epsilon V$ put $D=(T^*g_B)[w,w]$. By R3494 with the initial stretch $.22$, $|D-1|<225\epsilon$ and
$$
 |D-1-\epsilon(\mathcal L_Vg_B)[w,w]|
 \le\epsilon^2
 \frac{3000b^2(1+\epsilon a)^2+30b(2a+\epsilon a^2)+6.25a^2}{.22^2}
 <110\epsilon^2
$$
where $b=.0076,\ a=.85$. This is Taylor's formula using the Lipschitz bound on $Dg_B$. Outside the chart support $D=1$. For the denominator use also that the price in the linear test is below $.5$. The total error after division is then below
$$
 \frac{.0000036+.0000001+110\epsilon+.5(225\epsilon)}{1-225\epsilon}
 <.000005.
$$
Taking suprema after the inverse change of material variables now gives the stated replacement on the whole active interval, including both sides of each witness test. The entrance and exit collars use the unchanged convex linear argument of R3522. Apply this to R4171 with its reported lower test above $.4013467$, retained upper bounds below $.404151$, and separate extra charge $.000003$ on either side. This sharpens the same four comparisons without adding a level.
