# Saturation of the two-sided planar heat flow forces a product on the entire plane

**Proved.** Let $U:\mathbb R^2\times(0,1]\to\mathbb R^2$ be a smooth solution of the planar equation of Andrews and Carapetis ([A Heat Flow for Diffeomorphisms of Flat Tori](https://arxiv.org/abs/1609.08317), 2016, with the time scale in the [uniform heat estimate](./R940-a-uniform-short-time-material-heat-flow-for-all-the-nearly-isometric-thick-spheres.md)). Write $A=DU$, with singular values in $[l,u]$ for $0<l<u$, and
$$
            U_t=a\Delta U,\qquad a=4/(\lambda+\mu)^2 .
$$
If $A(0,1)v=rw$ for unit vectors $v,w$ and $r\in\{l,u\}$, then throughout this entire space-time domain
$$
                     Av=rw,\qquad A^* w=rv .                           \tag{1}
$$
Thus in suitable constant orthonormal frames and after translation the solution is
$$
           U(x,y,t)=(rx,h(y,t)),\qquad l\le h_y\le u .
$$
If there is a continuous trace at zero, the product formula with the same frames persists there, with the transverse derivative bounds written as bounds on increasing secants. In particular there is no change of direction localized to a small region around the extremal ray.

## Propagating the value

Use $\lambda$ for the largest singular value in the upper case, the smallest in the lower. At a simple point in fixed instantaneous singular frames put
$$
 x=U^1_{11},\quad y=U^1_{12},\quad p=U^1_{22},\quad
 q=U^2_{11},\quad b=U^2_{12}.
$$
Here $x,y$ in this calculation are the components of $\nabla\lambda$. Differentiation as in (4) of the heat estimate, now retaining the first derivatives of $\lambda$, gives
$$
 (\partial_t-a\Delta)\lambda
 =\frac{a\lambda}{\mu^2-\lambda^2}\big((q+y)^2+(p+b)^2\big)
  +\frac{2a}{\lambda+\mu}\{yq-x(x+b+p)\}.                              \tag{2}
$$
Indeed the derivative of $a$ gives $-2a(x+b)(x+p)/(\lambda+\mu)$ and the other cross terms before completing squares are $2a\mu(yq+pb)/(\mu^2-\lambda^2)$.

Consequently $F=u-\lambda$ or $F=\lambda-l$, respectively, is nonnegative and satisfies
$$
                     F_t-a\Delta F\ge-C|\nabla F|                      \tag{3}
$$
in the lower test function sense on each compact positive-time cylinder. $C$ can depend on the local Hessian bound of this solution. At a repeated point a smooth function touching $F$ from below also touches the corresponding expression with $|Ae|$ in place of $\lambda$ for every fixed unit $e$. In orthonormal bases with $A=\lambda I$, the spatial derivatives of all these lengths agree. Thus $\operatorname{sym}\partial_i A$ is a scalar matrix, whose scalar is given up to the common sign by the $i$th derivative of the test. Symmetry in the derivative indices then bounds the entire Hessian of $U$ by a constant times the test gradient. Indeed the diagonal components give $U^1_{11}=U^2_{12}$ and $U^1_{12}=U^2_{22}$, and the off-diagonal sums give the two remaining components. For any fixed $e$, $(\partial_t-a\Delta)|Ae|$ is bounded in absolute value by a constant times $|D^2U|^2$ by differentiation, including the derivative of $a$ since the sum of singular values is smooth here. This proves (3) also at repetition. The lower tests can be one-sided at the final time.

For completeness a zero at the final point forces zero everywhere earlier. A strictly positive value at an earlier time would give a small ball of positivity. Transport a smaller ball along a smooth path to the final point and in it use
$$
 \epsilon e^{-K(t-t_0)}
     \big(\rho^2-|z-c(t)|^2\big)_+^3
$$
as a lower barrier, with fixed radius $\rho$ and sufficiently small initial coefficient. It is a strict subsolution of (3) in its positive region. Near the edge the positive radial second derivative of order one in the distance to the boundary dominates the time and gradient terms of order two. On the remaining compact interior take $K$ large. For the comparison subtract a small strictly positive constant from the barrier. A first contact would be in the positive region of the original barrier and contradict (3). Let this constant decrease to zero. The path lies in a compact positive-time cylinder. This proves the claim, hence $\lambda\equiv r$ by continuity.

## Propagating the frame

At a fixed time, on the open simple region choose a local unit material singular vector $e$ for $\lambda$ and a perpendicular one $n$. By (2), $q=0$ and $p=-b$ there. Differentiation of the eigenvector equation for $A^*A$ gives
$$
       D_e e=0,\qquad D_n e=\omega n,\qquad
       \omega=\frac{\lambda p+\mu b}{\lambda^2-\mu^2}
              =-\frac{b}{\lambda+\mu},\qquad \partial_e\mu=b .           \tag{4}
$$
Here the output singular vectors are chosen as $Ae/\lambda,An/\mu$, so no orientation restriction is needed. Along each straight integral line of $e$ in the simple region,
$$
       \partial_e\omega=-\omega^2,\qquad
       \lambda+\mu(s)=\frac{\lambda+\mu(0)}{1+s\omega(0)} .
$$
The first follows by commuting the two directional derivatives of $e$ using $[e,n]=-\omega n$. The second follows from (4). If $\omega(0)\ne0$ in the upper case, follow the direction increasing the denominator. Then $\mu$ decreases away from $\lambda$, and would fall below $l$ in finite distance. In the lower case decrease the denominator, so $\mu$ increases and would exceed $u$. In both cases the simple line continues until that violation, since a finite limiting point with positive singular gap still has a smooth local line field. This is impossible. Hence $\omega=b=p=0$.

On the simple region the only potentially nonzero second derivative in these frames is $U^2_{22}=\partial_n\mu$. At a repeated point all directional lengths attain the same extremal bound, so the repeated-point argument with zero gradient gives $D^2U=0$. In particular $Q=|A|^2$ (squared Frobenius norm) satisfies $2l|D^2U|\le|\nabla Q|$ everywhere. Direct differentiation gives
$$
 (\partial_t-a\Delta)Q=2\nabla a\cdot A^*\Delta U-2a|D^2U|^2.
$$
Thus $2u^2-Q$ in the upper case, or $Q-2l^2$ in the lower case, satisfies (3) locally. Any repeated point forces repetition on the whole plane at every earlier time, and the solution there is a fixed affine map by $D^2U=0$ and the equation. It remains that map at later times. Indeed the difference from the affine map solves the scalar heat equation with coefficient $a$ componentwise and at most linear growth on compact time slabs, so comparison with arbitrarily small multiples of $e^{Kt}(1+|z|^2)$ proves uniqueness.

In the remaining case the entire plane is simple at every time. By (4) the line $e$ is constant in space, as is its unit image $Ae/\lambda$ by the second derivative entries above. The other column varies only along $n$. At the given time $\partial_t A=D(a\Delta U)$ therefore has zero column along $e$ and zero row along $Ae/\lambda$. Differentiating the singular-vector equation in time shows the material line is stationary since the gap is nonzero. The image vector is stationary too. This proves (1), including the specified orientation at the final point. Integrating in the two constant directions gives the stated product, with the first additive constant independent of time by the equation. The secant inequalities pass to the time-zero trace.
