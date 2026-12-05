# Characteristic intersection for the finite-order waist on the actual material circle

This applies to the frozen seven-angle input with the two $C^4$ perturbations of the [finite-order waist note](2026-12-05-a95a6ced-finite-order-waist-control-input.md). Write $\theta(\phi)=\int_0^\phi\rho\,d\phi$ for the physical waist clock and $b=\theta(.65)$ for the leading positive fold. Use the positive and negative characteristic flows of R388 with speeds $c_+=L/a$ and $c_-=-E/a$. At the full original negative root $S$, write $L_+$ for the negative-speed foot and $L_-$ for the positive-speed foot, so $F=L_+\circ L_-^{-1}$ is the positive one-return lift used in the numerical diagnostics.

**Claim.** $F(0)>b$ and consequently $F^{-1}(b)<0$. The interval $J=[F^{-1}(b),b]$ therefore contains the complete positive half of the retained true circular grip of normal angular width $.942$ in its interior. Its reflected interval contains the negative half. This is a geometric assertion about the actual negative body and the material clock. It does not say the radial-to-mixed differential is an isomorphism.

The exact amplitudes from the frozen input give $|\psi(r)-r|<.058$ and $0<m<.033$. For $0\le\phi\le.65$ the largest location in its triangular convolution window is at most $.65+.058+.022=.730$. In the outgoing sloping side the distance $y$ from $\pi/6$ is at most $.207$, and $\sin(3y)\ge.935(3y)$ by $\sin z\ge z-z^3/6$. The unsmoothed normalized side derivative in absolute value is at most
$$
 {\sqrt3\over .883}(6\cdot.935)^{-2/3}y^{-2/3}<.626\, y^{-2/3}.
$$
The plateau has value one. Thus the full convolution on the indicated interval is at least $1-3(.626)(.207)^{1/3}>-.112$. The transformed formula $\rho=1+.15(f-m)/(1-m)$ and the independent perturbation bound $10^{-5}$ imply $\rho>.97$ there. Also $\rho\le1.15$ everywhere. In particular $.6305<b\le.7475$. On the full retained circular interval of normal halfwidth $.471$, $\theta=1.15\phi$ exactly, so its material halfwidth is $.54165<b$.

Start the positive-speed characteristic at $0$ and the negative-speed one at $b$. Up to their first meeting their two arcs bound a dependence triangle over the initial interval $[0,b]$. This is the standard local domain of dependence: the two strictly ordered speeds prevent any backwards characteristic from escaping across the opposite-speed boundary, and a characteristic of the same speed is unique. The degenerate waist is reached by the genuine R392 solution, or by first including a vanishingly larger initial angular interval and passing from strict inner latitudes to zero. The strict lower bound above persists on such a small enlargement. The R391 normalized rectangle equations for $R=E/e_0,S_1=L/e_0$ therefore use lower initial value $.97$ and upper $1.15$ throughout this triangle. Here $e_0=na/\sqrt{1-a'^2}$ and $n=\sqrt{-K}$.

Put $x_1=.55,\ x_2=.70$. On $0\le x\le x_2$ one has $q=c-x^3,\ .6665<c<2/3$ and, by $0<Z\le1$ and $V_x=(3/2)xqZ$,
$$
 0\le V(x)\le .5 x^2-.3 x^5,\qquad
 \int_0^x B_2\,ds={1\over2}\log(1+V(x)^2/.32^2).
$$
The latter is $<.085$ at $x_1$ and $<.160$ at $x_2$, using $\log(1+z)\le z-z^2/2+z^3/3$ for these $z$. Since $(B_1+B_2)\,ds=d\log(xq)/4$, the negative part has zero accumulated integral up to $x_1$ and integral $<.05$ up to $x_2$. In detail the maximum of $xq$ occurs at $x_0=(c/4)^{1/3}$ with $.55<x_0<.551$ and $q(x_0)=3c/4<.5$. Thus the latter integral is bounded by $\frac14\log\{.551\cdot.5/[.70(.6665-.70^3)]\}<.05$, by the same logarithm inequality.

Test the rectangle $[.84,1.42]$. R391's maximum increase and minimum decrease formulas give, up to first exit,
$$
 h\le 1.15+.05(.58)+.160(1.42^3-1.42)<1.42,
$$
$$
 \ell\ge .97-.05(.58)-.160[(1-.84^2)(.58)+.386]>.84 .
$$
Thus neither exit occurs while the two fronts still bound this dependence region and $x\le.70$. Up to $x=.55$ the sharper lower bound $\ell\ge.97-.085[(1-.84^2)(.58)+.386]>.92$ applies.

If there were no crossing by $x_2$, the decrease of the distance between the two characteristics would be at least
$$
 2[.84 X(.70)+(.92-.84) X(.55)],\qquad
 X(x)=\int_0^{x^{3/2}}\sqrt{c-v^2}\,dv.
$$
Indeed $e_0\,ds/a=dX$ by the physical metric in R388 and the two angular speeds contribute one such lower bound apiece. For $t=x^{3/2}$ use $\sqrt{1-z}\ge1-z/2-z^2/2$ on $0\le z\le1$. It gives $X(x)\ge \sqrt c(t-t^3/(6c)-t^5/(10c^2))$. At $x=.55$ this exceeds $.316$, and at $x=.70$ it exceeds $.424$, using $c>.6665$ (the lower polynomial is increasing in $c$ here). The total decrease would exceed $.76288$, larger than $b\le.7475$. Hence the two fronts meet before $.70$. Their distance afterwards is positive with the plus front on the right, since $c_+-c_-=-2nv/a>0$ whenever they coincide. It remains strictly positive at the full root: from any strict latitude after the crossing, the Lipschitz bound on the speeds gives a Gronwall lower bound on their separation, and the R392 bounds on $E_\theta,L_\theta$ remain finite through the final turn. Applying the inverse negative-speed flow at $S$ yields $F(0)>b$ in the above lift.

It follows that $J$ contains $[0,.54165]$ strictly with neighborhoods at both ends. In particular one can choose a smooth function supported inside $J$ with $\chi(\theta)+\chi(-\theta)=1$ on the entire retained hard interval: take it equal to one on the positive portion outside the overlap, to zero on the negative portion there, choose the complementary values across zero by smooth reflection, and cut it off away from the hard interval. The strict ordering of the converted ray sweep inside the negative belt follows from the positive flow Jacobian times $c_+-c_-$. The two endpoint symbol passages, the full reflected coefficient, estimates on all remainders and a nonlinear zero are separate questions.
