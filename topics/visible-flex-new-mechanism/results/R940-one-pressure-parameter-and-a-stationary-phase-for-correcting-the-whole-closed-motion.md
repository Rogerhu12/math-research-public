# One phase equation converts a scalar metric residual into a static tensor problem

**Proved, conditional completion criterion.** On a closed surface, augment the metric equation by one fixed symmetric tensor $Q$ with an unknown scalar coefficient at each time. Use the cofactor density of the second fundamental form to set the phase. On the resulting level of the phase, the derivative of a scalar functional with respect to the static comparison metric is known without computing the derivative of the family of positions. This holds even off the isometry level. There is also an exact formula for the finite remainder and a continuous fixed point criterion. The [translated thick annulus](./R940-one-static-tensor-can-prescribe-the-entire-stress-moment-on-an-exact-thick-hyperbolic-motion.md) provides the scalar right inverse used in the criterion, on an actual open piece with the required geometric scale. Solving the augmented equations on the remaining surface is a separate hypothesis.

## Closed augmented equations

Use $S,M,L,T$ from the [chord stress identities](./R940-midpoint-stresses-constrain-every-doubling-and-force-large-inverses-on-smooth-isometric-motions.md). For $t\in I=[-1/2,1/2]$ suppose
$$
        G_{X_t}=g+\lambda(t)Q,\qquad
                       \langle S_{X_t},Q\rangle=t .             \tag{1}
$$
Here $g,Q$ are fixed in $t$, the first is a metric, $X_t$ is a closed oriented immersion, and $t\mapsto X_t$ is $C^1$ into spatial $C^2$. Write
$$
     P_g(X)= M(X)+\langle S_X,g\rangle,\qquad
     \Pi u=u-u(0).
$$
The earlier identity $2DM[W]=\langle S_X,L_XW\rangle$ gives
$$
          DP_g(X)[W]=\langle T_X W,g-G_X\rangle .
$$
It follows that
$$
                \partial_t P_g(X_t)=-\lambda(t).                \tag{2}
$$
In particular the pressure $\lambda$ vanishes precisely when $P_g$ is constant. For solutions depending differentiably on a parameter $u$ with $g=g(u)$, at fixed phase
$$
   \partial_u P_{g(u)}(X_t(u))=\langle S_{X_t(u)},g'(u)\rangle .  \tag{3}
$$
Indeed the missing term is $-\lambda\partial_u\langle S,Q\rangle=0$. Thus wherever the mixed derivatives exist the pressure derivative is $-\langle\partial_t S,g'(u)\rangle$. Even when $\lambda\ne0$, the full position response drops out. Replacing the second equation of (1) by a prescribed function $\alpha(t)$ independent of $u$ only multiplies the right hand side of (2) by $\alpha'(t)$. Strict positivity suffices.

The bordered linear equations for the pose at fixed phase take the form
$$
       L_X W-\nu Q=H,\qquad \langle T_X W,Q\rangle=0 .
$$
For a solution the coefficient $\nu$ is forced to be $-\langle\partial_t S,H\rangle$ for the unit phase. In fact the two sides of the second identity of the chord stress result with velocities $\dot X,W$ are $\langle\partial_t S,H+\nu Q\rangle$ and $\dot\lambda\langle T_XW,Q\rangle$. This does not assert the existence of $W$.

## A remainder with no derivative of the branch

Let $Y$ solve (1) at $g+H$ at the same phase, with pressure $\mu$. Put $D=Y-X$, $Z_s=X+sD$, and assume this short spatial chord stays immersed with compatible normals. Then
$$
\begin{aligned}
 P_{g+H}(Y)-P_g(X)&=\langle S_X,H\rangle+\mathcal E,\\
 \mathcal E
  &=\int_0^1\left\langle T_{Z_s}D,\,
       (1-s)H-s(\mu-\lambda)Q+s(1-s)G_D\right\rangle\,ds.      \tag{4}
\end{aligned}
$$
To prove it, differentiate along $(Z_s,g+sH)$ and use $G_{Z_s}=(1-s)G_X+sG_Y-s(1-s)G_D$. The contribution from the constant $\lambda$ vanishes by equality of the two phases. Integrating $\langle S_{Z_s}-S_X,H\rangle$ gives the first term under the integral.

At each time, on a fixed compact range of regular two-jets, the bound is
$$
 |\mathcal E|\le C\big(\|D\|_{C^2}\|H\|_{C^0}
 +|\mu-\lambda|\,\|D\|_{C^2}^2+\|D\|_{C^2}\|D\|_{C^1}^2\big).
$$
For the middle term subtract $T_XD$ inside $\int_0^1(s-1/2)\langle T_{Z_s}D,Q\rangle ds$, using $\langle S_Y-S_X,Q\rangle=0$. The density $S$ is a smooth function of the two-jet on that range. Also $|\mu-\lambda|\le (\|G_Y-G_X\|_\infty+\|H\|_\infty)/\|Q\|_\infty$ by (1). This bound is pointwise in time and alone gives no high temporal norm estimate.

## One continuous branch suffices

Let $B$ be the real Hilbert space of $H^m(I)$ functions vanishing at $0$, $m\ge1$ an integer. Suppose a bounded linear map $\mathcal R:B\to C^k(M;\operatorname{Sym}^2)$, $k\ge2$, satisfies
$$
                 \Pi\langle S_{X_t},\mathcal R f\rangle=f .
$$
For all $\|f\|_B\le r$ require $g+\mathcal R f>0$ and a choice $Y_t(f)$ solving the augmented equations with this tensor, $Y(0)=X$ where the argument zero means $f=0$. Take the regularity in time used in (1) and assume continuity from weak convergence of $f$ in the ball to uniform $C^2$ convergence of the positions. The normal choices are continuous. Require that
$$
 \|\Pi P_g(X_\cdot)\|_B\le r/2,\qquad
 \|\Pi\mathcal E(f)\|_B\le r/2,                                \tag{5}
$$
where $\mathcal E(f)=P_{g+\mathcal R f}(Y(f))-P_g(X)-\langle S_X,\mathcal R f\rangle$ at each time. Formula (4) evaluates this if the chords are immersed. Then some $g+\mathcal R f$ makes $Y_t(f)$ exactly isometric at every time. If every member has the required embeddings, tube, and simultaneous strict displacements with its own initial diameter, this gives all those conclusions on the same path.

Indeed the map $f\mapsto-\Pi P_g(X_\cdot)-\Pi\mathcal E(f)$ takes the ball into itself and is weakly sequentially continuous. The latter follows since $S_{Y_t(f)}$ converges uniformly under the stated hypothesis and $\mathcal R f$ converges weakly under each pairing. Point evaluations thus converge, and on bounded sets of $H^m$ they determine weak limits by weak subsequence compactness. Project the map orthogonally onto the span of the first $n$ members of an orthonormal basis and use Brouwer on that closed finite ball. From these finite fixed points take a weakly converging subsequence. Testing against each basis member gives a fixed point of the original map. Its equation is precisely $\Pi P_{g+\mathcal R f}(Y(f))=0$, so (2) gives the result. This needs no uniqueness of a pose solver, just the indicated continuous choice.

## Actual moment data and separation of the two supports

For the moving patch of the translated annulus the right inverse is available with $m=14+3k$. Its construction is compact into $C^k$ since the Fourier tail has operator norm bounded by a constant times $(\sum_{n>N}(1+n)^{-2})^{1/2}$. In particular weak input convergence gives strong convergence of the metric perturbations in $C^k$. The scalar right inverse depends only on the physical positions on the supporting patch. They need agree with the translated solution only at the **base** of the branch.

It is possible to choose the pressure tensor on a disjoint patch when using the longitude symmetries. Put the tensors for the inverse in one quadrant, omitting the optional reflected copies, and put the tensor for the smooth function $t$ exclusively in a reflected quadrant by pullback under the material mirror. Pairing with $S$ gives the same prescribed moment by the symmetry of the annulus. Alternatively, to keep these spatial mirrors, use equal copies in all four quadrants while separating the two angular cutoffs. In (3) of the annulus proof take one period partition supported in $-2l<z<0$ and one in $0<z<2l$, each obtained from a bump positive on a closed subinterval longer than $l$. Each has the same exact Fourier orthogonality. For a base with nonconstant pressure the pressure patch must itself change from the exact annulus, because its metric must depend on time. A sufficiently small change in the $C^1$ time norm of its moment retains strictly positive phase derivative, and the variant with prescribed $\alpha$ then applies. The support for the inverse can keep the original translated data.

These observations supply no automatic branch of closed positions satisfying (1). In particular preserving the prescribed physical belt on **both** supports for every $f$ would conflict with the metric changes. Even for a branch, small spatial spectral residuals alone do not bound the temporal Sobolev norms (5). The concrete remaining construction is a closed pressure family with these bounds or another controlled way of eliminating its scalar residual.