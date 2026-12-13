# The one-radian cell needs a longitudinally changing roof

**Proved.** On the [four independent sleeves](R940-four-independent-copies-of-one-translating-radian-sleeve-with-only-local-normal-tests.md) the entire first metric of the original smooth carrier, for sufficiently small smoothing and auxiliary choices, is excluded by a path between the two rigid end sections of a *single* cell. Any common relative squared-metric error for its initial and final configurations exceeds $.132$. Even a replacement of the initial surface at one ppm has to leave a ball of radius $.135$ empty somewhere along each of eight explicit short test paths. This uses the diameter lower bound from retained section data. With normal radius at least one, the ball radius can be $.145$.

More generally, a new fixed planar transverse profile swept along any monotone turning schedule with the indicated endpoint data and bounds still fails. The two calculations allow arbitrary re-registration in the free material, subject to the retained end labels. Neither excludes a different initial disk with genuinely longitudinal changes in its transverse geometry.

## A short path with no use of a side wall

Write $B=2.04$, $b=1.01$, $p=.017$, $L=2.16$, $H=1.45$, and $T_\alpha=(\cos\alpha,\sin\alpha)$, $N_\alpha=(-\sin\alpha,\cos\alpha)$ in the axis plane. Use $W$ perpendicular to that plane. In the limiting upper round portion the point at station $s$ and section angle $u$ is
$$
 C(s)-b\cos u\,N_{\alpha(s)}+(H+b\sin u)W,\qquad R(u)=B+b\cos u .
$$
In the initial geometry choose the entrance angle $u=2.74$ and exit angle $v=.80$. Keep $u$ through the short initial straight. In the bend of angle $\alpha\in[0,1]$ use
$$
 w(\alpha)=2.74-.42\alpha^2 .
$$
In the last straight of length $p+L$ vary the angle linearly from $2.32$ to $.80$. The whole length is
$$
 p+\int_0^1\sqrt{R(w(\alpha))^2+(.84b\,\alpha)^2}\,d\alpha
          +\sqrt{(p+L)^2+(1.52b)^2} <3.956 .                       \tag{1}
$$
For a small arithmetic check set $z=.401593+.42\alpha^2$. The positive polynomial
$$
 U=B-b(1-z^2/2+z^4/24-z^6/720)
$$
bounds $R(w)$ from above. The averages of $U^2+(.84b\alpha)^2$ on $[0,1/2]$ and $[1/2,1]$ are below $1.32623$ and $1.95375$, respectively. These rational inequalities follow by replacing each $\alpha^k$ by $2^{-k}/(k+1)$ and $(2-2^{-k})/(k+1)$ in the two averages. Take the square roots separately by Cauchy–Schwarz and use $2.66387$ for the last square root in (1).

The terminal chord has three components
$$
 (p+L+p\cos1+R(v)\sin1,\quad
 R(u)-R(v)\cos1+p\sin1,\quad b(\sin v-\sin u)).
$$
Its norm is greater than $4.521$. The elementary decimal trigonometric bounds here and below can be obtained by Taylor series through degree 22 at zero with the next-term bound on the indicated arguments. The required common tolerance for the two endpoints exceeds
$$
       \frac{4.521^2-3.956^2}{4.521^2+3.956^2}>.132.
$$
This compares an explicit initial path cost to the target chord. It needs no geodesic solver. The same strict inequalities persist on the nearby smooth bodies. In particular the path stays above $H+.39$ and is away from the wall splices. On a round cross-section use the same transverse angles and the piecewise smooth angle function in original station arclength. Convergence of the axis curvature in $L^1$ gives convergence of the corresponding lengths directly from the first form. The cap and ring points use the convergent rigid labels. The remaining small smooth integral corrections can be taken with arbitrarily small $C^1$ changes.

## Quantitative cost for an unrelated initial disk

The reference plane labels also give a lower bound on diameter using the full rigid sections. At the initial setting put
$$
 P=pT_0+B(\sin1,1-\cos1)+(p+L)T_1,\qquad C=P+\operatorname{Rot}_1 P .
$$
Use $-b\cos(.46)N_0+(H+b\sin(.46))W$ on the middle ring, and $C-b\cos(.60)N_2-(H+b\sin(.60))W$ on the terminal rim. The absolute coordinate differences in the first plane direction, height and second plane direction exceed $2.909,3.918,7.966$, respectively. The distance exceeds $9.34$. Retaining the rigid sections therefore requires a normal radius greater than $.93$, also with small placement errors.

Apply the [calibrated path projection bound](R940-a-cross-disk-test-forces-seventeen-percent-strain-or-eight-missing-balls-at-the-outer-shoulder.md) to the initial test curve with its two endpoints still prescribed. If every point on that curve were within $d$ of a replacement closed surface with reach at least $r$, projection would supply a genuine path on that surface of length at most
$$
 \frac{3.956-2r\sqrt{1-c^2}}{c}+2r\arccos c,\qquad c=1-d/r .
$$
Here the expression is monotone in the needed direction since the actual path length exceeds $2r$ (already its chord does). For $(r,d)=(.93,.135)$ the bound is below $4.515$, and for $(1,.145)$ below $4.505$. One may bound the two inverse cosines by $.54556$ and $.54525$ using the cosine series. Both contradict the necessary $4.521\sqrt{(1-10^{-6})/(1+10^{-6})}$. Thus an entire closed ball of the indicated radius centered somewhere on the path misses the new initial surface. This applies separately to the upper and lower tests in all four cells. It is a test of the entire new image, regardless of which of its material regions comes closest to the probing curve. Small changes to the actual endpoint data can be absorbed by short end segments within the strict margins.

## Redistributing the bend and changing the transverse profile

The following larger exclusion does not use a circular angle profile or the piecewise constant turning rate. In a single cell suppose the initial material includes a sweep
$$
 X(s,w)=C(s)-x(w)N_{\theta(s)}+y(w)W,\qquad C'=T_{\theta(s)},\qquad
 S=2p+B+L=4.234,\qquad 0\le s\le S .
$$
Assume the closed transverse profile is parametrized by arclength, $|x|\le1.01$, and its absolute plane curvature is at most one. This curvature bound follows from initial reach one for such a sweep since the transverse profiles are geodesics. Assume
$$
 \theta(0)=0,\quad \theta(S)=1,\quad
 0\le\kappa=\theta'\le .50,\quad C(S)-C(0)=P .
$$
The final rigid sections have the same orientations and the prescribed terminal axis displacement $(p+L)T_0+B(\sin1,1-\cos1)+pT_1$.

Center a transverse interval of length $1.40$ at a height maximum. Orient it so $x'=1$ at the center. On the whole interval $x'(w)\ge\cos w$ with $w$ measured from the center, by the curvature bound. The interval fits the closed profile (for instance by the plane turning theorem for a simple profile). Its lower and higher endpoint $x$ values $x_-,x_+$ satisfy $x_+-x_-\ge2\sin .70$. Interpolate the transverse arclength linearly from $-.70$ to $.70$ over the full axis. The speed is
$$
 \sqrt{(1+x(w)\kappa)^2+(1.40/S)^2}.
$$
The axis endpoint controls the first moment without any local model for the bend,
$$
 \int_0^S s\kappa(s)\,ds
 =\int_0^S(1-\theta(s))\,ds
 \le\frac{\int_0^S\sin(1-\theta(s))\,ds}{\sin1}
 =\frac{p\sin1+B(1-\cos1)}{\sin1}<1.132 .
$$
Use $x(w(s))\le x_-+1.40s/S$, $\sqrt{a^2+d^2}\le a+d^2/(2a)$ for $a>0$, and $(1+x\kappa)^{-1}\le1+1.01\kappa/(1-.505)$. The total length is at most
$$
 S+x_-+\frac{1.40}{S}\,1.132+
 \frac12\left(\frac{1.40}{S}\right)^2
             \left(S+\frac{1.01}{1-.505}\right).
$$
The final chord already projects along $T_0$ by
$$
 p+L+p\cos1+(B+x_+)\sin1 .
$$
Subtracting the length upper bound and using $x_-\le x_+-2\sin .70$ and $x_+\le1.01$ gives a strict surplus above $.079$. The same conclusion with slightly reduced surplus holds under sufficiently small changes of the bounds and data. In this entire class the two rigid sections cannot keep their labels at one ppm. The route uses just one transverse arc around a maximum, so changing other portions of the profile alone does not affect the comparison.
