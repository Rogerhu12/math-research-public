# How to put a negative sheet of the conjugate map in the physical shoulder

Use the [first-jet pair](R940-a-conjugate-observable-on-the-actual-collar-gives-the-polar-degree-and-a-complete-order-test-from-only-the-first-jet.md), with $d,\sigma>0$. Keep a fixed axial target $P$ with normal $e$ and transport the radial metric from the true planar waist, $s$ increasing toward the pole. Write
$$
 L=V\cdot e,\quad n=N\cdot e,\quad \alpha=(X-P)\cdot T,\quad \beta=(X-P)\cdot V,\quad
 B_0=\sigma-CL-qd,\qquad Z_0=(-\alpha,B_0).
$$
The winding of $Z_0$ equals the winding of $(v,U+1)$ wherever the trace avoids zero.

At the waist let $p(\theta)$ be the plane support relative to the projected pole, with outward normal angle $\theta$, on a strictly convex section of perimeter $2\pi C_0$. The pair starts at $(-p',p-C_0)$. If $p-C_0$ has only simple zeros, the winding equals **minus the number of components of $\{p>C_0\}$**. Indeed the downcrossings and upcrossings of $p-C_0$ have opposite first-coordinate signs. Each downcrossing crosses the positive horizontal ray with negative sign. The mean support is $C_0$ by integrating the radius $p+p''$. For both mirrors and a nonconstant centered waist with the given simple crossings there are at least two positive components. To reach the [two required positive sheets](R940-the-conjugate-pole-value-needs-two-sheets-with-no-mirror-and-every-distance-critical-point-gives-an-affine-test-in-the-polar-normal.md), the annulus thus needs net degree at most $-4$. Its lower rim has the waist orientation and its upper rim the opposite orientation.

## A curvature threshold at a true zero

At $\alpha=B_0=0$ assume $L>0$, $1+qn>0$ and $c>0$. Define $z=(1+qn)/(CL)$. Then in the oriented frame $(T,V)$,
$$
 D Z_0=\begin{pmatrix}
 \sigma(c-z)&\sigma m\\
 -C d z m & C d(K-az)
 \end{pmatrix},\qquad
 \det D Z_0={C d\sigma\over c}\big(K(c-z)^2+m^2 z^2\big).
$$
Thus a transverse negative sheet requires $K<0$ and
$$
 |m|<\sqrt{-K}\,|c-z|/z .
$$
There is no derivative of curvature in this requirement. In fact $-\alpha_s=m\sigma$, $\alpha_\phi=C-q\beta-Cc\sigma$, $(B_0)_\phi=C(c\alpha+m(\beta+Cn))$ and $(B_0)_s=m\alpha+a(\beta+Cn)+CKd$. At a zero, $\sigma=CL+qd$, $-d=\beta L+\sigma n$, so $C-q\beta=C\sigma z$ and $\beta+Cn=-Cdz$. Substitute and use $ac-m^2=K$. With both sections nonzero and all intervening zeros regular, at least four negative ones are required in the preceding two-mirror situation. For instance at a mirror crossing $m=0$, the sign is automatically negative in a saddle unless $c=z$.

## A budget along a moving maximum

Follow a smooth branch $\phi(s)$ of angular nondegenerate local maxima of $|X-P|^2$. Put
$$
 z_*={C-q\beta\over C\sigma},\qquad u=-(\beta+Cn).
$$
On a saddle segment assume $z_*>0$, $u\ge0$, $c>0$. Then $c>z_*$ since $\alpha_\phi<0$. There is an exact identity along this branch,
$$
 {d B_0\over ds}
 =-d q'+{u\over c}\left(-K+{m^2 z_*\over c-z_*}\right)\ge -d q'.
$$
Indeed $\phi'=m\sigma/\alpha_\phi$ by implicit differentiation, and $(B_0)_\phi=-Cmu$. Substitution gives the equality since $q'=-CK$. The mixed-curvature cost is nonnegative, even for a moving extremum with no mirrors.

If this maximum starts from the waist, remains nondegenerate, and the hypotheses persist with $d\le D_*$, then moving its $B_0$ to zero or below requires
$$
 D_*q(s)\ \ge\ p(\theta_0)-C_0+
 \int_0^s{u\over c}\left(-K+{m^2 z_*\over c-z_*}\right)d\tau .
$$
For the [joint waist](../notes/2026-12-10-a-coupled-meridian-update-buys-real-gram-reduction-at-the-cost-of-an-interior-focal-maximum-near-the-outlet.md), using the displayed intercept 1.42539287, $C_0=1.05861398$, $D_*=1.475$ gives a necessary slope above .2486 even omitting the integral. The returned .13855 cannot pay that crossing under these assumptions. This is not a statement about a branch born later, a collision with a minimum, or a different selection of critical points.
