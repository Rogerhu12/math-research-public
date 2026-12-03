# A quarter unit of positive meridian beyond the returned nonrotational disk

The registered polar field `independent-pole-disk.npz` in run 47141500731, artifact 15743178667, has SHA-256 `3502963f9a78950ff8b9d167bb15ef02ad7dc8a57cf448179af48d45bc9d5a05`. Fix its two stored binary64 values $W=w(0)$ and $c$, interpreted as exact dyadic constants. The following bounds suffice:
$$
 .1941<W<.1942,\qquad .5865<c<.5866,\qquad .36999<P<.37001 .
$$
We use the same value of $P$ as the prescribed physical scale in the two reconstructions. Both the rational $37/100$ and its nearest binary64 value satisfy the estimate. The physical distance $a$ increases outwards from the pole. The registered disk has $a_b<.377$ at its old rim. This last bound can also be imposed as the only hypothesis on a chosen cut in the statement below.

**Claim.** The unique regular radial initial-value solution and its complete constant-mean-curvature disk extend through $a_b+.25$. Both principal curvatures on the entire resulting immersed disk are positive and less than $3.172$. Every prescribed finite number of radial derivatives can be approximated there using one absolutely convergent pole series, with an explicit truncation bound. This fixes an IVP at the pole once for both refinements. The difference between this input and exact attainment of a pair of ideal terminal shooting values is a separate boundary residual.

## The pole series

In the original normalized radius $q$, regularity gives
$$
 w_{qq}+q^{-1}w_q=-\sinh w,\qquad w(0)=W,\quad w_q(0)=0,\qquad
 a(q)=\frac{P}{2c}\int_0^q e^{w(v)/2}\,dv .
$$
Set $\xi=q^2$ and $R=9/2$. In the Banach algebra of Taylor series with norm $\sum |b_j|R^j$, the radial equation is $4(\xi w_\xi)_\xi=-\sinh w$. Its regular integral operator is $(Gf)_0=0$ and $(Gf)_{j+1}=-f_j/[4(j+1)^2]$. For inputs of zero constant term, $\|Gf\|\le (R/16)\|f\|$. Write $w=W+y$. On $\|y\|\le .4$, $y_0=0$, the map $y\mapsto G\sinh(W+y)$ has constant-input contribution at most $R\sinh(.2)/4<.228$. Its remaining contribution is at most $.4R\cosh(.6)/16<.134$ and its Lipschitz factor at most $R\cosh(.6)/16<.335$. These estimates follow by integrating the derivative of $\sinh$ along the straight segment in this algebra. Thus there is exactly one fixed point in the ball and $\|w\|\le .6$. Any regular real solution with the same initial value agrees near the pole by the Volterra equation, whose Lipschitz constant there is $O(q^2)$ for bounded fields, and agrees subsequently by ordinary uniqueness away from zero.

For $x=q^2/R$, write $w=\sum a_jx^j$, $\sinh w=\sum b_jx^j$ and $\cosh w=\sum d_jx^j$. The exact recurrence is
$$
 a_n=-\frac{R}{4n^2}b_{n-1},\qquad
 b_n=\frac1n\sum_{i=1}^n i a_i d_{n-i},\qquad
 d_n=\frac1n\sum_{i=1}^n i a_i b_{n-i}
 \quad (n\ge1).
$$
Here $a_0=W,b_0=\sinh W,d_0=\cosh W$. For $|x|\le\eta<1$ the tail after degree $N$ has absolute value at most $.6\eta^{N+1}$. For its $j$th $x$ derivative it is at most $.6\sup_{n>N,\ n\ge j}(n)_j\eta^{n-j}$, where $(n)_j$ is the falling factorial. Since $x=q^2/R$, the chain rule gives the corresponding radial derivative estimates without division by $q$. These estimates cover exact coefficients. Errors in floating evaluation, meridian transport and position interpolation require separate accounting.

## Positive curvature through the exterior

As long as $w>0$, direct integration gives
$$
 q w_q(q)=-\int_0^q v\sinh w(v)\,dv,\qquad
 W-\frac{q^2}{4}\sinh W\le w(q)\le W .
$$
The lower bound precludes a first zero for $q\le1.90$. Indeed $\sinh W/W<1.007$ and $1.90^2(1.007)/4<1$. All these radii are inside $\sqrt R$. Consequently
$$
 a(1.90)\ \ge\ \frac P{2c}
 \left[1.90(1+W/2)-\frac{1.90^3}{24}\sinh W\right]
 >.639>.377+.25 .
$$
For example the two decimal inequalities follow from $\sinh(.1942)<.1955$ and the stated rational bounds on $c,P,W$. The map $q\mapsto a(q)$ has positive derivative, so this controls every intermediate material circle, including its registration relative to the old physical cut, without reliance on an extrapolated pole-to-rim mesh.

For completeness, in the conformal polar plane the abstract first form is $P^2 e^w(dq^2+q^2du^2)/(4c^2)$. A constant mean curvature $c/P$ and the real constant Cartesian Hopf data of the registered analytic disk give its principal curvatures $(c/P)(1\pm e^{-w})$. One may verify Gauss directly from the conformal factor and $-\Delta w=\sinh w$: $K=c^2(1-e^{-2w})/P^2$. The trace-free part of the second form in Cartesian is the real part of a constant quadratic differential, so the Codazzi equations hold, also at the regular center. The fundamental theorem on the simply connected parameter disk gives a globally registered immersion once its pole frame is fixed. In the physical polar basis with orientation used by the source the three entries are
$$
 \ell=c(1+e^{-w}\cos 2u)/P,\qquad m=-ce^{-w}\sin(2u)/P,\qquad
 n=c(1-e^{-w}\cos 2u)/P .
$$
The sign of the mixed entry refers to that chosen inward/outward frame convention. Since $w>0$, both eigenvalues are strictly between zero and $2c/P<3.172$. In particular the local curvature requirement at radius $.306$ has a strict margin on this true analytic disk and its entire exterior up to $.25$.

The old complete Cartesian disk and the three-step hard bridge have distinct finite definitions. Refining the IVP permits a same-label comparison of all six position jets on the old disk and on its new exterior. An ambient radial contraction used to bound the whole diameter preserves the positive-disk conclusion only where it is the identity. If active elsewhere its changed physical shape must be measured. Matching both physical jets on the remaining bridge, a common material metric there and the global signed-normal tube across that join are additional conditions.

