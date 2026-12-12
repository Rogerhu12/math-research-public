# Exact Codazzi matching between the moving belt and moving positive pole disks

**Proved.** Retain the [complete hyperbolic belt](./R940-a-fixed-wide-hyperbolic-belt-with-reach-including-the-edges-and-an-initial-rolling-ball-budget.md) on any smaller width, or the [extension through zero curvature](./R940-the-entire-moving-hyperbolic-belt-enters-a-nonconstant-positive-curvature-region-and-can-turn-inwards.md) on its given width. In the same sphere put an exact positive cap at each pole. Its two pole curvatures can vary reciprocally through the entire clock. We construct a single metric and second forms satisfying **both Codazzi equations everywhere**, with the prescribed forms on the whole belt and on both caps. There is an explicit projection using just two fixed smooth radial functions, including when the intrinsic metric varies with longitude through the transition. It parametrizes all Codazzi matches at a fixed metric with the given end data. Only one scalar Gauss error remains, supported in the two transition regions.

This is a matching theorem for forms and exact end patches. Existence of choices with zero or sufficiently small remaining error and with all geometric inequalities remains open.

## Genuine positive end data

Use $s=C\phi$ as before. Let $r$ run from the waist to $H$, and let $\rho=H-r$. Use $H=2.3$ for a concrete choice with the strips above (take the short extension sufficiently short). On $\rho\le .18$ use
$$
 dr^2+a^2 ds^2,\quad a=\sin\rho/C .
$$
In the standard spherical position solve
$$
 (\sin x,\cos x\sin y,\cos x\cos y)
       =(\sin\rho\cos\phi,\sin\rho\sin\phi,\cos\rho)
$$
using $|x|,|y|\le.18$. In these nonsingular coordinates, let $\alpha(t)$ be any continuous function in $[1/2,2]$, and put
$$
 Z(x)=\int_0^x\sqrt{1-\alpha^2\sin^2 u}\,du,\qquad
 X^+=(Z(x),\alpha\cos x\sin(y/\alpha),\alpha\cos x\cos(y/\alpha)-\alpha).
$$
This is an embedded smooth cap. Indeed $Z$ is strictly increasing and the angle range is less than one turn. The first form is $dx^2+\cos^2x\,dy^2$ independently of $\alpha$. With normal
$$
 n^+=(\alpha\sin x,Z'(x)\sin(y/\alpha),Z'(x)\cos(y/\alpha))
$$
the signed principal curvatures in the two coordinate directions are
$$
             \alpha\cos x/Z'(x),\qquad Z'(x)/(\alpha\cos x).
$$
Both lie between .45 and 2.2 throughout, and the two at the pole are $\alpha,1/\alpha$. The two material reflections are realized by the corresponding horizontal sign changes. Taking for example $\alpha=2^{1-2t}$ exchanges the two pole eigenvalues between the endpoints. No equality of the end normal derivatives at distinct times is imposed.

Use the entries $k,h,l$ of $dn$ in the frame of directions $(a^{-1}\partial_s,\partial_r)$, as in the [radial equations](./R940-a-common-curvature-interval-for-the-entire-motion-and-automatic-closure-of-the-cartesian-pole-jet.md). Compute them for this cap by applying the displayed quadratic form to these two unit vectors. Denote the entries with a superscript $+$. We will retain them at least for $\rho\le .09$. They are regular at the pole as a tensor in $(x,y)$.

## A linear map between exact traces

Choose the belt cut $r_0$ in an open region where the solution extends a little farther. For the positive extension one can cut in its last constant-in-$r$ curvature strip, or extend that strip a little by the same analytic argument. Put $r_1=H-.09$. Use any common positive $a(r,s)$ on $[r_0,r_1]$ equal to the belt coefficient near $r_0$ and equal to $\sin(H-r)/C$ whenever $H-r\le .18$. Keep both reflection symmetries. Such choices exist by joining positive functions with smooth cutoffs, for instance through a positive constant. Use smooth data in the transition with one-sided smoothness at any earlier piecewise analytic join. Set $p=a_r$.

At each time write
$$
               X=ak,\qquad Y=a^2h
$$
for two scalar densities in this section only. Let $l$ be the free entry. Exactly the Codazzi part of the equations is
$$
              Y_r=a l_s,\qquad X_r=\partial_s(Y/a^2)+p l. \tag{1}
$$
This follows by expanding the two derivatives using $a_r=p$, also when $a_s\ne0$. Thus from the exact initial traces $X_0,Y_0$ integrate first $Y$ and then $X$ with no division by any second-form entry. In particular with $\chi(r,s)=\int_r^{r_1}a(v,s)^{-2}dv$ the output is
$$
\begin{aligned}
 Y_1-Y_0&=\int_{r_0}^{r_1} a l_s\,dr,\\
 X_1-X_0&=\partial_s\left(\chi(r_0,s)Y_0+
               \int_{r_0}^{r_1} a\chi l_s\,dr\right)
               +\int_{r_0}^{r_1}p l\,dr. \tag{2}
\end{aligned}
$$
We need $Y_1=a^2 h^+$ and $X_1=a k^+$ at the final circle. Begin with any smooth, even, periodic trial $l$ agreeing with the respective actual $l$ entries in neighborhoods of both ends. It may be chosen continuously throughout the clock. For example join the data to zero with disjoint cutoffs and add an arbitrary compactly supported even field. Compute the differences desired minus obtained in (2), denoted by $\Delta X,\Delta Y$. The symmetries imply $\Delta X$ has only modes $\cos(2j\phi)$, $j\ge0$, and $\Delta Y$ only $\sin(2j\phi)$, $j\ge1$.


## The projection

In increasing order of $r$ choose nonnegative smooth bumps $\beta_1,\beta_2$ with supports respectively inside $.15<\rho<.16$ and $.12<\rho<.13$, normalized by $\int a\beta_i\,dr=1$. For these radii $a,p,\chi$ are functions of $r$ alone. For $j>0$ set $\mu=2j/C$. Add
$$
        (c_{1j}\beta_1+c_{2j}\beta_2)\cos(2j\phi)
$$
to $l$. Equation (2) gives exactly the following system to produce the requested increments in the Fourier coefficients:
$$
 -\mu(c_{1j}+c_{2j})=\Delta Y_j,\qquad
 w_{1j}c_{1j}+w_{2j}c_{2j}=\Delta X_j,\qquad
 w_{ij}=\int a\beta_i W_j\,dr,\quad W_j=p/a-\mu^2\chi .
$$
On this common round region
$$
             W_j'=(\mu^2-C^{-2})/a^2.
$$
Indeed $p^2+a^2=C^{-2}$ and $a_{rr}=-a$. Thus $w_{2j}-w_{1j}\ge c_*\mu^2$ for a positive $c_*$ independent of $j$, by the fixed separation of the two supports and $4j^2-1\ge3j^2$. Also $|w_{ij}|\le C_*\mu^2$ there. The inverse has
$$
 |c_{ij}|\le C_{**}(|\Delta Y_j|/\mu+|\Delta X_j|/\mu^2).
$$
For $j=0$ only $\Delta X_0$ occurs and one uses $c_{10}=\Delta X_0/\int p\beta_1\,dr$, since $p<0$ there.

The coefficients decay rapidly uniformly in the clock for data continuous into the spatial smooth topology, by repeated integration by parts. The correction and all its derivatives converge uniformly and depend continuously on time. For fixed $a$ and end data this is an affine projection. Every match is left unchanged, and every Codazzi field in the class gives an allowed trial by taking its own $l$. No adjustable constant of integration of $X$ or $Y$ remains. Backwards uniqueness in (1), first for $Y$ then for $X$, proves exact agreement near $r_1$. The same argument forwards works near $r_0$. Reflect in the equatorial plane to get the lower disk, with the same sign convention for the outward normal.

Consequently the one function
$$
                E=kl-h^2+a_{rr}/a
$$
is supported on the compact transition strips away from both ends, with all three reflection symmetries. For fixed $a$ it is quadratic in the trial field. This construction imposes no sign on any principal curvature there. At $E=0$ the [flat connection construction](./R940-two-scalar-fields-and-one-polynomial-gauss-equation-on-the-whole-material-sphere.md) integrates on the simply connected sphere with exactly this metric. Fixing the waist placement recovers the original whole belt and each genuine cap up to rigid placement. Continuity in the spatial $C^2$ topology follows from the frame and position equations on finitely many regular charts, including $(x,y)$ at the poles. The reflections are the three spatial ones by uniqueness starting from the waist. In that case the marked witness is retained. With the initial radius, principal curvature, upward speed and cylinder inequalities of the [whole sphere test](./R940-two-scalar-fields-and-one-polynomial-gauss-equation-on-the-whole-material-sphere.md) the same proof gives the required reach, embedding and simultaneous unmarked witness. Those inequalities on the intervening region and the Gauss equation there are still to be attained together.
