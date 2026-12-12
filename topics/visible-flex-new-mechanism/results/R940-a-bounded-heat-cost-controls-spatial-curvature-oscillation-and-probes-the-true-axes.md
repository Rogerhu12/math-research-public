# A bounded heat cost controls spatial curvature oscillation and probes the true axes

**Proved.** Consider smooth connected compact embedded surfaces in three-space of reach at least $r>0$, within a bounded window. We will use $r=.14$ and the [fixed initial metric sphere class](./R940-only-the-tube-can-stop-uniform-descent-on-a-three-mirror-sphere-at-one-fixed-initial-metric.md) with extra room in its bounds. The estimates do not require a modulus of continuity of the second form. In this note $s$ is mean curvature flow time, $v$ is a separate heat parameter, and the physical motion parameter plays no role.

There are nonnegative image quantities $Q,D,K_p$ with the following properties, with uniform constants depending on the window. For $K_p$ assume the three reflections and take one of their axis points. Transport it by the mean curvature vector.

1. $Q$ is uniformly bounded and continuous on the closure in $C^1$ with a common tube. Along smooth mean curvature flow
$$
                     \frac{d}{ds}Q\le C-\tfrac34 D.                 \tag{1}
$$
2. A bound on $D$ gives a Hölder bound on the **actual second form**, with exponent $1/3$. On conformally normalized three-mirror spheres in a bounded log window this gives a $C^{2,1/3}$ bound on the maps. The derivative of the normalized log factor in mean curvature flow satisfies
$$
                       \|\dot w\|_\infty \le C\log(2+D).             \tag{2}
$$
3. $K_p$ is between the absolute operator norm of the shape operator at $p$ and the inverse global reach. Under mean curvature flow it satisfies
$$
                       K_{p(s)}(s)\le K_{p(0)}(0)+Cs.               \tag{3}
$$
For (3) the axis tangent plane is fixed, and transport is entirely normal.
4. Under a fixed smooth mirror-equivariant ambient velocity of bounded $C^2$ norm, with the surface and marked point transported together, $Q,K_p$ change at bounded rate. For the axis application we may restrict to motions that are translations on fixed neighborhoods of the marked points.

The signs of the two inequalities (1) and (3) matter. They allow both control of spatial oscillation and a singular penalty at an actual axis to be used in the same descent. Neither quantity is a cost on the parameterization.

## Definition and first bounds

Let $d$ be signed distance positive on the outside, $N$ its gradient at the surface. Use $b=\varphi(d)$ for an odd smooth truncation equal to the identity on $[-r/4,r/4]$ and constant on the two components outside $[-r/2,r/2]$. The truncation makes this a smooth function everywhere for a smooth surface. At $y=q+zN(q)$ with $|z|<r$, the Hessian of $d$ has normal eigenvalue zero and tangential eigenvalues
$$
                        \frac{\lambda_i(q)}{1+z\lambda_i(q)}
$$
in the principal frame at $q$. Here the shape operator is $dN$. These formulas follow by differentiating the tube coordinates. In particular $\|b\|_{C^2}\le C$.

Write $P_v$ for ordinary whole-space Gaussian convolution of variance $2v$ in each coordinate. Choose a fixed small $v_0>0$. Use any fixed Euclidean tensor norm in
$$
 \begin{split}
  f(v)&=\max_{x\in X}| \nabla^4 P_v b(x)|,\\
  Q&=\int_0^{v_0} v^{3/4}f(v)\,dv,\qquad
  D=\int_0^{v_0} v^{-1/4}f(v)\,dv .
 \end{split}                                                       \tag{4}
$$
$X$ denotes the image. Differentiation of the Gaussian gives $f(v)\le C/v$, so $Q$ is uniformly bounded and continuous by dominated convergence. Indeed signed distances converge locally uniformly under the indicated convergence of the embedded oriented boundaries (use the common tube, and stability of the inside away from the boundaries). The same integral need not give a uniform bound for $D$.

With $V=-H N$, $H=\operatorname{tr}dN$, the moving signed distance satisfies
$$
              \dot d(y)=-N(q)\cdot V(q)=H(q).
$$
Consequently $G=\dot b-\Delta b$ is bounded everywhere and on the inner tube
$$
                G(y)=z\sum_i\frac{\lambda_i(q)^2}{1+z\lambda_i(q)} .
                                                                    \tag{5}
$$
In particular for $x\in X$, $|G(y)|\le C|y-x|$. At a point of the moving surface,
$$
 \frac{d}{ds}\nabla^4P_v b(x(s))
          =\partial_v\nabla^4P_v b(x(s))
                    +\nabla^4P_vG(x(s))
                    +V(x(s))\cdot\nabla\nabla^4P_v b(x(s)).
$$
The last two terms have size $\le C v^{-3/2}$ by the first absolute moment of the differentiated kernel and the second derivative bound on $b$. This proves $\partial_s f\le\partial_v f+Cv^{-3/2}$ almost everywhere. For precision, express the norm by dual unit linear forms and parametrize the moving surface by the flow. At differentiability points of the maximum both partials can be computed at any active pair. For each individual smooth compact flow interval the maxima are Lipschitz down to $v=0$ with possibly nonuniform constants. Integrate against $v^{3/4}$ and integrate the heat derivative by parts to obtain (1) almost everywhere, equivalently in integrated form. The upper boundary term is bounded uniformly. No high derivative of the starting surface occurs on the right.

## Regularity and the conformal derivative

At $x\in X$ integrate the heat equation from zero to $v$ to obtain
$$
         |\nabla^2 b(x)-\nabla^2P_v b(x)|\le C v^{1/4} D .
$$
The full-space Lipschitz constant of $\nabla^2P_v b$ is at most $Cv^{-1/2}$. For two surface points distance $a$ apart, take $v=a^{4/3}$ when this is below $v_0$, using the uniform bound otherwise. The difference of the actual ambient Hessians is $\le C(1+D)a^{1/3}$. This controls the second form. In the normalized class the uniform $C^{1,\beta}$ bounds on the log factor for $\beta<1$ and $C^{1,1}$ bounds on the map were proved in [the simultaneous prescription argument](./R940-uniform-simultaneous-prescription-of-finitely-many-conformal-factors-throughout-a-moving-sphere.md). The formula for the spatial second derivatives in terms of the Christoffel symbols and normal form now gives the claimed $C^{2,1/3}$ bound, of size $C(1+D)$.

For (2) the raw metric velocity is $-2H\,\mathrm{II}$ in the stated sign convention. In fixed charts it has bounded supremum norm and $1/3$ Hölder seminorm at most $C(1+D)$. By the [mirror Cauchy-transform formula](./R940-a-failure-of-finite-conformal-control-forces-a-planar-disk-which-supplies-the-missing-second-variations.md) the correcting field has bounded values, and its first derivative involves a principal value kernel of order $|z|^{-2}$ with zero circle mean, plus bounded local or smooth terms. On radii below $(2+D)^{-3}$ subtract the central value and use the Hölder estimate. Above this radius use absolute integration with the supremum bound. These give respectively $C$ and $C\log(2+D)$. The trace term and transport of the old log factor are bounded, proving (2).

## Signed cancellation at a surface point

At an axis point $p\in X$ write $T_p$ for projection onto its tangent plane. We need the sharper estimates
$$
 \begin{split}
  \|\nabla^2P_v b(p)\|_{\rm op}
                       &\le \operatorname{reach}(X)^{-1}+Cv,\\
  |T_p\nabla^2P_v G(p)T_p|+|N(p)\cdot\nabla\nabla^2P_v b(p)|&\le C .
 \end{split}                                                        \tag{6}
$$
We supply the cancellation because absolute moments alone would lose a power $v^{1/2}$.

Let $\rho=\sqrt v$. Integrate near $p$ in the coordinates $y=q+zN(q)$. Use the tube Jacobian $1+O(|z|)$ and the identity
$$
       |y-p|^2=|q-p|^2+z^2+2z(q-p)\cdot N(q).
$$
Here $|(q-p)\cdot N(q)|\le |q-p|^2/(2r)$ by the ball inequalities, and $|N(q)-N(p)|\le C|q-p|$ locally with uniform constants (apply the common signed distance Hessian bound on the chord). In these coordinates polynomials in $(|q-p|+|z|)/\rho$ times the Gaussian with prefactor $\rho^{-3}$ have bounded integrals even with a fixed weakening of its exponent. For instance the area inside a ball of radius $a<r/4$ is $O(a^2)$ by thickening normally through distances $(-a,a)$ and comparing volumes inside the doubled ball. The same argument gives a uniform total area bound in the window. The cutoff regions away from $p$ cost exponentially little, including after differentiation of the kernels.

For the scalar Gaussian, after dividing out $\rho^{-3}$ the odd part in $z$ is bounded by $C\rho$ times a polynomial as above times the weakened Gaussian exponential. For the Hessian kernel there is also the mixed polynomial term proportional to
$$
                  z\big((q-p)\otimes N(q)+N(q)\otimes(q-p)\big)/\rho^2 .
$$
This term need not gain a power. We treat it separately below. The scalar exponential estimate follows by subtracting the exponentials at $\pm z$, using $|z||q-p|^2/(2r)$ and keeping part of the Gaussian. Absorbing the Jacobian gives the same estimate.

In the inner tube
$$
 \nabla^2 b(y)=A(q)-zA(q)^2+O(z^2),
 \qquad A(q)=\nabla^2 d(q).
$$
The average of $A(q)$ has operator norm at most the inverse reach, up to an exponentially small tail. The term linear in $z$ has average $O(\rho^2)$ by the scalar cancellation, proving the first line. For the last term of (6) convolve the same expansion with a single normal derivative of the Gaussian. Its numerator is proportional to
$N(p)\cdot(q-p)+zN(p)\cdot N(q)$, divided by $\rho^2$. The first summand costs $O(1)$ by the chord bound, the other costs $O(1)$ by odd cancellation against $A(q)$ and ordinary integration against the remainder.

For $G=z\operatorname{tr}(A(q)^2)+O(z^2)$ the same argument for the Hessian kernel bounds all **tangent-tangent and normal-normal** components at $p$. Indeed for the mixed polynomial displayed above, projecting to two tangents costs $O(|q-p|)$ from $N(q)$, and projecting to two normals costs an extra power from $(q-p)\cdot N(p)$. For an actual axis of a three-mirror surface the remaining mixed normal-tangent components vanish by reflection. We use the scalar probe restricted to a **fixed tangent plane at an axis**. We do not assert an absolute bound for the mixed normal-tangent components of the heat Hessian of $G$ on arbitrary surfaces.

Define
$$
            K_p=\max_{0\le v\le v_0}
                  \left(\|T_p\nabla^2P_v b(p)T_p\|_{\rm op}-Lv\right)
                                                                    \tag{7}
$$
where $L$ exceeds the constant of the first line of (6). At $v=0$ use the actual Hessian. Thus
$$
           \|A(p)\|_{\rm op}\le K_p\le\operatorname{reach}(X)^{-1}.
$$
Under the symmetric flow the axis point moves only normally and its tangent plane stays fixed. Test with each constant tangent unit vector and either sign. The resulting scalar $a(s,v)$ before subtracting $Lv$ satisfies
$$
                         \partial_s a\le \partial_v a +C
$$
by (6) in these directions. At an active interior heat parameter $\partial_v a=L$, and at zero $\partial_v a\le L$. At $v_0$ the heat derivative is bounded directly from the common Hessian bound. Taking the upper derivative of the maximum gives (3), including if the active heat parameter is zero. For a fixed smooth input all quantities in this argument are smooth down to $v=0$ before maximizing.

## Transport by an ambient velocity

Let $B$ be an ambient velocity with bounded $C^2$ norm preserving the mirrors. At a transported surface point $x$, the derivative of the convolved functions uses, with $x$ frozen inside the following expression,
$$
             \dot b(y)+B(x)\cdot\nabla b(y)
            =\varphi'(z)(B(x)-B(q))\cdot N(q).
$$
Near $x$ this is
$$
          -\big(DB(x)\,\Pi_x(y-x)\big)\cdot N(x)+O(|y-x|^2),
$$
where $\Pi_x$ is tangential projection. Indeed $q-x=\Pi_x(y-x)+O(|y-x|^2)$ by the distance Taylor formula and Lipschitz normal bound. The linear part integrates to zero against the differentiated kernels of both orders two and four. Thus the rate bounds are $C$ for the second derivatives and $C/v$ for the fourth. Integrating the latter against $v^{3/4}$ and taking maxima proves the last assertion. This estimate applies, in particular, to the small ambient translations cut off around the six separated marked points. The proof of (7) and (3) uses only the case with the two test directions tangent to an axis.
