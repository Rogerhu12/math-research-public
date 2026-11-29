# R886. A noncharacteristic Enneper sector forced by the metric for every C² immersion

## 1. The part of the annulus that is prescribed

Use the material chart \(\zeta=x+iy\) with the Enneper metric \(g=(1+x^2+y^2)^2(dx^2+dy^2)\). The hard disk \(|\zeta|\le T=3/4\) is the actual world
$$
 F_E=(x-x^3/3+xy^2,\ y+x^2y-y^3/3,\ x^2-y^2).
$$
Assume this same marked metric holds through \(\rho=4/5\), where \(\rho=|\zeta|\). Only the world on the smaller hard disk is prescribed. In the arclength/radius convention the required extra length is \(1921/24000<7/64\). Indeed \(d\ell=(1+\rho^2)d\rho\), \(D_E=\rho(1+\rho^2)\), and the angular mark here is the one registered on the hard disk. A metric specified in those coordinates through that length pulls back to the stated conformal metric. An additional identification by a varying angle requires transforming the full metric and fixed marked chart.

Every \(C^2\) isometric immersion of this region that agrees with the hard world agrees with the Enneper world, including its oriented unit normal, on the closed material triangle
$$
 {\cal T}=\{7/10\le y\le4/5,\quad |x|\le2(4/5-y)\}.                  \tag{1}
$$
Its base and an open neighborhood of the base lie inside the hard disk: the maximum squared norm there on the base is \( (7/10)^2+(1/5)^2=53/100<9/16\). On each parallel section the maximum squared radius is \(y^2+4(4/5-y)^2\). Convexity bounds it by the larger of its values at the two endpoints of the interval, namely \(16/25\). Thus no part of this assertion uses metric data from outside the specified region. Other angular sectors can have different second fundamental forms. In particular the assertion does not make the diagonal characteristic directions into a spacelike initial curve.

## 2. Two weak conservation laws in a strictly increasing spatial coordinate

Let \(u=\log(1+x^2+y^2)\). With the normal induced by the ordered coordinates \((x,y)\), write \((L,M,N)=(II_{xx},II_{xy},II_{yy})\). The fundamental forms of any \(C^2\) isometric immersion satisfy
$$
 LN-M^2=-4,\qquad
 L_y=M_x+S_1,\qquad M_y=N_x+S_2,\qquad
 S_1=u_y(L+N),\quad S_2=-u_x(L+N).                                  \tag{2}
$$
Here the first equality is between continuous functions and the last two differential equalities are in distributions. To justify this regularity, write the Gauss–Weingarten equations in the \(C^1\) frame \((F_x,F_y,\nu)\). Its first derivatives are continuous, with tangential coefficients given by the smooth Christoffel symbols of \(g\) and the remaining coefficients linear in \(L,M,N\). Commute the two distribution derivatives of the frame, using the product rule against \(C^1\) coefficients. The normal components give the two Codazzi equations. The tangential curvature component is algebraic in \(L,M,N\) and equals \(K\det g=-4\) since \(\Delta u=4/(1+x^2+y^2)^2\). Equivalently the frame connection is continuous and its distribution curvature plus the ordinary matrix product of its two components vanishes. No derivative of \(II\) is assumed to be a function. Direct substitution of \(F_E\), with normal \((-2x,2y,1-x^2-y^2)/(1+x^2+y^2)\), gives \((2,0,-2)\).

Work first on an initial portion of (1) where \(L>0\). It exists by continuity on the compact base. Write
$$
 B(x,y)=\int_0^x S_1(t,y)\,dt,\qquad
 \xi(x,y)=\int_0^x L(t,y)\,dt+\int_{7/10}^y M(0,t)\,dt .
$$
The first balance law, integrated on rectangles in the available domain, implies \(\xi_x=L,\ \xi_y=M+B\). This follows for continuous data by integrating against smooth approximations of the rectangle indicators. Local rectangles give the same formulas up to the lateral edges by continuity. Hence \((\xi,y)\) is a \(C^1\) change of coordinates, \(v=1/L>0,\ w=M/L\), and
$$
 dx=v\,d\xi-(w+Bv)\,dy,\qquad B_\xi=vS_1 .
$$
Spatial differentiation of \(B\) is continuous even when \(L,M,N\) have no differentiable traces. From this exact one-form \(dx\) and the second equation of (2), written for \(M\,dx+N\,dy\), one obtains
$$
 v_y=-(w+Bv)_\xi,\qquad
 w_y=-(4v+Bw)_\xi+vS_2 .                                             \tag{3}
$$
In detail \(M\,dx+N\,dy=w\,d\xi-(4v+Bw)\,dy\), and its exterior derivative is \(-S_2\,dx\wedge dy=-vS_2\,d\xi\wedge dy\). All forms and sources are continuous. The weak identity is invariant under the \(C^1\) change of variables by pulling back compactly supported \(C^1\) scalar tests, which are admissible by smooth approximation.

## 3. Characteristics and the closed triangular domain

Define \(R_\pm=w\pm2v\). Their equations in conservative form are
$$
 \partial_y R_\pm+\partial_\xi[(B\pm2)R_\pm]=vS_2 .
$$
On compact substrips each real speed \(b_\pm=B\pm2\) is continuous in time and has continuous bounded \(\xi\)-derivative. Its ordinary characteristic flow \(\xi=\Phi(z,y)\) exists uniquely and has spatial derivative \(J>0\) satisfying \(J_y=(B_\xi\circ\Phi)J\). For continuous solutions of the displayed conservation law, the product \(R_\pm(\Phi(z,y),y)J(z,y)\) has distribution time derivative \((vS_2)(\Phi(z,y),y)J(z,y)\). One can obtain this identity without differentiating \(J\) in space: test the weak balance on a strip between the flow curves of two nearby initial labels, integrate in time, then shrink that label interval. The boundary fluxes cancel because their speeds are \(b_\pm\). The resulting identities extend to each characteristic by continuity. Consequently
$$
 \frac{dR_\pm}{dy}
 =vS_2-B_\xi R_\pm
 =-(u_x+u_yR_\pm)(1+R_+R_-) .                                       \tag{4}
$$
The common factor follows from \(v(L+N)=1+w^2-4v^2\). The corresponding physical \((x,y)\) slopes are \(-w\pm2v=(-M\pm2)/L\).

For precision, start with the neighborhood \(|R_+-1|,|R_-+1|<1/4\) of the base data, with \(L>0\). In that neighborhood \(3/8<v<5/8\), each physical speed has magnitude at most \(5/4<2\), and the absolute value in (4) is bounded by \(C\max(|R_+-1|,|R_-+1|)\) for a finite uniform \(C\). Through any point of a section at height \(y\), follow the two characteristics backwards. The triangle width increases by \(2(y-s)\) on returning to a lower section \(s\), while the displacement in \(x\) increases by at most \(5(y-s)/4\). Thus they stay in the available triangle back to its base. The statement for an initial point on a side follows by inward approximation. Its lower and upper intersections with compact strips of \(L>0\) stay regular, so the characteristic argument needs no exterior continuation of any unknown field.

Let \(m(y)\) be the maximum of both absolute deviations on the closed horizontal section. Equations (4) and the base values imply \(m(y)\le C\int_{7/10}^y m(s)\,ds\) as long as this neighborhood persists. Hence \(m=0\). A first-exit argument on the compact sections extends this equality to every \(y<4/5\); at a possible endpoint its exact limiting values give \(v=1/2\) and \(L=2\), allowing another neighborhood. The vertex follows by continuity. Thus \(L=2,M=0,N=-2\) on (1). With the same first fundamental form, the two frames obey the same linear Gauss–Weingarten system with continuous coefficients. Starting from their identical hard-disk frames, its ordinary differential equations along a vertical segment determine both frames uniquely. Each such segment from the base stays inside the triangle. Integrating \(F_y\) along it gives equality of positions as well.

## 4. Consequence for the actual stationary bottom

At the terminal material point \((0,4/5)\), the now forced world has horizontal radius \(236/375\), height \(-16/25\), and \(|\nu_z|=9/41\). Keep the registered R860 static configuration with bottom \(z_b=-\operatorname{fl}(.81)\) and outer marked radius \(\operatorname{fl}(1.05)\). For the two radii \(r=.063\) and \(r=.06115\), both possible projections of the shifted tangent-ball center belong to the actual unmarked connected flat patch: their radii are in \([236/375-.063,236/375+.063]\subset(1/4,.828)\). R882 requires \(q_z-z_b\ge r(3-9/41)\) in any compact embedded closed \(C^2\) extension of reach at least \(r\). Here the left side is below \(.170001\), whereas even \(.06115(114/41)>.170001\). In particular the reach is below \(.06115\). The target \(0.03D_{\rm ref}\) exceeds \(.063\) because the two fixed rim points have distance \(2\operatorname{fl}(1.05)>2.10\).

This application prescribes only the intrinsic Enneper continuation and the original hard disk, then proves the required piece of its world by (2)–(4). A nonaxisymmetric change outside the triangle cannot change that forced pair. The original R860 finite targets were not assumed to contain this extended open Enneper collar, and the R877 material that changes earlier is a different input. An earlier change of metric, a genuinely displaced stationary bottom, or a different hard disk requires a new physical comparison on that input.

## 5. A radial metric with controlled variation of its negative curvature

Here is a quantitative application to a family of genuinely different metrics. Retain the same hard world, physical bottom and horizontal marks from §4. In the material disk through \(\rho=4/5\), let \(g=e^{2u(\rho)}(dx^2+dy^2)\) agree with the hard metric through \(T\). Assume its Gauss curvature is negative and that
$$
 k(\rho)=e^{2u(\rho)}\sqrt{-K(\rho)}>0,\qquad
 k\in C^1,\qquad \int_{3/4}^{4/5}|k'(\rho)|\,d\rho\le .14 .         \tag{5}
$$
Only the metric needs the indicated derivatives; the unknown isometric immersion may be \(C^2\). In warped arclength form \(d\ell^2+D(\ell)^2d\phi^2\), use \(d\log\rho=d\ell/D,\ \rho(0)=3/4,\ e^u=D/\rho,\ K=-D''/D\). The variation integral in (5) is unchanged by this increasing radial substitution. In particular on \(D''>0\) it is the integral of
$
 \left|\frac{dk}{d\ell}\right|
 = k\,\frac{|D D'''+(3D'-4)D''|}{2DD''}.
$
All derivatives here are with respect to true material arclength. The R867 hard-rim condition makes the numerator vanish at that one rim in its stated regularity class. The variation test uses the whole interval. The existence of the marked collar up to \(\rho=4/5\) is a hypothesis; for a different metric its arclength to that mark must be evaluated on its own data.

Here \(k(T)=2\), \(1.86\le k\le2.14\), and \(LN-M^2=-k^2\). Formula (3) for \(w\) has \(k^2v\) in place of \(4v\). Set \(R_s=w+s k v\), \(s=\pm1\). In the same \((\xi,y)\) coordinates its conservation law and characteristic equation become
$$
 \begin{split}
 (R_s)_y+\partial_\xi[(B+sk)R_s]&=v(S_2+s k_y),\\
 \frac{dR_s}{dy}
 &=-(u_x+u_y R_s)(1+R_+R_-)+s v(k_y-k_x R_s).
 \end{split}                                                        \tag{5a}
$$
The \(k_x,k_y\) on the right are the partial derivatives in the original material chart. In fact \(k_\xi=vk_x\) and \((\partial_y k)_\xi=k_y-(w+Bv)k_x\), which cancels the term involving \(w+Bv\) in the source of the conservative equation. Also \(v(L+N)=1+R_+R_-\). The speed \(B+sk\) has continuous spatial derivative \(vS_1+svk_x\). Thus the weak-flow proof from §3 applies, with physical slope \(-R_{-s}\).

Use the smaller closed triangle \( .74\le y\le .80,\ |x|\le1.4(.80-y)\). Its base radius squared is at most \(.74^2+.084^2<.75^2\), and convexity again bounds its full radius by \(.8\). Since \((\rho u')'=\rho k^2e^{-2u}\), \(u\) is increasing on \([.75,.80]\). There \(e^{-u}\le.64\), and
$$
 .9=\frac{.72}{.8}\le u'(\rho)\le
 \frac{.72+.8(.05)(2.14)^2(.64)^2}{.75}<1.061 .
$$
The Enneper logarithmic scale \(u_E=\log(1+\rho^2)\) has derivative in \([.96,.976]\) on that interval. Consequently \(|u-u_E|<.0051\). The bound \(|\nabla u|\le1.061\) also holds in the part of the triangle in the hard disk.

While both \(R_s\) are within \(.3\) of \(s\), their physical speeds are at most \(1.3<1.4\), and \(v\le1.3/1.86\). Each of the two backward characteristic curves stays in the triangle. Along each in the forward direction
$$
 \frac{d\rho}{dy}=\frac{y+x(dx/dy)}{\rho}
 \ge\frac{.74-.084(1.3)}{.80}>.788 .
$$
Hence \(\int |k'(\rho)|\,dy\le .14/.788\) along either curve, including portions inside the hard disk where \(k'=0\). With \(m(y)=\sup_{x,s}|R_s-s|\) on its section, the first term in the second line of (5a) has magnitude at most \(1.061\sqrt{1+1.3^2}(2+.3)m<4.03m\). The second term is at most \((1.3/1.86)\sqrt{1+1.3^2}|k'|<1.15|k'|\). Integrating from the hard base gives
$$
 m(y)\le 4.03\int_{.74}^y m(s)\,ds+\frac{1.15(.14)}{.788},
 \qquad
 m(y)\le \frac{1.15(.14)}{.788}e^{4.03(.06)}<.262 .
$$
This improves \(.3\) and keeps \(L>0\) by \(L=2k/(R_+-R_-)\). The same first-exit argument covers the whole triangle.

The true frame and world now have a quantitative estimate at the low axis. We have \(|w|\le .262\), \(|k v-1|\le .262\), and
$$
 |M|\le\frac{2.14(.262)}{1-.262}<.761,\qquad
 |N+2|\le .14+2.14(.262)+.761(.262)<.902
$$
by \(M=w/v,\ N=-k^2 v+Mw\). In the orthonormal frame \((e^{-u}F_x,e^{-u}F_y,\nu)\) the skew frame generator along \(x=0\) has components \(u_x=0,e^{-u}M,e^{-u}N\). The reference generator has components \(0,0,-2e^{-u_E}\). Their operator-norm difference for \(.75\le y\le.80\) is at most
$$
 .64\sqrt{.761^2+.902^2}+2(.64)(e^{.0051}-1)<.764 .
$$
Both frames start equal at \(y=.75\). Orthogonal transport on both sides of their difference bounds its operator norm at \(y=.75+h\) by \(.764h\). Integrating \(F_y=e^u e_2\) and using \(e^{u_E}\le1.64\) yields at \(h=.05\)
$$
 |\nu-\nu_E|\le .764(.05)=.0382,\qquad
 |F-F_E|\le1.64(e^{.0051}-1)(.05)+1.64(.764)(.05)^2/2<.002 .
$$
In particular \(q\) lies above the actual bottom and the possible projected centers for \(r=.063\) remain inside the unmarked flat patch. Equation (3) of R882 would require
$$
 (q_z-q_{E,z})+.063\,|(\nu-\nu_E)_z|
 \ge .063(114/41)-(q_{E,z}-z_b)>.00516 .
$$
The two true estimates bound the left side above by \(.002+.063(.0382)<.00441\). This excludes relative reach \(.03D_{\rm ref}\) for every metric satisfying (5) with the stated hard shapes. It is a test on the metric itself. To apply it to a particular design one needs its true marked radial extent, sign and total-variation bound. An earlier parabolic latitude, a larger curvature variation, or a different bottom removes this particular exclusion and still requires the full original geometric checks.
