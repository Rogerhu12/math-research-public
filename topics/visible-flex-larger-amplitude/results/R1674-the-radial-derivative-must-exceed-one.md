# R1674. The radial derivative must exceed one, and coordinates across that threshold

**Proved.** Under either set of moment bounds below, a thick radial disk as in [R1669](R1669-an-angular-integral-forces-a-wide-collar-before-a-radial-cap-can-turn-elliptic.md) must reach $p=r_v>1$ within radial distance $.15r_0$ of the given latitude $V$. It cannot simply use $p=-\cos\alpha$ up to the elliptic cap. This applies to the shorter entrance even though its measured latitude lies outside the box of R1669. The proof uses the amplitude of the mixed curvature on the *whole circle*. An alternate characteristic parametrization passes the threshold without a singularity in its coefficients.

The measured inputs are [numerical](../notes/2026-12-10-r1669-rim-moments-and-the-short-entrance.md). The [continuation experiments](../notes/2026-12-10-r1674-steered-fans-and-unit-speed.md) test a nonzero steering control and an extension beyond the crossing. Existence of either exact annulus or its closed extension is not assumed as a conclusion.

## A bound for increasing the geodesic radius

Measure lengths in units of the reach lower bound $\rho$, so the maximum absolute principal curvature is one. Write $t=(v-V)/\rho$, $R=r/\rho$, $p=R'$, $E,T$ for the orthonormal radial and angular tangents. Use $l,m,n$ for the entries of the normalized second form in that basis. Introduce
$$
 D=R^2\int n\sin(2u)\,du,\quad B=-R^2\int m\cos(2u)\,du,\quad C=R^2\int n\,du .
$$
All integrals are over one full circle. These variables at $t=0$ are $X_0/\rho,-Y_0/\rho,A_0/\rho$ from R1669. Suppose $|C_0|\le .10$ and use either row of initial bounds.

| input | $R_0$ | $p_0$ | $D_0$ at least | $B_0$ at least |
|---|---|---|---|---|
| longer | $[2.99,3.02]$ | $[.633,.634]$ | $23.0$ | $27.4$ |
| shorter | $[3.15,3.159]$ | $[.594,.596]$ | $24.0$ | $29.30$ |

Here $D$ denotes only the moment. Suppose towards a contradiction that $p\le1$ through $T_*=.15R_0$ or to the pole if it occurs earlier. Up to the first positive curvature, $p'\ge0$, and $R_0\le R(t)\le R_0+t$. Thus the pole cannot precede positive curvature. There is no positive curvature through $T_*$ since otherwise (5) of R1669, at the infimum of the positive latitudes, would give
$$
 (1.15^2-1) R_0^2 \ \ge\ (D_0-|C_0|)/\pi .
$$
The left side is less than $3.22$, the right side greater than $7.2$. The required weights are nonnegative because $W=2\int_s^t dx/R(x)\le.30$, $p\ge.594$, $p\le1$.

Write $\lambda=p'/R=-K\in[0,1]$. By (3) in R1669 with $H=\int (l+n)\sin(2u)\,du$,
$$
 D'=2B/R+pRH,\qquad B'=2D/R-2RH.
$$
Also $|H|\le4(1-\lambda)$ by the trace bound and $\int|\sin(2u)|\,du=4$. The difference of the two principal curvatures has absolute value at most $1+\lambda$ since their product is $-\lambda$ and their absolute values are at most one. Thus $|m|\le(1+\lambda)/2$ and
$$
 B\le2R^2(1+\lambda),\qquad p'\ge B/(2R)-R .
 \tag{1}
$$
For $W=2\int_s^t dx/R(x)$ one has $0\le 2\cosh W-p(s)\sinh W\le2$ by $\tanh(W/2)\le p(s)/2$. Solving the two moment equations gives
$$
 \begin{split}
 B(t)&=B_0\cosh W(0,t)+D_0\sinh W(0,t)\\
 &\qquad -\int_0^t R(s)(2\cosh W-p(s)\sinh W)H(s)\,ds\\
 &\ge B_0\cosh(2\log U)+D_0\sinh(2\log U)
      -4R_0^2(U^2-1)+8(p(t)-p_0),
 \qquad U=1+t/R_0 .
 \end{split}
$$
Indeed $W(0,t)\ge 2\log U$ and $\int_0^t R\lambda=p(t)-p_0$. This lower bound for $B$ is positive in the indicated range.

Set $z=p-p_0$. Substitute into (1) with $R\le R_0 U$ and multiply by $U^{-4}$. Differentiating in $U$ gives
$$
 \frac{d}{dU}(U^{-4}z)
 \ge\frac{(B_0+D_0-12R_0^2)U^2+(B_0-D_0)U^{-2}+8R_0^2}{4U^5}.
$$
Consequently
$$
 z\ge \frac{U^4-U^2}{8}(B_0+D_0)
       +\frac{U^4-U^{-2}}{24}(B_0-D_0)
       -(U^4-\tfrac32 U^2+\tfrac12)R_0^2 .
 \tag{2}
$$
At $U=1.15$ this is at least $.09468 B_0+.01194 D_0-.26526 R_0^2$. Substitution gives $z>.44$ in the first row and $z>.412$ in the second. Both contradict $p\le1$.

## Characteristic equations without the angular singularity

In arbitrary units on a strictly negative-curvature band let $k^2=r_{vv}/r$, $J=r^2k$. Choose **any** positive smooth scale $h$ and set $dX/dv=k/h$, $g=(\log J)_X/2$, $a=-prk/h$, $b=(\log h)_X$. Here $X$ is the independent propagation coordinate. For two asymptotic directions use characteristic variables $\xi,\eta$ with
$$
 X_\xi=L,\quad u_\xi=-P,\quad X_\eta=M,\quad u_\eta=Q .
$$
Write $\Delta=LQ+PM$ and take $\Delta>0$. The compatible characteristic equations are
$$
 L_\eta=M_\xi=a P Q-bLM,\qquad
 P_\eta=-Q_\xi=g(LQ-PM).
 \tag{3}
$$
These imply Gauss and Codazzi for the unscaled form
$$
 rn=\frac{2h LM}{\Delta},\qquad
 m=k\frac{PM-LQ}{\Delta},\qquad
 l=-\frac{2rk^2P Q}{h\Delta}.
 \tag{4}
$$
In fact $ln-m^2=-k^2$ and the one-forms
$$
 \omega=m\,dv+rn\,du=h(-L\,d\xi+M\,d\eta),\qquad
 \psi=l\,dv+rm\,du=-rk(P\,d\xi+Q\,d\eta)
$$
obey $d\omega=pl\,dv\wedge du$ and $d\psi=-pm\,dv\wedge du$ by (3), using $dv\wedge du=h\Delta\,d\xi\wedge d\eta/k$. These are the required identities with only the indicated directional derivatives. On the incoming half with $Q$ as the transverse derivative of $u$ one can simply keep the same system, including where $M=0$. For the earlier choice $h=\sqrt{1-p^2}$ one has $b=a$. Any smooth positive continuation of $h$ from an earlier latitude avoids this particular zero denominator at $p=1$.

For clarity, the Goursat problem of (3) at a regular crossing with $k,h$ positive and smooth has an actual local solution. Specify continuous $L,P$ on $\eta=0$ and $M,Q$ on $\xi=0$, the two corner coordinates, and assume $\Delta>0$ at that corner. Compute $X$ from the edge $\eta=0$ by integrating $L$ there and then integrating $M$ at fixed $\xi$. Integrate the four equations in their indicated directions. This map is a contraction in a fixed small uniform neighbourhood of the edge extensions on a sufficiently small rectangle, by local Lipschitz bounds and the short integration lengths. At its fixed point $L_\eta=M_\xi$ recovers the other derivative of $X$, and likewise for $u$ by the second identity. The Jacobian stays positive after shrinking the rectangle. The continuous Codazzi forms give a local $C^2$ immersion by the frame construction in [R1650](R1650-two-opposite-isometric-folds-from-one-flat-circular-collar.md). This local argument removes the coordinate singularity. It gives no estimate of the whole continued domain or its normal tube.
