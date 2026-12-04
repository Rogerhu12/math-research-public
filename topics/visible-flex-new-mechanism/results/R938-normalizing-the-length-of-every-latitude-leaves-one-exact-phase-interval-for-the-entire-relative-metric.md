# Normalizing the length of every spatial latitude leaves one exact interval for the angular phase

**Proved.** For a fixed regular foliation of an immersed annulus, the angular coordinate with constant physical speed on each leaf is unique up to a single phase per leaf. Its complete first fundamental form, including shear, follows from integrals of a single Cartesian position. A scalar interval and an endpoint integral decide the two-sided relative metric tolerance in this class. If the target radius is also chosen as the observed circumference divided by $2\pi$, the free radial lapse and the angular phase satisfy convex inequalities.

## The genuine material chart

Let $X(s,u)$ be a $C^2$ immersion on a compact annulus, with $u$ increasing around each marked leaf and $s$ increasing from one registered rim to the other. Set
$$
v=|X_u|,\quad e=X_u/v,\quad T=X_s,\quad a=T\cdot e,\quad
m=|T-ae|,\quad
J(s,u)=\int_0^u v(s,w)\,dw,\quad p(s)=J(s,2\pi)/(2\pi).
$$
Both $m$ and $v$ are positive. The lift $\theta=J/p+\beta(s)$ has $\theta_u=v/p>0$ and increases by $2\pi$ in one period. Conversely any oriented coordinate giving constant speed around this same whole leaf has this form. In coordinates $(s,\theta)$ the angular column is $p e$ and the radial column is $T-ae+he$, where
$$
h=A-p\beta',\qquad A=a-J_s+J\,p'/p. \tag{1}
$$
The terms $A,m$ are evaluated at the inverse $u(s,\theta)$. In particular, the metric is $(m^2+h^2)ds^2+2ph\,ds\,d\theta+p^2d\theta^2$.

These coordinates really are $C^2$ if $\beta$ is $C^2$. One has $J_s=\int_0^u e\cdot X_{su}$, and already at the stated regularity
$$
 J_{ss}=[e\cdot X_{ss}]_0^u+
 \int_0^u\left(\frac{|X_{su}-e(e\cdot X_{su})|^2}{v}-e_u\cdot X_{ss}\right)\,dw. \tag{2}
$$
For smooth maps, differentiate twice and integrate the $X_{ssu}$ term by parts. Local smooth approximation in $C^2$, preserving a uniform lower bound for $v$, gives uniform convergence of all the terms on the right and of the first derivatives. The mixed and pure angular derivatives follow directly from $J_u=v$. Apply the inverse function theorem and periodicity.

There is a geometric second formula for (1). Write $k=\partial_\ell e=e_u/v$, $c=P'/P$ for any positive $C^1$ test radius $P$, $b=c+T\cdot k$, and $\bar b=\int vb/\int v$. Since $v_s=a_u-vT\cdot k$,
$$
 (\log(p/P))'=-\bar b,\qquad
 A(s,u)=a(s,0)+\int_0^u v(b-\bar b)\,dw.                      \tag{3}
$$
Thus the fluctuation of $A$ is independent of the choice of $P$ and involves no derivative of $b$. The related [orthogonal-velocity gauge](R938-two-physical-latitude-fields-and-their-true-periodic-transport-give-one-fixed-metric-with-an-explicit-whole-angle-error.md) sets shear to zero and transports the angular speed along characteristics. The [single spatial latitude calculation](R938-the-space-curve-of-one-material-latitude-forces-a-whole-ring-curvature-budget.md) determines its compatible transverse tangent when it is an exact material circle.

## Both eigenvalues at once

Prescribe $g=\lambda(s)^2 ds^2+P(s)^2d\theta^2$ with positive continuous coefficients and $0<\varepsilon<1$. Write $l=1-\varepsilon$, $r=1+\varepsilon$, $M=m^2/\lambda^2$, and $G=p^2/P^2$. A necessary and sufficient pointwise condition is $l\le M,G\le r$ and $|h|\le w$, where
$$
 w=\lambda\sqrt{\min\{(M-l)(G-l)/l,\ (r-M)(r-G)/r\}}.       \tag{4}
$$
Indeed the normalized Gram matrix has diagonal entries $M+h^2/\lambda^2,G$ and off-diagonal entry $(h/\lambda)\sqrt G$. Its two shifted determinants give (4). The bounds on $G$ follow by testing the angular direction, and those on $M$ follow by applying the same comparison to the inverse Gram matrix. If $G$ meets a bound, (4) forces $h=0$ there; the diagonal comparison then suffices.

For each $s$ the complete allowed interval for $\beta'$ is
$$
 L(s)=\max_u(A-w)/p,\qquad U(s)=\min_u(A+w)/p.                \tag{5}
$$
Choose the unwrapped phase difference $\Delta$ prescribed by the end registrations. Phase windings, if allowed, are tested at their respective $\Delta+2\pi j$. A $C^1$ phase satisfying the tolerance and both end values exists precisely when $L\le U$ pointwise and $\int L\le\Delta\le\int U$. Indeed any constant convex mixture of these continuous endpoints is a continuous derivative, and its integral ranges through the entire required interval. A uniform strict margin gives a smooth choice with the same integral by approximation and a small smooth interior correction. At equality this argument supplies a $C^1$ phase. For exact matching on prescribed open collars, the original hard angles must already have constant speed there and the chosen phase must equal the prescribed phase throughout those collars. Remove their integrals and apply (5) in the free interval with matching boundary derivatives; strict free slack allows smooth joins when the prescribed collars have a compatible extension. A phase difference alone does not fix the full hard two-jet.

## Free radial speed at the true circumference

Set $P=p$ while keeping the same leaf foliation, and let $f=\lambda^2,\ z=p\beta'$. The exact pair of spectral constraints becomes
$$
 \frac{m^2}{1+\varepsilon}+\frac{(A-z)^2}{\varepsilon}\le f
 \le \frac{m^2}{1-\varepsilon}-\frac{(A-z)^2}{\varepsilon}.    \tag{6}
$$
The lower and upper inequalities define a convex set in $(f,z)$. Eliminating $f$ yields, for each ordered pair $i,j$ of labels on the same leaf,
$$
 \left(z-\frac{A_i+A_j}{2}\right)^2
 \le \frac{\varepsilon}{2}
 \left(\frac{m_j^2}{1-\varepsilon}-\frac{m_i^2}{1+\varepsilon}\right)
 -\frac{(A_i-A_j)^2}{4}.                                      \tag{7}
$$
A negative right side excludes this choice of foliation and $P=p$ at that tolerance. Intersect the intervals for all ordered pairs, divide by $p$, then apply the same endpoint integral as in (5). The maximum of the lower bounds for $f$ and minimum of its upper bounds are continuous, so choosing any continuous value between them gives a positive lapse. Prescribed endpoint jets, curvature of the chosen reference and its integration into the remaining hard surface are additional conditions. At exact equality of metrics, independently of this small-error construction, the necessary and sufficient free-foliation-speed conditions are $m$ independent of angle, $p=P$, and $A=p\beta'$ independent of angle with the prescribed end integral. They apply to this family of leaves. Changing the physical leaves or the physical surface gives a different problem.

All identities and equivalences above concern the metric. Reach and two ordered balls continue to depend on the actual spatial shape. An optimized new $p,\lambda,\beta$ defines a new registered reference. Any refinement claiming the same reference must keep those functions fixed.
