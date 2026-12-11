# R1866. The area of a single quintic shoulder is too large for the raised saddle sphere

## Result

Consider the full flat belt of circumference $26.16$ and width $2.08$ from [R1777](R1777-four-alternating-cylindrical-turns-give-an-exact-closed-flat-belt-with-a-large-change-of-radius.md), both true saddle disks of radius $R=1.2$ from [R1799](R1799-two-wide-isometric-saddle-disks-on-a-closed-four-turn-sphere.md), and two annular shoulders closing this sphere. On each shoulder separately use the oblique coordinates
$$
 g=(ds-L'(q)dq)^2+w(s,q)^2dq^2,\qquad
 0\le s\le L(q),\quad q\in\mathbb R/(2\pi\mathbb Z).
$$
Here $q$ measures uniform arclength angle on the belt rim. Require $9.8\le L\le10.2$ and $|L'|<a=26.16/(2\pi)$. The inner end reaches the disk normally with arbitrary smooth orientation-preserving degree-one angular clock $\psi$. The two functions $L$ and the two clocks can all differ. Disk yaw is unrestricted.

Let $p$ be the single quintic Hermite interpolant in $s$ of the two true width jets through order two derived below. Even allowing **any** perturbation
$$
 w=p+e,\qquad |e|\le.035,\qquad w>0 ,
$$
the total target area exceeds $491$. An initial embedded sphere with the given belt and reach at least one tenth its diameter has area below $449$. In particular no registration gives a relative metric operator error at most one part per million. The estimate uses positivity of the width at the halfway point and does not require any curvature bound on the proposed metric.

The obstruction applies, for example, to $L=10-.2\cos(2q)$ with a single quintic and small interior controls. Replacing the single polynomial by two independent halves with a narrow intermediate section changes the area integral and is outside the exclusion.

## Physical area available at the initial time

Put $\tau=D_0/10$. The actual unit-curvature turn of the hard belt implies $\tau\le1$. Apply the two-sided tube identity and isodiametric inequality of [R1526](R1526-initial-diameter-and-reach-bound-the-genus.md) in genus zero, letting the open tube radius increase to $\tau$. If the initial area is $A_0$ then
$$
 2\tau A_0+\tfrac{8\pi}3\tau^3
 \le \tfrac\pi6(12\tau)^3,\qquad
 A_0\le\tfrac{428\pi}{3}\tau^2<449 .
$$
Here the result of R1526 supplies the geometric upper bound. The new issue is a lower bound for the entire proposed metric in spite of arbitrary changes in incidence and angular speed.

## The two true jets

Use the variable $y=s-L(q)$. Then $g=dy^2+w(y+L(q),q)^2dq^2$, and the area form in the original coordinates is $w\,ds\,dq$. The orthonormal frame $(T,V)$ along the geodesics has $T=\partial_y$, $V=w^{-1}\partial_q|_y$. The frame turns at rate $w_s$ along a curve parameterized by $q$, because $\nabla_{\partial_q|_y}T=w_s V$ and $\nabla_T T=0$. Set
$$
 \theta=\arcsin(L'/a),\qquad v=R\psi'>0.
$$
The belt tangent in this frame is $(-\sin\theta,\cos\theta)$. Its intrinsic turn is zero, so $w_s(0,q)=-\theta'$. The area density at the rim is $a\cos\theta$, and its second $s$ derivative vanishes because $K=-w_{ss}/w$ there and the belt is flat. Thus the outer jet is
$$
 (w_0,d_0,b_0)=(a\cos\theta,-\theta',0).
$$

At the disk rim the coordinates arrive normally. With $k=1/36$ the true disk metric is $(1-k\rho^2)d\rho^2+\rho^2d\psi^2$. The inward derivatives are $\rho_s=-(1-k\rho^2)^{-1/2}$ and $\rho_{ss}=k\rho/(1-k\rho^2)^2$. This gives
$$
 (w_1,d_1,b_1)=
 \left(v,-\frac{v}{R\sqrt{1-kR^2}},\frac{kv}{(1-kR^2)^2}\right).
$$
In particular $|d_1|<.851v$, $0<b_1<.031v$, $\int v\,dq=2\pi R$ and $\int |d_1|\,dq>2\pi$. These formulas specify the interpolant. The lower bound below even permits the added perturbation without imposing extra endpoint conditions on it.

## A positivity estimate independent of the derivatives of the clock

The six degree-five Bernstein coefficients of $p$ in $s/L$ are
$$
 w_0,\quad w_0+Ld_0/5,\quad w_0+2Ld_0/5,\quad
 v-2Ld_1/5+L^2b_1/20,\quad v-Ld_1/5,\quad v .
$$
Hence
$$
 p(L/2)=\tfrac12(w_0+v)+\tfrac{5L}{32}(d_0-d_1)+\tfrac{L^2}{64}b_1 .
$$
Use $p(L/2)>-.035$ and write $d_0^-=\max(0,-d_0)$. Then
$$
 d_0^-\le
 \frac{16}{5L}(w_0+v)+|d_1|+\frac L{10} b_1+
 \frac{32(.035)}{5L}
 <.327a+1.211v+.023 .
$$
Integration gives $\int d_0^-\,dq<18$. Periodicity also gives $\int d_0\,dq=0$. This controls the possible loss from tilting the geodesics even when $L'$ is large on a small set.

In fact let $m=9.8,M=10.2$. Integration by parts gives
$$
 0\le J=\int L L'\theta\,dq=\tfrac12\int L^2 d_0\,dq
 =\tfrac12\int (L^2-M^2)d_0\,dq <72,
$$
using $(M^2-m^2)/2=4$. For $|\theta|<\pi/2$, convexity of $\tan u$ on $[0,\pi/4]$ gives $\tan(|\theta|/2)\le 2|\theta|/\pi$. Thus $1-\cos\theta\le2\theta\sin\theta/\pi$. Combining this pointwise inequality with $L'=a\sin\theta$ yields
$$
 \int\left(\frac{Lw_0}2+\frac{L^2d_0}{10}\right)dq
 \ge\frac a2\int L\,dq-\left(\frac1\pi-\frac15\right)J
 >13.08m-.119(72). \tag{1}
$$
The derivative term in (1) is important. Estimating $w_0$ just by its minimum would give no such bound for general periodic incidence.

## Whole metric area

Integrating the Bernstein polynomial gives
$$
 \int_0^L p\,ds=
 L(w_0+v)/2+L^2(d_0-d_1)/10+L^3b_1/120 .
$$
Apply (1), keep the positive arrival derivative contribution and drop the nonnegative final second-derivative term. Each shoulder has area greater than
$$
 13.08m-.119(72)+\pi Rm+
 \frac{2\pi m^2}{10}-.035(2\pi M)>214 .
$$
The last strict comparison already follows from $3.1415<\pi<3.142$. The belt has area $26.16(2.08)>54.4$. Each disk has area at least $\pi R^2\sqrt{1-kR^2}>4.4$. Thus the closed target area $A_g$ exceeds $2(214)+54.4+8.8>491$.

If a physical first fundamental form has relative operator error $\epsilon<1$ from $g$ under any material identification, both relative eigenvalues are at least $1-\epsilon$. The actual area is at least $(1-\epsilon)A_g$. This and $A_0<449$ force $\epsilon>1-449/491$. The same calculation rules out exact isometry. It makes no claim against a different transverse profile or against the actual hard pieces with unrestricted free geometry.
