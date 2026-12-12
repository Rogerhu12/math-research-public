# No positive-measure family of contact arcs with moving centers, even across dense gaps

**Proved.** On the [superlacunary equilibrium](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md) suppose a bi-Lipschitz parametrization of a subset of the surface is given by
$$
    Y(s,t)=C(s)+R(u(s)\cos t+v(s)\sin t),\qquad
    N(Y)=\sigma (Y-C)/R,\qquad (s,t)\in E\times I ,
$$
where $E$ is a compact positive-length subset of the line, $I$ an open interval, $\sigma=\pm1$ and $C,u,v$ Lipschitz with $u,v$ orthonormal. Then **$C'=0$ a.e. on $E$**. Derivatives on a subset are taken at its density points by Lipschitz extension. No surface data in the gaps of $E$ are prescribed. This strengthens the open strip step in the [fixed sign theorem](./R940-one-fixed-signed-principal-curvature-forces-an-open-patch-of-the-charged-peak-to-be-round.md).

## A scalar center coordinate with isolated fibers over a large closed set

Suppose the derivative is nonzero on positive length. Restrict to a compact positive-length subset on which $z=e\cdot C$ is bi-Lipschitz for a fixed unit vector $e$. To do this choose a positive component of the derivative bounded below and use a countable union of sets on which all sufficiently short secants based there have slopes bounded below, then subdivide into short intervals. Rename the parameter $z$ and the new compact set $E$. Use also $z=e\cdot(X-\sigma RN)$ as a Lipschitz scalar on the whole local surface.

At a density point of $E$ where the coefficients are differentiable, the following formulas hold simultaneously on every compact subinterval of $I$. Put $n=u\cos t+v\sin t$. Since $Y_z$ is tangent, $C'\cdot n=0$ for all $t$. Write $C'=c w$ with $w$ unit perpendicular to the circle plane, $c>0$, $e\cdot w>0$. After restricting the family use a continuous choice of $w$ with this orientation. Set
$$
       D=w\cdot Y_z=c+A\cos t+B\sin t .
$$
On the whole circle segment the actual derivative of the surface normal exists. To check this, project locally to a graph plane, with coordinates $(x,y)$, $y$ increasing along the circle. At fixed $y$, the arcs are graphs $x=l(z,y)$, with the parameters restricted to a smaller family and a common height range. Bi-Lipschitz bounds and the bound away from zero on $y_t$ give upper and positive lower bounds for the absolute secant slopes of $l$ in $z$. By the explicit circle formula the expansions of $l$ and of the normal at fixed $y$ are uniform in $y$ at a differentiability parameter. At a density point $z_0$, every number $z_0+h$ is within $o(|h|)$ of $E$ as $h\to0$. To approximate a horizontal shift $q$ from the graph of $z_0$, take $h=q/l_z(z_0,y)$ and a nearest parameter of $E$. The corresponding abscissa differs from the desired one by $o(|q|)$ uniformly, so the Lipschitz normal on the full graph has the same derivative. Together with the smooth angular dependence these are full first-order expansions at each point of the arc. The same argument applies to the scalar center coordinate.

The two orthogonal principal directions are the angular tangent and $w$. Differentiating the displayed parametrization gives their curvatures
$$
                 \sigma k,\qquad \sigma k(1-c/D).
$$
In particular $D\ge c/2>0$ by the tube bound, and $dA=RD\,dz\,dt$ on the family. The second curvature equals $-\sigma k$ at most once in the interior on any interval of length less than $\pi$, since $2D-c$ is nonnegative and a nonzero trigonometric polynomial of degree at most one. We can restrict to a smaller common angular window and a positive-measure parameter set where equality never occurs in that window. Use countably many closed windows and discard their endpoints. We may work away from the mirrors and the finite net by the bi-Lipschitz hypothesis.

In these coordinates the horizontal derivative of the scalar center function at the arc is $1/l_z$, bounded away from zero. The uniform expansions above, restricted by another countable choice of radii and signs, give a compact positive-length subset for which **every full surface point** with the same scalar value in a sufficiently small common box lies on that very arc. Indeed the horizontal change of scalar is bounded below in absolute value by a fixed multiple of the shift for every sufficiently small shift from that arc at fixed height. Use a box narrower than this uniform radius and a short set of parameters, with all the needed arc portions crossing the box. Denote the retained set again by $E$. On $z^{-1}(E)$ within the box the opposite contact sign $\epsilon=\sigma$ has zero charge. By [calibration](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md) the derivative on almost every tag has the required signed extreme in the tagged direction whenever the normal is differentiable. This follows also by taking the mollified normal derivative at such a point, which converges to its actual derivative. The second curvature just found excludes that sign.

## Testing with a derivative supported only on the retained parameters

Let $\eta$ be a smooth spatial cutoff in this box. The separated test with $F=\eta(X)g(z)$ gives
$$
       b\,DS[\eta g(z)N]=\int g\,dM_0+\int g'\,dM_1+\int g''\,d\nu,    \tag{1}
$$
where $M_0,M_1$ are finite measures on a fixed bounded interval and $\nu$ has a bounded variation density. Both $M_1$ and $\nu$ vanish on $E$. In fact on $\epsilon=-\sigma$ the differentiated terms of $g$ vanish exactly by the center formula. On the opposite tags the coefficient of $g''$ is a fixed signed multiple of $\eta(e\cdot V_0)^2$ with $V_0$ the spatial tagged unit direction. Use the [positive projection bound](./R940-directional-first-jets-on-singular-focal-stress-and-separation-by-the-opposite-center.md) and linearity. The net and diameter terms see only the normal value by the argument of the fixed sign theorem. Reflection factors are absorbed in (1).

Integrate the last term once by parts. The absolutely continuous part of the resulting derivative measure vanishes a.e. on $E$, since the density being differentiated is zero a.e. there. This follows from a.e. differentiability of one-dimensional bounded variation functions and density points. Consequently
$$
                        |DS[\eta g(z)N]|\le C_\eta\|g\|_\infty       \tag{2}
$$
for every absolutely continuous $g$ with bounded derivative supported a.e. on $E$. For precision, prescribe $g'=0$ on a null set carrying the singular parts of both first-derivative measures. Approximate this representative by smooth functions with the same uniform bound up to a factor two in $L^1$ of the sum of Lebesgue and the two total variation measures. Their primitives converge uniformly. In the surface integral the first derivatives also pass in $L^1$ by the coarea formula applied to $z$, since the derivative term carries $\nabla z$. Use the summable $W^{1,1}$ bound on the series. This proves (2) even if $E$ has empty interior.

## The flux derivative sees exactly the retained arcs

Choose a repeated direction $d$ and smaller box as in the angular stationary phase argument of the fixed sign theorem. In detail choose $d$ near a combination of $w$ and the circle radius at an interior angle, with positive $w$ component and a small positive radial component. By continuity we have $|d\cdot N|<.7$ on the full box,
$$
   d\cdot Y=d\cdot C+H(z)\cos(t-t_*(z)),\quad
   H>h_0>0,\quad \psi=d\cdot C+H,\quad \psi'=D(z,t_*)\,d\cdot w>h_0
$$
on the retained family at differentiation points. Choose $\eta\ge0$ positive at these maxima and supported in a short angular window containing them, shrinking the family around a density point. By the same secant selection as before take a further compact positive-length $E$ with $\psi$ increasing bi-Lipschitz. On the whole interval between extreme parameters extend $\psi$ by linear interpolation on the gaps.

For $K=K_l$ of this direction the main unweighted term of the variation is the integral of $K\cos(Kd\cdot X)\chi\eta g(z)$ against area, up to bounded terms for bounded $g$. The octant factor $\chi$ is strictly positive here. Integrate by parts on the surface with the Lipschitz field $W=\nabla_\Sigma(d\cdot X)/|\nabla_\Sigma(d\cdot X)|^2$. This gives, up to another bounded term,
$$
             -\int \sin(Kd\cdot X)\chi\eta (W\cdot\nabla_\Sigma z)g'(z)\,dA .
$$
All contributions of order greater than zero are now on the actual retained arcs, irrespective of the geometry in the gaps. There $\nabla_\Sigma z=w/D$, so after multiplication by $RD$ the differentiated amplitude becomes $R\chi\eta(d\cdot w)/|\nabla_\Sigma(d\cdot X)|^2$. Its angular derivatives are uniformly bounded and it is strictly positive at the maxima. The [one-dimensional stationary phase calculation](./R940-the-saturated-equilibrium-has-no-patch-with-one-fixed-active-sign-and-a-uniform-gap-in-the-other-curvature.md) therefore gives
$$
         -K^{-1/2}\int_E a(z)\sin(K\psi(z)-\pi/4)g'(z)\,dz
                     +O(1+K^{-1}\|g'\|_\infty)                     \tag{3}
$$
with $a$ bounded above and bounded below by a positive constant.

In the variable $q=\psi(z)$ split the real line into periods of length $2\pi/K$. On each period $P$ subtract from $b_K(q)=\sin(Kq-\pi/4)$ its mean $m_P$ over $P\cap\psi(E)$, taken as zero for an empty intersection. Define $g$ by its primitive from the left with
$$
         g'(z)=K\,1_E(z)\psi'(z)\big(b_K(\psi(z))-m_{P(\psi(z))}\big) .
$$
Every complete period contributes zero to this primitive. Hence $|g|\le4\pi$ and $|g'|\le C K$. At a.e. point of $\psi(E)$ the means tend to zero by density and the zero full-period average. The integral in (3) divided by $K$ tends to $\frac12\int_{\psi(E)} a(\psi^{-1}(q))\,dq>0$ by dominated convergence for the means and the Riemann–Lebesgue lemma for the squared sine. Thus the magnitude after weighting by $K^{-1/4}$ grows at least as $c K^{1/4}$. The other frequencies cost $O(\sum_{i<l} K_i^{3/4}+K\sum_{i>l}K_i^{-1/4})=o(K^{1/4})$. The arctangent derivative is a fixed positive factor. This contradicts (2) and proves the claim.