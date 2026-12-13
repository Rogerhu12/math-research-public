# A common midpoint tangent excludes every thick closed filling of the four diagonal strips at 3.4 percent

**Proved.** In the [four diagonal strip movie](./R940-four-diagonal-transverse-strips-close-exactly-through-the-entire-opening-of-the-two-pole-meridians.md) use the indicated branch and sufficiently small fixed roundings and widths. Even the **two prescribed endpoint placements alone** admit no closed completion having both reach at least one tenth of initial diameter and relative squared metric error at most $.034$ against any one metric. Only the reach of the last surface is needed. The completion need not be symmetric, and there is no restriction on its topology, number of added pieces, or choice of material correspondence off the marks. This tests a particular input, leaving other diagonal shapes open.

The following test for redesign uses the same unit vector in the two endpoint comparisons. It can be evaluated by scalar operations on two chords and the last pair of tangent planes. It applies to any two times in either order where the reach hypothesis holds at the time used for the upper length estimate.

## A scalar certificate with no direction search

Measure lengths in units of a lower bound for reach in the pose under test. Let the chord have length $l<2$, direction $e$, and let $N_1,N_2$ be its two unit surface normals. Put
$$
 s=e\cdot N_1,\qquad t=e\cdot N_2,\qquad z=N_1\cdot N_2 .
$$
If the intrinsic distance is at least $2h$ for $0<h<\pi/2$, then the following inequality is necessary. Choose any $0<p_i<h$. Define
$$
 m_i=\frac{\cos(2p_i)-\cos(h+p_i)}{4\sin(2p_i)},\qquad
 c_i=\frac14\sin(h+p_i)(1-\cos(h-p_i))+m_i\sin^2 p_i .
$$
Choose any $\gamma>0$ for which $a=\gamma/m_1-1>0,\ b=\gamma/m_2-1>0,\ ab>z^2$. Then
$$
             2\sin h+c_1+c_2\ \le\
 \gamma+\frac{l^2}{4\gamma}\left(1+
           \frac{bs^2+at^2+2zst}{ab-z^2}\right).                  \tag{1}
$$
Flipping either normal leaves this test invariant.

Take the midpoint unit tangent $V$ of a minimizing geodesic, in chord orientation. In the [two endpoint comparison](./R940-an-endpoint-normal-improvement-of-the-short-chord-bound-rules-out-the-first-fixed-shoulder-filling.md) keep the actual angles to the planes in place of bounding them separately by the angle from the chord. This gives
$$
            l\, e\cdot V\ \ge\ 2\sin h+\sum_i \Phi_h((V\cdot N_i)^2),
 \qquad \Phi_h(\sin^2 u)=
 \begin{cases}
  \frac14\sin(h+u)(1-\cos(h-u)),&0\le u<h,\\
  0,&h\le u\le\pi/2 .
 \end{cases}                                                     \tag{2}
$$
For detail the true half length $H$ satisfies $h\le H\le\arcsin(l/2)$ by projection of the chord and the integrated middle tangent bound as in that proof. At distance $v$ from the middle on either half, let $T$ be the consistently oriented tangent and $B$ the perpendicular tangent. The derivative of $(V\cdot T,V\cdot B)$ has norm at most $|V\cdot N|\le\sin v$ by the bound on the speed of the normal. Thus this pair lies within $1-\cos v$ of $(1,0)$. Squaring yields $V\cdot T\ge\cos v+(\sin^2 v-(V\cdot N)^2)/2$. With $u$ the actual angle of $V$ to the plane at this endpoint, use $|V\cdot N|\le\sin(u+H-v)$ on $(H+u)/2\le v\le H$ when $u<H$. The integral of the improvement is $\Phi_H(\sin^2 u)$. It increases with $H$ by the integral in distance from the endpoint, giving (2).

As a function of its argument on $[0,1]$, $\Phi_h$ is convex. In the active interval its derivative is $(\cos(h+u)-\cos(2u))/(4\sin(2u))$. The sign of the derivative of this expression in $u$ is the sign of
$$
              2-\sin(h+u)\sin(2u)-2\cos(h+u)\cos(2u)\ge0
$$
by Cauchy–Schwarz. At the join the derivative vanishes. Its tangent at $\sin^2 p_i$ thus gives the global lower bound $c_i-m_i x$.

Consequently $2\sin h+c_1+c_2\le l\,e\cdot V+V^T P V$ with $P=\sum_i m_i N_i N_i^T$. The matrix $\gamma I-P$ is positive definite by the stated two by two test. Completing the square and using $|V|=1$ bound the right side by
$$
          \gamma+\tfrac14 l^2 e^T(\gamma I-P)^{-1}e.
$$
Indeed with $W=(N_1,N_2)$ the inverse is
$\gamma^{-1}(I+W\left(\begin{smallmatrix}a&-z\\-z&b\end{smallmatrix}\right)^{-1}W^T)$
by multiplication. This proves (1), with the mixed term measuring the compatibility of the two required tangent projections.

## Three marks on the originals

Use the trial arrays of the two endpoint anchors at $\beta=.01,1.38$. On the half-strip starting at the positive $x$ meridian use the corner just after the fourth bend. On the same meridian take the middle turn station $u=11\pi/48$ from the bottom of that turn. Direct the chord from the corner to this station. Take the third mark at the end of bend nine, together with its opposite by the prescribed half-turn around the vertical axis. Only the initial positions of the latter pair are used.

Run [the short test](../scripts/r940_test_a_common_midpoint_tangent_on_the_four_diagonal_strips.js) in Node without arguments. The trial recurrence is the original one. In the notation of the diagonal script the right endpoint on the meridian is
$$
 \left(A+T\sin\beta/\beta+\cos\beta(d+\sin u),\ 0,\
        -w+\int_0^u\sqrt{1-\cos^2\beta\cos^2 q}\,dq\right)
$$
with normal $(-\sqrt{1-y^2},0,y)$, $y=\cos\beta\cos u$. The following entries refer to trial positions before correction, shown to within $2\cdot10^{-6}$.

| time | chord | $s$ | $t$ | $z$ | ninth horizontal radius |
| --- | ---: | ---: | ---: | ---: | ---: |
| 0 | 1.29666676 | −.14862891 | −.06384083 | .97910500 | 4.66076087 |
| 1 | 1.20666777 | −.06770289 | .18841962 | .78279855 | 4.08156420 |

Use the arithmetic estimates of the cited anchor proof, also for the shorter midpoint integral, with the same 4096 subdivisions. Its integrand derivative has absolute variation at most two, so the extra absolute error is below $3.68\cdot10^{-8}$. The signs and norms in the table involve only unit vectors and chord lengths above one. The arithmetic and integration errors in the trial entries are below $10^{-6}$.

At either endpoint the actual solution of the *unrounded* shooting equations differs from its trial in the four correction coordinates by at most $6\cdot10^{-8}/(1-.181)<7.4\cdot10^{-8}$. Here we use the anchor residual itself, since the interpolation term vanishes exactly there. The computed rotation weight sum $\sum h_i\|(R_j)_{i,*}\|_1$ at these anchors is below 15. Thus the rotation change is below $1.11\cdot10^{-6}$ and the position change below $4.4$ times that amount. This controls the corner, its normal and the terminal mark. The fixed small rounding, including the new shooting solution and the meridian rounding, can be made arbitrarily close in positions and frames by the persistence argument of the diagonal construction. The plane at the rounded corner is well-defined on a whole neighborhood. Hence the actual input can be taken to satisfy
$$
 \begin{gathered}
 D_0>2(4.65),\qquad L_0>1.2965,\qquad L_1<1.2068,\\
 -.0678<s<-.0676,\quad .1883<t<.18855,\quad .7827<z<.7829
 \end{gathered}
$$
with the normal data in the last pose and $L_i$ the chord lengths before scaling. The strict test applies to every replacement retaining just these bounds.

Use $.93$ as the reach unit, available even if the completion increases the initial diameter. A common comparison of relative error at most $.034$ gives a last intrinsic half length in these units at least
$$
       \frac{1.2965}{2(.93)}\sqrt{.966/1.034}>.67372 .
$$
Indeed this comparison holds on every material path, and the initial lengths dominate the initial chord. For (1) use $h=.67372,\ p_1=.07,\ p_2=.20,\ \gamma=.66$. Then $a>.448,\ b>2.68,\ ab-.7829^2>.591$. The left side exceeds $1.30812$. On the right use $l<1.2068/.93$ and replace the numerator by
$$
         b(.0678)^2+a(.18855)^2-2(.7827)(.0676)(.1883)
$$
and the denominator by $ab-.7829^2$. This gives less than $1.30685$. The scalar comparisons can use the sine and cosine Taylor polynomials in the script, whose remainders on these arguments below one are less than $10^{-21}$. Even $10^{-8}$ absolute arithmetic allowances suffice here (all denominators in the final test exceed $.13$). Thus (1) fails. In particular additional material cannot fix this motion without changing its prescribed placements or relaxing its reach condition.
