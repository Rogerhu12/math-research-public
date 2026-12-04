# Tilted material geodesics between the two complete registered rims

Let an oriented $C^2$ isometric annulus have metric $ds^2+p(s)^2du^2$ on $[0,L]\times\mathbb R/(2\pi\mathbb Z)$, with $p>0$ and $p\in C^2$. At both boundary circles prescribe $X$, $T=X_s$, $e=X_u/p$ and hence $N=e\times T$ in the same spatial pose and the same material chart. Take $B>0$ and seek an immersion with both principal curvatures in $[-B,B]$. In the spindle application one may take the necessary upper bound $B=5/H$ from the separation $2H$ of the poles.

**Proposition.** Every longitudinally monotone Clairaut geodesic satisfies the full frame and displacement bound and the Spin bound below. All initial longitudes and all slopes share the same curvature signs on positive-curvature material components and the same relative lift of the two prescribed frames.

For $|c|<\min p$, set
$$
a(s)=c/p(s),\quad \mu(s)=\sqrt{1-a(s)^2},\quad
U_c(s)=\int_0^s\frac{c}{p^2\mu}\,ds,\qquad
\tau_c(s)=\int_0^s\frac{ds}{\mu}.
$$
The curve $(s,u+U_c(s))$ has unit tangent $T_c=\mu T+a e$ in arclength $\tau_c$. Indeed the angular momentum $p^2du/d\tau=c$ and unit speed give the two geodesic equations. In particular $d^2s/d\tau^2=c^2p'/p^3$. Its oriented orthogonal tangent $E_c=\mu e-aT$ is also intrinsically parallel. With $F=(e,T,N)$ and $\beta=\arcsin a$ its spatial frame is $F_c=F R_z(-\beta)$. Let $Q_0,Q_1$ and $F_{c,0},F_{c,1}$ be the positions and frames at the original left label $u$ and right label $u+U_c(L)$.

Write $K=-p''/p$. A shape with norm at most $B$ requires $|K|\le B^2$. On each component of $K>0$, connected across the entire material circle, choose the common sign $\sigma$ of the definite shape operator relative to $N$. Put
$$
h=\sigma(B+K/B)/2,\qquad d=(B-K/B)/2 .
$$
On $K\le0$ put $h=0,d=B$. One may also use this latter pair on a positive component whose sign one elects to leave untested. For every unit geodesic tangent $T_c$, the row of the shape operator satisfies
$$
(II(T_c,T_c)-h)^2+II(E_c,T_c)^2\le d^2.
$$
This follows from the spectrum of $S-hI$ even when the geodesic crosses an inflection of a particular mirror curve. In the actual Darboux frame the body angular velocity has first two components $II(T_c,T_c),-II(E_c,T_c)$ and zero third component. No turning contribution from $d\beta/ds$ remains in this parallel frame.

Use physical time $d\tau=ds/\mu$. Define $R(\tau)=R_x(\int_0^\tau h\,d\tau)$, $P(\tau)=\int_0^\tau R(t)e_2\,dt$, $W=\int d\,d\tau$ and the $d\,d\tau/W$ mean $\bar P$ and variance $V$ of $P$. Both endpoints in these expressions are taken along the same geodesic. With $G_0=F_{c,0}$, $G_1=F_{c,1}R(\tau_L)^T$, $A=G_1-G_0$ and $C=Q_1-Q_0-G_1 P(\tau_L)$, the necessary tests are
$$
|Q_1-Q_0|\le\tau_L,\qquad
\left\|\left[A,\;(C+A\bar P)/\sqrt V\right]\right\|_{\rm op}\le W,\qquad
d_{\operatorname{Spin}}(\widetilde G_0,\widetilde G_1)\le W .
$$
The Spin distance here is twice the angular distance on the unit quaternions. For $W>0$, $V>0$ whenever the budget is positive on a nonempty interval, since $|P'|=1$. At $W=0$ the exact conditions are $A=C=0$ with the prescribed lifts agreeing. To see the joint inequality, $G=F_cR^T$ has $\|G'\|_{\rm op}\le d$, $X'=G P'$ and $C=-\int G'P$. Thus $A=\int G'$ and the last column is $-\int G'(P-\bar P)/\sqrt V$. Against any unit vector in the three-plus-one dimensional domain, weighted Cauchy–Schwarz uses the mean-zero identity and $\int d|P-\bar P|^2/W=V$. Integrating the angular speed on the double cover gives the third test. This is the full-meridian argument applied after a change of path and a change of both end frames. [Registered meridian frame and displacement theorem](R938-the-same-two-hard-rims-control-the-full-frame-and-displacement-of-every-registered-meridian.md)

For continuous lifts $q_i:\mathbb R\to\operatorname{Spin}(3)$ of the hard frames, $q_i(u+2\pi)=w_iq_i(u)$ with $w_i\in\{1,-1\}$. A real annulus homotopy requires $w_0=w_1$. The relative quaternion obtained before canceling the reference rotation is
$$
q_z(\beta_0)q_0(u)^{-1}q_1(u+U_c(L))q_z(-\beta_1).
$$
The continuous lift of $R(\tau_L)^T$ multiplies this expression on the right. The relative sign is a single constant on the connected parameter cylinder $(u,c)$, since the tangent angle $\beta$ stays on one branch and both end curves move continuously. The fixed choice on $c=0$ selects this constant when such a choice has been established for the same end poses and curvature assignment. Otherwise test both global signs. An exclusion needs a violating pair $(u,c)$ for every remaining common choice of signs and lift. One may retain all signs even when some have already been identified by a prescribed end collar.

**Exact registered offsets.** The variation of the arrival angle is
$$
\frac{d U_c(L)}{dc}=\int_0^L\frac{ds}{p^2(1-c^2/p^2)^{3/2}}>0 .
$$
Consequently each angular offset $2\pi k/n$ in its range comes from exactly one slope. On an equally spaced $n$-point rim the right position and frame can then be read at the existing index $(j+k)\bmod n$. Its lifted quaternion must additionally be multiplied by $w_1^{\lfloor(j+k)/n\rfloor}$. This makes a test at a nonzero slope possible using two certified rows of existing original labels. Enclose the selected root on a compact interval $|c|<\min p$ before propagating the curvature clock. The travel, signed reference and covariance may all be enclosed on the same root bracket. Substituting a rounded arrival label would introduce a different endpoint error. The tests constrain all interior realizations of the prescribed metric and two rims. They give neither the interior position nor sufficient conditions for an embedded surface.
