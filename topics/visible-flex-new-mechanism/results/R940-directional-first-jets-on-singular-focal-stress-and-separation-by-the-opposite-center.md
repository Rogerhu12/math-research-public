# Directional first jets on singular focal stress and separation by the opposite center

**Proved.** Use the [calibrated focal and diameter equilibrium](./R940-actual-principal-curvature-saturation-almost-everywhere-with-no-exception-for-other-contacts.md), including its [superlacunary version](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md). Work locally in a chart disjoint from the finite observation net and the mirrors, taking equivariant copies of each test. Write $k=1/R$, $x=X(p)$, $n=N(p)$, $a$ a $G$-unit material direction and $v=dX(a)$. The signed contact convention is that the test ball center is $x+\epsilon R n$. The following conclusions do not require an active principal line or a gap for the other curvature.

For every smooth function $F(x,n)$ on position and unit normal, with spatial support localized to this chart, use the Lipschitz velocity
$$
                  V=F n+\nabla_{S^2,n}F .
$$
The equilibrium is valid with this velocity in the following precise sense. In the net and image variations use the ordinary off-net and $W^{1,1}$ integral formulas. Use only values in the diameter term. In the focal term use the integral against the **actual same** $\rho$ of
$$
 \mathcal T F=
     \epsilon F_{xx}(v,v)-2k F_{xn}(v,v)
          +\epsilon k^2\big(F_{nn}(v,v)+F\big)+k F_x\cdot n .       \tag{1}
$$
Here the $n$ derivatives are intrinsic on the unit sphere, and the $x$ derivatives are ambient. The formula does not evaluate $dN$ at any point of a singular measure.

For $F=h(x+sRn)$ and $s=\pm1$, at any point where no cutoff enters, (1) reads
$$
  \mathcal T F=
   \begin{cases}
       s k^2 h(x+sRn), & \epsilon=s,\\
      -4s D^2h(v,v)+2k\, Dh\cdot n-s k^2h, & \epsilon=-s ,
   \end{cases}                                                      \tag{2}
$$
where the second row is evaluated at $x+sRn$. Thus the opposite sign has a second-derivative coefficient of just one sign, and the other sign contributes no derivatives.

## A strong directional consequence of calibration

Use a positive even smooth unit integral mollifier in the chart, supported in the unit disk and strictly positive inside. On compact subcharts take ordinary chart convolution for $X_\ell$. The proof of [strong calibration](./R940-vanishing-heat-weight-gives-a-nonzero-contact-stress-calibrated-by-the-limiting-immersion.md) applies to these smoothings, also when no mirror averaging is performed in this chart, by choosing disjoint reflected copies and a partition with this chart alone on the subchart. The preserved calibration after [circle reduction](./R940-every-short-two-point-contact-is-a-probability-of-focal-variations-on-a-real-circle.md) therefore holds as well. In the estimates below at $p$ extend $a$ by constant chart components inside the averaging disk.

One has
$$
 \int \dashint_{|y-p|<\ell}
       |\partial_a N(y)+\epsilon k v|^2\,dy\,d\rho(p,a,\epsilon)
                       \longrightarrow0                            \tag{3}
$$
locally. Indeed $N\cdot\partial_{aa} X= -\partial_a N\cdot dX(a)$ almost everywhere. The latter $dX(a)$ can be frozen at the base for the average with an $O(\ell)$ error. The same applies to $N$ when recovering the averaged normal Hessian, and the normal component of the limiting Christoffel correction vanishes. By the tube inequality $|\partial_a N(y)|\le k+O(\ell)$, so pointwise the squared error in (3) is bounded by
$$
              2k(k+\epsilon\,\partial_a N(y)\cdot v)+O(\ell).
$$
The integral of this nonnegative error tends to zero by calibration at scale $2\ell$ since that mollifier dominates a constant times the normalized indicator of the smaller disk. In particular (3) also permits weights bounded by a constant times $\ell^{-2}$ on this disk. This is a directional estimate even when both curvature magnitudes saturate.

## A first-order velocity suffices

Mollify $V$ itself to test the smooth identity. The off-net terms pass by integration by parts. The variation of $S$ passes by (3) of the superlacunary proof. For the focal term put $w=-\epsilon k v$ and $H=F_{nn}+F I$ on $n^\perp$. At almost every chart point,
$$
          N\cdot\partial_a V = F_x\cdot dX(a).
$$
The sphere derivative of $F n+\nabla_n F$ along a normal variation $w$ is the tangent vector $H w$, as follows by differentiating in the ambient space. Consequently (3) implies convergence of $\partial_a V(y)$ in the same averaged squared-error sense to
$$
               P=(F_x\cdot v)n+\nabla_n(F_x\cdot v)+H w            \tag{4}
$$
at the base, with $v$ frozen when differentiating $F$. In particular the mollified directional derivatives converge to $P$ in $L^1(\rho)$.

For the second derivative contracted with $N(p)$, write $\varphi_\ell$ for the kernel and split
$$
 \begin{split}
 N(p)\cdot\partial_{aa}V_\ell(p)
 &= \int\partial_a\varphi_\ell(p-y)\,F_x(X(y),N(y))\cdot dX_y(a)\,dy\\
 &\quad +\int\partial_a\varphi_\ell(p-y)
          \big(N(p)-N(y)\big)\cdot\partial_a V(y)\,dy .
 \end{split}                                                       \tag{5}
$$
In the second line replace $\partial_a V(y)$ by $P$. The error tends to zero in $L^1(\rho)$ since $|\partial_a\varphi_\ell|\,|N(p)-N(y)|\le C\ell^{-2}$. The result tends to $-w\cdot P$ by (3). In the first line differentiate the Lipschitz scalar inside the convolution. The terms from differentiating $F_x$ tend to $F_{xx}(v,v)+F_{xn}(v,w)$. The term from differentiating $dX(a)$ has normal component tending to $\epsilon k$ by calibration and tangential component tending to $dX\,\Gamma_G(a,a)$ by the $C^1$ metric and the Christoffel formula. The tangential term cancels on subtracting $N(p)\cdot dV_\ell\,\Gamma_G(a,a)$: for any coordinate vector the normal projection of the first derivative converges uniformly to the corresponding $F_x\cdot dX$, by the first-order identity and uniform continuity of $N$. Thus the covariant normal Hessian term tends in $L^1(\rho)$ to
$$
              F_{xx}(v,v)+F_{xn}(v,w)+\epsilon k F_x\cdot n-w\cdot P .
$$
Multiply by $\epsilon$ and subtract $2k v\cdot P$ to obtain (1). Substitution, using $(h(x+sRn))_{nn}(v,v)=R^2D^2h(v,v)-sR Dh\cdot n$, gives (2).

## Positive projections have bounded variation densities

Let $\chi\ge0$ be smooth with spatial support in the patch, $e$ any unit vector and $s=\pm1$. Define a positive line measure
$$
      \nu=(e\cdot(X+sR N))_\#
           \left[\chi(X)(e\cdot v)^2\,\rho\big|_{\epsilon=-s}\right].
$$
Then $\nu$ has a compactly supported bounded variation density, with bounds independent of $e$. Indeed use $F=\chi(x)f(e\cdot(x+sR n))$ for smooth scalar $f$. Formula (2) leaves just $-4s\int f''\,d\nu$ of second order per copy. Differentiation of $\chi$ costs at most $C\|f\|_{C^1}$. So do the net and diameter terms, by the off-net formula and the sup bound for $V$.

For $DS$ use **only the normal part** $F N$. The difference is a Lipschitz tangential velocity, whose variation of every $B_l$ is zero by the integral of a divergence. In coordinates it is $dX(U)$ for a Lipschitz field $U$, and the differentiated area integrand is $\partial_i(U^i L)$ for the original local density $L$, by the ordinary almost-everywhere product rule. This explains why no second derivative of $f$ occurs in this estimate. The $W^{1,1}$ bound of (3) in the superlacunary proof applies to $F N$ and costs $C\|f\|_{C^1}$. Thus
$$
                   |\int f''\,d\nu|\le C\|f\|_{C^1}.
$$
Use the primitive argument of (5) in [the principal-line theorem](./R940-no-lipschitz-active-principal-line-even-with-measurable-sign-switching.md) on a common bounded interval strictly containing all the supports. This gives the bounded variation density and the uniform bound.

In particular the focal spatial projection has a **linear upper mass bound** on every compact subpatch. For either contact sign choose its opposite offset and sum the preceding bounds for the three coordinate directions $e$, using $\sum(e\cdot v)^2=1$. Each projection of an offset of a ball of material radius $r$ is in an interval of length $\le C r$ by Lipschitz continuity. Choose $\chi=1$ on the subpatch. Thus the projected focal mass of that ball is at most $C r$. The sign separation and these upper bounds apply even to the case in which both principal curvatures have absolute value $k$ almost everywhere.
