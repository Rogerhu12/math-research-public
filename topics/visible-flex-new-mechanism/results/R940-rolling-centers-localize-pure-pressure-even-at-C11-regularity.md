# Rolling centers localize pure pressure even at $C^{1,1}$ regularity

**Proved.** Let $S$ be a closed connected embedded $C^{1,1}$ surface of reach at least $r>0$, with outward unit normal $N$. For $x\in S$, $\sigma=\pm1$, $n=\sigma N(x)$ and $u$ any unit tangent at $x$, put
$$
 L_V=-n\cdot DV n+2u\cdot DV u-rn\cdot D^2V[u,u].
$$
Use finite nonnegative measures $F_\sigma$ on $(x,u)$, writing $F$ for the combined measure including the sign. Allow arbitrary finite signed vector and tangential matrix measures $\lambda,T$ on $S$. Suppose for every compactly supported smooth ambient field $V$,
$$
               \int L_V\,dF+\int DV:dT+\int V\cdot d\lambda=0.         \tag{1}
$$
Both slots of $T$ are tangential. This is precisely the separating relation in the [cheap tube argument](./R940-releasing-an-entire-normal-tube-at-zero-first-order-metric-price.md). It also covers the version with just a bounded normal density as the value measure.

If no supporting ball of radius $r$ has two distinct feet, the **two position supports coincide**. Even without this assumption, in an open region without pressure of sign $-\sigma$, the measure $F_\sigma$ is concentrated over nonunique center fibers (allowing the other foot to be anywhere). In this last formulation we count every foot in a nonsingleton fiber of $x\mapsto x+\sigma rN(x)$, whether or not both feet support pressure. Neither smoothness on a patch nor essential curvature slack on one side is needed. Additionally we give quadratic convergence and an orthogonality estimate valid for both signs at once.

## Derivatives of the center map

Take signed distance $d$, positive outside. In the open tube of width $r/2$ put
$$
 C_\sigma(x)=x+(\sigma r-d)\nabla d
         =\nabla\big(|x|^2/2+\sigma rd-d^2/2\big).
$$
This is constant on each normal fiber. Its weak derivative is symmetric nonnegative: it is zero normally and has tangential eigenvalues
$$
                  \frac{1+\sigma r k_i}{1+t k_i}
$$
at $p+tN(p)$, with $k_i$ the eigenvalues of $DN$ on $S$. Indeed $|k_i|\le1/r$ almost everywhere by the two balls. Differentiating the normal chart gives $D^2d$ with eigenvalues $k_i/(1+t k_i)$ and zero in the normal direction, as in the [signed distance argument](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md). These are almost everywhere and weak formulas since the nearest foot and normal are Lipschitz on the smaller tube. Write subscript $\eta$ for ambient convolution by a nonnegative smooth radial unit-mass kernel positive on the open unit ball and supported in its closure, at scale $\eta$.

Uniformly at $x\in S$ and for unit tangents $u$,
$$
                   D^2(d^2)_\eta(x)[u,u]=O(\eta^2).                   \tag{2}
$$
Indeed the term from $2\nabla d\otimes\nabla d$ has this bound by Lipschitz continuity. For $2dD^2d$ integrate in normal coordinates $y=p+tN(p)$. The nearest $p$ satisfy $|p-x|\le2\eta$, and $|t|\le\eta$. The area of the base region is $O(\eta^2)$ by uniform graphs. The volume Jacobian is $(1+t k_1)(1+t k_2)$, from the same normal chart, so its product with $D^2d$ is bounded and changes by $O(\eta)$ between $t$ and $-t$. The two convolution kernel values differ by $O(\eta^{-4}\eta^2)$ since the shift of their symmetry center on the fiber is $(x-p)\cdot N(p)=O(\eta^2)$ by the ball bound. Pairing $t$ and $-t$ with the factor $t$ proves (2).

## A two-sided estimate from a single ambient test

We claim
$$
          \sum_\sigma \int u\cdot DC_{\sigma,\eta}u\,dF_\sigma
                                  =O(\eta^2).                        \tag{3}
$$
Take $V=d_\eta\nabla d_\eta$ near $S$, with a fixed ambient cutoff. On $S$ write $W=\nabla d_\eta$. By first-order Taylor expansion with Lipschitz gradient and the even kernel,
$$
 d_\eta=O(\eta^2),\qquad W=N+O(\eta),\qquad N\cdot W=1+O(\eta^2).
$$
The last assertion follows by averaging unit vectors. We have $DW=O(1)$, $N\cdot DW=O(\eta)$, and $N\cdot D^2W=O(1)$, using $D^2d\,\nabla d=0$ almost everywhere and moving one derivative to the kernel for the last assertion. Here $N$ is evaluated at the test point. Consequently $V$ and the tangential block of $DV$ are $O(\eta^2)$, and
$$
  L_V=-1-\sigma r D^2 d_\eta[u,u]+O(\eta^2)
         =-u\cdot DC_{\sigma,\eta}u+O(\eta^2)
$$
by (2). In the second derivative the cross term is bounded by $2|D_ud_\eta||N\cdot D_u W|=O(\eta^2)$. Substitution in (1) proves (3), with nonnegative integrands.

The derivative is bounded and nonnegative as a matrix, hence
$$
 \int |D_u C_{\sigma,\eta}|^2\,dF_\sigma=O(\eta^2),\qquad
 \int |D^2 C_{\sigma,\eta}[u,u]|\,dF_\sigma=O(\eta).                   \tag{4}
$$
For the second assertion use symmetry of third derivatives of the smoothed potential, keeping $u$ fixed in differentiating. The vector on the left is $\nabla(u\cdot DC_{\sigma,\eta}u)$. The kernel derivative in absolute value is at most a constant times $\eta^{-1}$ times the kernel at scale $2\eta$. Apply (3) at this latter scale. Also $DC_{\sigma,\eta}N=O(\eta)$ uniformly by constancy along fibers.

## Localization on a pure region

Let $U$ be relatively open without $F_{-\sigma}$ mass. Use smooth scalar tests $f$ supported in an ambient open set cutting $S$ inside $U$, and any smooth scalar $\chi$. **Use the smoothed normal in the test**,
$$
                       V=f\,\chi(C_{\sigma,\eta}) W .
$$
We can use fixed cutoffs away from $S$. This choice eliminates derivatives of the multiplier even in the $T$ term: $W$ has tangential component $O(\eta)$ and the first derivative of the multiplier is bounded for fixed $\chi$. By (4) the first normal derivative, first $u$ derivative and second $u,u$ derivative of the multiplier tend to zero in $L^1(F_\sigma)$. All other differentiated scalar terms in $L_V$ with coefficients $u\cdot W$ or $N\cdot D_u W$ also tend to zero. The functions $L_W$ are uniformly bounded by the preceding estimates. Therefore taking a weak-star subsequence of the bounded zeroth-order measures, independently of $f,\chi$, gives a signed measure $m$ on $S$ such that
$$
 \int\chi(C_\sigma(x))
             \big(D_N f+\sigma r D^2 f[u,u]\big)\,dF_\sigma
                       =\int\chi(C_\sigma(x)) f\,dm .                 \tag{5}
$$
Indeed the zeroth-order terms are the position projection of $L_W\,dF$, $DW:dT$, and $W\cdot d\lambda$. In the second-derivative term $n\cdot W\to\sigma$, so the coefficient of $D^2 f[u,u]$ after moving it to the left is $\sigma r$. In the normal derivative term the coefficient is $1$.

This is equality of the pushforward measures by $C_\sigma$ for each $f$, so bounded Borel multipliers are now available. The centers with nonsingleton fibers on $S$ are a countable union of compact sets by imposing separation at least $1/j$ on two feet. On the remaining centers of the image the inverse $p(c)$ is continuous in the relative topology by compactness. Restrict to them and use the tests $\rho(x)|x-p(c)|^2/2$ with $p(c)$ held constant in differentiating. This means expanding in the fixed tests $\rho,\rho x_i,\rho |x|^2$ with bounded Borel coefficients of $c$. On the relevant fibers the value and gradient vanish while the second derivative in direction $u$ equals $\rho$. Thus $F_\sigma$ gives zero mass there, as claimed. When all fibers are singletons, use the complement of the position support of the other sign as $U$ and then switch signs.

## Quantitative orthogonality, including singular pressure

For any finite nonnegative coupling $\pi_\eta$ of submeasures of $F_+,F_-$ supported on $|x-y|\le\eta$, one has
$$
              \int |u\cdot v|^2\,d\pi_\eta(x,u,y,v)=O(\eta^2).        \tag{6}
$$
In fact on $B(x,\eta)$ write $A=DC_+$ and $B=DC_-$. Then
$$
          A+B=2(I-\nabla d\otimes\nabla d-dD^2d)
$$
almost everywhere. The normal components of $u,v$ relative to $\nabla d$ are $O(\eta)$ there. Both matrices are bounded nonnegative, so Cauchy-Schwarz for their quadratic forms gives
$$
            |u\cdot v|^2\le C(\eta^2+u\cdot A u+v\cdot B v).
$$
Average on the ball in ordinary volume. The constant density there is bounded by a multiple of each kernel of scale $3\eta$ at $x$ and $y$. Now (3) proves (6). Taking any coupling on identical sites gives exact orthogonality, without assuming that either marginal has a surface density. In particular on the common part of their position measures the two conditional distributions of unoriented lines are point masses on perpendicular lines almost everywhere, by using their conditional product. Equality of supports alone does not give a common part.
