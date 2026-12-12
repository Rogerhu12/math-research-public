# One fixed signed principal curvature forces an open patch of the charged peak to be round

**Proved.** On the [superlacunary equilibrium sphere](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md), suppose that on a connected open set $U$ one principal curvature of $dN$ is $\sigma k$ a.e., $k=1/R$, with a fixed sign $\sigma$. Then $U$ lies on a single sphere of radius $R$. In this assertion the other curvature can range through the **entire closed** interval $[-k,k]$. This removes the gap in the [earlier strip exclusion](./R940-the-saturated-equilibrium-has-no-patch-with-one-fixed-active-sign-and-a-uniform-gap-in-the-other-curvature.md). It includes the possibility of dense spherical portions and opposite extremal pressure on sets of zero area.

## The center coordinate and the opposite pressure

Suppose $C=X-\sigma RN$ is nonconstant. We can choose a graph disk away from the mirrors and net with $C$ still nonconstant, since its derivative is nonzero on a set of positive area in $U$. Take the [completed strip](./R940-a-nonconstant-center-strip-even-through-dense-open-spherical-cells.md) in this disk, with the notation
$$
  Y=C(s)+R n,\qquad n=u(s)\cos t+v(s)\sin t,\qquad N=\sigma n .
$$
The frame is Lipschitz. Up to the choice of sign put $w=\pm u\times v$, with $D=w\cdot Y_s>0$ a.e. The sign may be chosen consistently by orientation of the bi-Lipschitz chart. The strip area density is $J=RD$, with $D$ bounded above and away from zero. As $Y_s$ is tangent a.e., $n\cdot C'=0$ for almost all angles and hence all angles for a.e. $s$. Thus
$$
 C'=c(s)w,\qquad D=c+A(s)\cos t+B(s)\sin t,\qquad
 \lambda=\sigma k(1-c/D).
 \tag{1}
$$
Indeed $Y_t$ is a $\sigma k$ principal direction and $dC$ multiplies the transverse unit tangent $w$ by $1-\sigma R\lambda$. Here $A,B$ are bounded and $\lambda$ is the transverse curvature. Thus $0\le c\le2D$. The bounds on $D$ and this inequality hold for **all** angles for a.e. $s$. Use a small angle interval of length less than $\pi$ and shrink transversally with center variation retained so that $e\cdot w>1/2$ for a constant unit vector $e$. The scalar
$$
                           z(s)=e\cdot C(s)
$$
is Lipschitz nondecreasing and nonconstant. It may have plateaus.

Write $V_0$ for the unit **spatial** direction of a focal tag, and use the sign convention of the [separated variation formula](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md). The center $C$ corresponds to $\epsilon=-\sigma$. Call the other tags, $\epsilon=\sigma$, opposite. On almost every opposite tag $V_0=\pm w$. This follows from directional calibration, since the continuous angular principal line has the wrong extreme eigenvalue for such tags and the difference there is $2k$. Moreover for transverse parameters at Lebesgue points of $c,A,B$, opposite tags must satisfy
$$
                              2D(s,t)=c(s).                         \tag{2}
$$
In fact the averages of the transverse curvature over shrinking disks centered at these parameters tend to the expression in (1), uniformly in interior $t$ on compact subintervals. This uses the bi-Lipschitz strip and $D$ bounded away from zero. Apply the [mean calibration](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md) along its common almost-everywhere subsequence. We discard only a set of zero tag measure in these assertions. At every good $s$, (2) holds at **at most one interior angle**: the nonnegative trigonometric polynomial $c+2A\cos t+2B\sin t$ can vanish there only at a minimum and cannot vanish identically by $D>0$.

Choose smooth nonnegative spatial cutoffs in two disjoint interior angle windows, supported within the strip and positive on smaller rectangles over the same transverse interval where $z$ varies. Smooth ambient cutoffs exist by embeddedness. For either cutoff $\chi_i$ the projected measure
$$
       \nu_i=z_\#\big(\chi_i(Y)(e\cdot V_0)^2\,\rho|_{\epsilon=\sigma}\big)
$$
has a nonnegative bounded variation density by the separated formula. Except for a null set of scalar $z$ values, the inverse contains at most one $s$ and this $s$ is good: the plateau values are countable and the images of exceptional parameters are null by Lipschitz continuity. Thus the two densities are supported, up to null sets, on disjoint measurable sets, by (2). The angle windows here may be taken with disjoint closures. On an open interval of $z$ values inside the common smaller range, **one of the measures vanishes**. Indeed either the first vanishes already or its regulated density is positive at a continuity point and bounded below on an interval there. Restrict to a still smaller open strip in the corresponding window. Its center still varies, and it has no opposite pressure, since the cutoff there is positive and $|e\cdot V_0|>1/2$ on opposite tags.

## A bound independent of transverse derivatives

Choose a smooth ambient cutoff $\eta$ supported in this last strip. For arbitrary smooth scalar $f$ use
$$
    F(x,n_0)=\eta(x)f(e\cdot(x-\sigma R n_0)),\qquad
    V=F N+\nabla_{S^2,n_0}F
$$
on the position and normal, with reflected copies. On every remaining focal tag the operator of the separated variation formula gives exactly $f(z)\mathcal T\eta$. In its second-order part the derivative direction in the two slots is $(V_0,-\epsilon k V_0)$, which annihilates $x-\sigma R n_0$ for $\epsilon=-\sigma$. The mixed product term therefore vanishes, and the action on the center factor alone is its zero-order term by formula (2) there. This argument includes tags in spherical cells with arbitrary directions.

The net and diameter terms depend only on the normal part here. Diameter chords are normal at both ends. For the off-net variation, the tangential part is $dX(U_0)$ with $U_0$ Lipschitz supported away from the net. Its metric variation is $\mathcal L_{U_0}G$ a.e. and contributes zero after conformal registration. For smooth $U_0$ this follows by precomposition or the conformal linear equation with this very reparametrization as solution. Approximate in $W^{1,1}$ on the fixed off-net support, using the smooth off-diagonal kernels of the [log derivative](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md) and $G\in C^1$. The remaining off-net variation is bounded by the sup norm of the normal part by integration by parts. The image functional $S$ also ignores tangential parts as proved in the separated formula. We obtain
$$
                  |DS[\eta(Y) f(z(s))N]|\le C_\eta\|f\|_\infty .     \tag{3}
$$
Crucially, no derivative of $f$ occurs on the right.

## Oscillations on a compact set of positive transverse measure

Use the choice of a repeated frequency direction $d$ in the [angular stationary phase argument](./R940-the-saturated-equilibrium-has-no-patch-with-one-fixed-active-sign-and-a-uniform-gap-in-the-other-curvature.md), now near a point of positive derivative of $z$ and in the interior of the last strip. In a small rectangle $|d\cdot N|<.7$,
$$
 d\cdot Y=d\cdot C+H(s)\cos(t-t_*(s)),\qquad
 H>h_0>0,\qquad \psi=d\cdot C+H,\qquad |\psi'|\ge h_0
$$
a.e., decreasing $h_0$ as needed. The last bound follows from $|d\cdot w|D(s,t_*)$ as in the cited proof. Take $\eta\ge0$ supported in this rectangle and positive near the maxima for a smaller interval on which $z$ varies.

There is a compact set $E$ of positive length in that interval on which $z$ is bi-Lipschitz and every value has a unique preimage in the strip. Indeed $z'>0$ on a set of positive length. Restrict to a uniform positive lower bound for all sufficiently short secant slopes based at these points, by a countable union, then to a small interval and a compact subset. Strict local increase across each such point and monotonicity give uniqueness. Given any small fixed $\delta>0$, choose a smooth cutoff $0\le\xi\le1$ equal to one on $z(E)$ with
$$
           |\{s:z(s)\in\operatorname{supp}\xi\}\setminus E|<\delta
$$
within the compact interval of the test. This follows by shrinking neighborhoods and uniqueness. Extend $\psi\circ(z|_E)^{-1}$ from $z(E)$ to a Lipschitz function $P$ on the line, for example linearly on gaps. For $K=K_l$ along the chosen subsequence take
$$
                f_K(q)=\xi(q)\cos(K P_K(q)-\pi/4)
$$
with $P_K$ a smooth convolution of $P$ at scale $K^{-2}$. Then $|f_K|\le1$, $\|f_K'\|_\infty=O_\delta(K)$, and on $E$ the phase differs from the desired one by $O(K^{-1})$. These choices do not require any control on the lengths or counts of the plateau intervals.

For clarity the stationary phase calculation with this velocity is as follows. Use (2) of the [flux formula](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md). The angular integral in its leading term, before multiplying by $K f_K(z)$, equals
$$
 K^{-1/2} a(s)\cos(K\psi(s)-\pi/4)+O(K^{-1}),\qquad
 a(s)=\sqrt{2\pi/H}\,J(s,t_*)\,\chi(Y(s,t_*))\,\eta(Y(s,t_*)).
$$
Here $\chi$ is the positive octant weight. The error is uniform by the smooth angular dependence and the uniform bounds in (1), using the one-dimensional change of variable of the cited proof. The bounded $a$ is bounded below by a positive constant on $E$ up to a null set. The integral of $a\cos^2(K\psi-\pi/4)$ over $E$ tends to $\frac12\int_E a>0$ by the area formula and Riemann–Lebesgue, since $|\psi'|$ is bounded below a.e. The remaining support costs at most $\delta\|a\|_\infty$ in this normalized integral. Fix $\delta$ sufficiently small first. The leading contribution including the weight $K^{-1/4}$ grows at least as a positive multiple of $K^{1/4}$. The lower and higher frequencies are $o(K^{1/4})$ by the same superlacunary estimates, using the $O_\delta(K)$ first derivative bound of the normal test. Cutoff derivatives in the flux cost only bounded terms. The arctangent has strictly positive derivative at this fixed sphere. This contradicts (3).

Thus the center on $U$ is constant, proving the result even if all its possible transverse changes were concentrated on a positive-measure set with empty interior.
