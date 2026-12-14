# Skew translations control the whole normal graph at both signs of reach pressure

**Proved under the contact hypotheses of the [two-center identity](./R940-a-convex-potential-and-a-product-bound-for-the-two-reach-pressures-near-a-force-set.md#contact-geometry-and-test-identity).** The limiting sphere $S$ is $C^{1,1}$ with reach $R$, without diameter contacts or nontrivial arcs on empty tangent balls of radius $R$. Use $B=x-Rn$, $C=x+Rn$ and the outward unit normal $n$. Let $\Lambda_\sigma$ be the directional pressures at unit tangent vectors $v$, $\mu_\sigma$ their position projections, $\mu=\mu_++\mu_-$ and
$$
          \eta=\min\left(\frac{d\mu_+}{d\mu},
                          \frac{d\mu_-}{d\mu}\right)\mu .
$$
In particular $\eta$ is the common **measure**, which need not have support equal to either topological pressure support.

For all sufficiently small $r>0$ we have
$$
 \sum_{\sigma=\pm1}\int
 \sup_{\substack{y\in S\\ |y-x|\le r}}
 \left|v\cdot\big[R(n(y)-n(x))+\sigma(y-x)\big]\right|^2
                  \,d\Lambda_\sigma(x,v)\le C_0 r^4.              \tag{1}
$$
Here and below constants are independent of $r$. At $\eta$-almost every point the two conditional families of directions lie on two mutually perpendicular lines by the [common potential argument](./R940-a-convex-potential-and-a-product-bound-for-the-two-reach-pressures-near-a-force-set.md#a-potential-on-the-common-coordinate). Write $P_+,P_-$ for their orthogonal projections and $Q=P_--P_+$, acting by zero on the normal. Then
$$
        \int E_r(x)^2\,d\eta(x)\le C_1r^4,\qquad
 E_r(x)=\sup_{\substack{y\in S\\ |y-x|\le r}}
       |R(n(y)-n(x))-Q(x)(y-x)| .                                \tag{2}
$$
In particular the normal is differentiable along the **entire sheet** at $\eta$-almost every point, with $R\,dn=Q$ there. At each such typical point, simultaneously for every $\epsilon>0$,
$$
         E_r(x)=o_x\big(r^2(1+|\log r|)^{1/2+\epsilon}\big).        \tag{3}
$$
This includes diffuse common pressure with no doubling or finite-length hypothesis. Unlike differentiation along a [rectifiable portion](./R940-a-normal-line-chart-bounds-both-reach-pressures-and-determines-their-tangents-on-curves.md#derivatives-along-the-rectifiable-part), the second point in (1)–(3) need not carry pressure. The argument does not prove that $\eta$ is nonzero, force the existence of a pressure curve or rule out a positive strain floor.

## Quadratic cost of translating along the tangent plane

Recall the exact distributional identity for every smooth compactly supported $\Psi$ of the two independent ambient variables $(B,C)$,
$$
 \begin{aligned}
 \int\Psi\,d\nu&=4\int L_B\Psi\,d\Lambda_+
                         -4\int L_C\Psi\,d\Lambda_-,\\
 L_B&=\partial^2_{B,vv}+\frac{n\cdot\nabla_B}{2R},\qquad
 L_C=\partial^2_{C,vv}-\frac{n\cdot\nabla_C}{2R}.
 \end{aligned}                                                   \tag{4}
$$
Here $\nu=\pi-(\mu_+-\mu_-)/R^2$ is the finite signed measure from that identity, using the signed normal force $\pi$. Its pushforward, like the directional measures on the right, is supported on the same compact graph of center pairs. Thus pointwise bounds on that graph control the integral on the left. Use the common potential with $h=1$ and zero bonus, taking its optimizing probabilities over **all** of $S$. This enlargement preserves the argument since the two ordered empty-ball inequalities hold between every pair of points of $S$. More explicitly let
$$
 U(z)=\max_{\lambda}\left(z\cdot g-\frac12|g|^2
                     -\frac12\int|B(y)|^2\,d\lambda(y)\right),
        \qquad g=\int B(y)\,d\lambda(y).
$$
Compactness gives attainment. Strict concavity in $g$ gives a unique maximizing mean, equal to $\nabla U$. The maximizing inequalities along mixtures of optimizers give $|\nabla U(z)-\nabla U(z')|\le |z-z'|$. For $Z=B+C=2x$,
$$
 \nabla U(Z)=B,\qquad U(Z)=(|B|^2+|C|^2)/2-2R^2.
$$
Indeed replacing the atom at $x$ incurs the nonnegative cost
$$
      \frac12|g-B|^2+\frac12\int(|C-B(y)|^2-4R^2)\,d\lambda(y).
$$
Denote a smooth nonnegative unit-mass convolution of $U$ at radius $\tau^2$ by $U_{\tau^2}$, using a fixed even kernel supported in the unit ball. Its Hessian $H$ obeys $0\preceq H\preceq I$. On the compact set in question the function error is $O(\tau^4)$ and the gradient error $O(\tau^2)$ by the Lipschitz gradient.

Take any constant skew-symmetric matrix $A$ of norm at most one and use
$$
 \begin{aligned}
 \zeta&=Z+\tau A(C-B),\\
 \Psi&=U_{\tau^2}(\zeta)-(|B|^2+|C|^2)/2+2R^2-\tau B\cdot AC .
 \end{aligned}
$$
Multiply by a fixed smooth compact cutoff identically one in a neighborhood of the entire contact graph. No derivative of this cutoff enters (4). Write $e=\nabla U_{\tau^2}(\zeta)-B$ and evaluate at the centers of $x$. Skew symmetry gives $B\cdot A(C-B)=B\cdot AC$. Thus
$$
              |\Psi|=O(\tau^2),\qquad |e|=O(\tau),\qquad
                               |n\cdot e|=O(\tau^2).                \tag{5}
$$
For the last assertion, $\zeta-2x=2R\tau An$ is tangent. The $C^{1,1}$ graph over the tangent plane gives $y\in S$ with $|2y-\zeta|=O(\tau^2)$ and $|y-x|=O(\tau)$, uniformly by compactness. Thus $e=B(y)-B(x)+O(\tau^2)$. The normal component of the position difference is $O(\tau^2)$ and $n(x)\cdot(n(y)-n(x))=-|n(y)-n(x)|^2/2$ has that same bound. This argument is why the optimization defining $U$ includes all of $S$.

Differentiating before restricting to the contact graph gives
$$
 \begin{aligned}
 \nabla_B\Psi&=(I+\tau A)e-\tau A(C-B),\\
 \nabla_C\Psi&=(I-\tau A)e+B-C.
 \end{aligned}
$$
The final quadratic correction $-\tau B\cdot AC$ has zero pure Hessians in $B$ and $C$. Consequently, writing a single argument of a symmetric matrix for its quadratic form and evaluating $H$ at $\zeta$,
$$
 \begin{aligned}
 L_B\Psi&=H[v-\tau Av]-1+O(\tau^2)
             =-(I-H)[v-\tau Av]+O(\tau^2),\\
 L_C\Psi&=H[v+\tau Av]+O(\tau^2).
 \end{aligned}
$$
The second equality in the first line uses $|v-\tau Av|^2=1+\tau^2|Av|^2$. By (4)–(5) the integral sum of the two nonnegative defects is $O(\tau^2)$. For $0\preceq M\preceq I$ we have $M[v]\le2M[v\pm\tau Av]+2\tau^2$, so
$$
 \int (I-H)[v]\,d\Lambda_+ + \int H[v]\,d\Lambda_-\le C_2\tau^2 .  \tag{6}
$$
The constant is uniform in $A$.

## From integrated Hessians to uniform errors on a disk

Average (6) over $A u=a\times u$ with $a$ uniform in the Euclidean unit ball in three dimensions. For any $x$, $\tau A(C-B)$ has a density on the tangent plane bounded below by a fixed positive multiple of the uniform density on the disk $|p|\le R\tau$. This follows by integrating the length of the perpendicular fiber in the ball. Put
$$
       M_+(p)=I-D^2 U_{\tau^2}(2x+p),\qquad
       M_-(p)=D^2 U_{\tau^2}(2x+p).
$$
With $\fint$ denoting area average on that disk we get
$$
       \sum_\sigma\int \fint M_\sigma(p)[v]\,dp\,d\Lambda_\sigma
                    \le C_3\tau^2.                               \tag{7}
$$
For fixed $(x,v,\sigma)$ define the scalar
$$
        f(p)=v\cdot(\nabla U_{\tau^2}(2x+p)-B-\mathbf1_{\{\sigma=+\}}p).
$$
Then $|\nabla_{\rm tan} f|^2\le |M_\sigma v|^2\le M_\sigma[v]$. In the $v$ direction $f$ is monotone since the derivative has constant weak sign.

For a smooth scalar on a plane disk of radius $b$ monotone in one fixed direction,
$$
       \operatorname{osc}_{|p|\le b/4} f
                      \le C_4 b\,\fint_{|p|\le b} |\nabla f|.      \tag{8}
$$
Indeed scale to $b=1$ and use the monotone coordinate first. The values on the inner disk are between the two interval averages in this coordinate over $[-1/2,-1/4]$ and $[1/4,1/2]$ at the same second coordinate. Each average varies over $[-1/4,1/4]$ by at most four times the integral of the absolute transverse derivative on the disk. Their mutual difference integrated in the second coordinate is bounded by the integral of the absolute first derivative. At some common second coordinate the gap is therefore at most twice this last integral. Comparing both averages with their values there proves (8).

Now $f(0)=O(\tau^2)$. Apply (8) with $b=R\tau$, square and use (7). We obtain
$$
   \sum_\sigma\int\sup_{|p|\le R\tau/4}|f(p)|^2\,d\Lambda_\sigma
                         \le C_5\tau^4 .
$$
For $|y-x|\le R\tau/8$ take $p=2P_{T_xS}(y-x)$, so $2y-2x-p=O(\tau^2)$. Lipschitz continuity and the convolution error replace $\nabla U_{\tau^2}(2x+p)$ by $B(y)$ up to $O(\tau^2)$. Taking $r=R\tau/8$ gives (1), since $v$ is tangent and the plus case subtracts twice the tangential displacement.

## Reading the common part

The conditional directions on $\eta$ are supported on the unit vectors in the two perpendicular lines. Their projections are measurable by taking the conditional second moments. Apply (1) to the two components of the error in (2). Its component along $n(x)$ is $O(r^2)$ by the unit normal identity in (5). This proves (2). The suprema here are measurable, for instance by approximation using countable dense subsets in open balls with radii decreasing to the closed radius.

For $r_j=2^{-j}$ and $\epsilon>0$ integrate the series
$$
       \sum_{j\ge1}\frac{E_{r_j}(x)^2}{r_j^4 j^{1+2\epsilon}} .
$$
The tail has finite integral by (2), so its terms tend to zero almost everywhere for $\eta$. Monotonicity of $E_r$ in $r$ between dyadic radii proves (3). Intersecting over positive rational $\epsilon$ suffices. For a single sign the same argument gives the scalar estimate (3) for the corresponding component at $\Lambda_\sigma$-almost every directional pair. It does not impose saturation of the other principal curvature at a point carrying only one sign.

## Continuous Gaussian curvature determines the other derivative too

Suppose additionally on an open part of the sheet that the almost-everywhere geometric Gaussian curvature has a continuous representative $K$. Then at $\Lambda_\sigma$-almost every directional pair over this part the full normal derivative exists and, on the tangent plane, satisfies
$$
       R\,dn=-\sigma\big(P_v+R^2 K(x)(I-P_v)\big),
          \qquad P_v=v\otimes v.                                   \tag{9}
$$
Consequently the common pressure $\eta$ on this part is carried by $\{K=-1/R^2\}$. Even an everywhere strict $K>-1/R^2$ would give only mutual singularity of the two pressures by this argument. They might still have the same topological support.

Indeed choose Euclidean coordinates at a typical $(x,v)$ of (1), with $v=e_1$, $n=e_3$ and $x=0$. Write the sheet as $(p,u(p))$, $Du(0)=0$, with horizontal normal
$$
      n_h=-\frac{Du}{\sqrt{1+|Du|^2}},\qquad
      \det Dn_h=\frac{\det D^2u}{(1+|Du|^2)^2}=K(p,u(p))
                              \quad\text{almost everywhere}.
$$
The determinant equality follows by differentiating the displayed horizontal component. The eigenvalues of the derivative of $b\mapsto b/\sqrt{1+|b|^2}$ in the parallel and perpendicular directions are $(1+|b|^2)^{-3/2}$ and $(1+|b|^2)^{-1/2}$. For any $r_j\downarrow0$ extract a locally uniform limit on the whole plane of the equi-Lipschitz maps $N_j(h)=R n_h(r_j h)/r_j$. They differ from the gradients of $-R u(r_j h)/r_j^2$ by $O(r_j^2)$ on each compact set. Hence the limit $N$ has zero curl. The single-component conclusion after (3) gives $N_1(h)=-\sigma h_1$, so $N_2(h)=f(h_2)$ with $f(0)=0$. The Jacobians converge in distributions by
$$
 \det DN_j=\partial_1(N_{j,1}\partial_2N_{j,2})
                      -\partial_2(N_{j,1}\partial_1N_{j,2}),
$$
since the undifferentiated components converge uniformly on compacts and the first derivatives converge weak-star locally in $L^\infty$. Thus $-\sigma f'=R^2K(x)$. This gives the same linear answer on every subsequence. The normal component of the normal difference is quadratic, proving (9). Combining with (2) gives the common-pressure assertion.

The extra hypothesis applies in particular to a $C^{1,1}$ isometric parametrization of a smooth fixed metric. For clarity, take a smooth oriented orthonormal frame of that metric in a local coordinate disk. Its image is a Lipschitz frame $E_1,E_2$ with unit normal $N$. Its tangential connection $\omega=E_1\cdot dE_2$ agrees almost everywhere with the smooth intrinsic connection by differentiating the metric identity and using commuting mixed derivatives of the parametrization. The distributional equality $d\omega=\sum_i dE_1^i\wedge dE_2^i$ follows by smoothing the frame in the disk. The right side equals $(N\cdot dE_1)\wedge(N\cdot dE_2)$ almost everywhere by orthonormality, giving the geometric determinant times the metric area form. The left side equals the intrinsic curvature times that area form. This verifies the needed continuous representative. The same frame proof works for a fixed metric with a Lipschitz orthonormal frame and continuous density of this intrinsic curvature form. Pointwise closeness of a sequence of first fundamental forms alone does not give this hypothesis for a positive-error limiting pose.
