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


## Origin radius of this entire extended smooth donor

Place its pole at $H e_z$, $H=1.41$. Write $\nu$ for the outward unit normal, so $\nu(0)=e_z$. Along each outward unit-speed material meridian $X''=-n\nu$, where $n=(c/P)(1-e^{-w}\cos 2u)>0$. Put $k=3.172$. The normal traverses spherical length at most $ks$, hence $\nu_z(s)\ge\cos(ks)$ throughout the stated arc. Write $s_*=\pi/(2k)>.495$. If $s_1<s_2$, then $n(s_2)\le2n(s_1)$: for $\cos2u\ge0$ the function $n$ decreases, and otherwise it lies between $c/P$ and $2c/P$. It follows that $Z'\le0$ on $[0,.627]$. In fact $-Z'(a)=\int_0^a n(s)\nu_z(s)\,ds$ is nonnegative up to $s_*$. Beyond $s_*$ the first part is at least $n(s_*)/(2k)$, whereas the possible negative part is at most $n(s_*)k(a-s_*)^2$, using $|\min(0,\nu_z(s))|\le k(s-s_*)$. The first part dominates. In particular $0<H-a\le Z\le H$ and $|X_h|\le a$. These two inequalities give $|X|<1.522$ for $a\le.57$.

For $.57\le a\le.627$, we quantify the vertical drop. Since $q'\le 2c/P<k$, the previous lower bound on $w(q)$ gives $n\ge.21$ on $[0,.32]$ and $n\ge.26$ on $[0,.16]$. For instance use $w\ge .1941-(ks)^2(.1955)/4$, $c/P>.5865/.37001$ and the alternating exponential series for $1-e^{-w}$. Set
$$
 J(b)= .57b-b^2/2-\frac{k^2}{2}\big(.57 b^3/3-b^4/4\big).
$$
Twice integrating $Z''=-n\nu_z$, using $\nu_z\ge1-k^2s^2/2$ on these two initial intervals and the same bound on its negative part beyond $s_*$, yields
$$
 H-Z(a)\ge .21J(.32)+.05J(.16)-\frac{k^2}{6}(.627-.495)^3>.023 .
$$
Here the third term bounds $\int_{s_*}^a(a-s)n|\min(\nu_z,0)|ds$ using $n\le k$. Therefore $|X|^2\le(1.41-.023)^2+.627^2<1.523^2$. This is a bound for the true immersion in its fixed physical pose over the *whole* exterior. It is strictly inside the radius $6868847718148713/4503599627370496$. A finite Hermite and Fourier disk and any particular compression starting below $1.523$ have separate position definitions and require their own check.
