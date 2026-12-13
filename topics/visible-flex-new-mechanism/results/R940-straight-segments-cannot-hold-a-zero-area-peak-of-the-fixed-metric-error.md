# Straight segments cannot hold a zero-area peak of the fixed-metric error

**Proved.** In the [whole-time physical descent theorem](./R940-strict-physical-descent-on-the-entire-time-interval-at-one-fixed-analytic-metric.md) one may take an arbitrary compact smooth closed material surface, a $C^1$ positive target $g$ and $C^2$ embeddings continuous in that topology. The real analytic hypotheses are dropped, including the analytic exclusion of straight segments. Use the same global spectral error $0<e<1$. At each maximizing time separately put $A=X^*g_{\rm Eucl}$ and let
$$
    K_\pm=\{p:\det(A-(1\pm e)g)=0\}.
$$
It suffices that **at every point of $K_+\cap K_-$ there is a neighborhood in which $K_+\cup K_-$ has surface area zero**. In particular both sets may be area zero, or they may be disjoint with no area assumption. There is no uniform condition in time. Under this hypothesis the same single polynomial in time and world coordinates strictly decreases the whole maximum to first order for that one target, preserving strict geometric margins and the indicated finite symmetries. Final regularity in this version is $C^2$.

A consequence for the [polynomial-middle search](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md) is that a positive limiting error with a uniform geometric margin and single poses relatively compact in $C^2$ among embeddings must give a limiting maximizing pose with a simultaneous upper and lower contact at which **every** neighborhood has positive active area.

## An exposed support point

Fix a maximizing pose. If no strictly descending displacement exists, use the nonzero positive measure on the signed active directions obtained by separation in the cited proof. The equilibrium identity
$$
     \int \sigma\,dX(v)\cdot dW(v)\,d\lambda(p,v,\sigma)=0               \tag{1}
$$
holds also for $C^1$ vector tests by approximation. Let $S$ be the support of its base pushforward and choose $p_0\in S$ maximizing $|X|$ there. After a possible translation of the origin this maximum is positive. Put $Q=-X(p_0)$ and $\phi=|X-Q|^2/2$. Then $p_0$ is the unique maximizer of $\phi$ on $S$, by the triangle inequality and injectivity. For any sufficiently small open patch about $p_0$ one can take a smooth nonnegative nondecreasing function $\chi$ zero below a threshold just under this maximum, positive near the maximum. Then $S\cap\operatorname{supp}(\chi\circ\phi)$ lies in a compact subset of the patch. Thus tests multiplied by $\chi(\phi)$ may also be cut off to the patch without any cutoff derivative contributing on $S$.

If only one sign $\sigma$ is active at $p_0$, only that sign occurs nearby. The test $W=\sigma\chi(\phi)(X-Q)$, with the indicated local cutoff, gives the integral of
$$
        \chi(\phi)|dX(v)|^2+\chi'(\phi)\big((X-Q)\cdot dX(v)\big)^2
$$
against the positive measure. It is strictly positive on a neighborhood of the support point and nonnegative on the remaining support. Hence both signs must be active there.

## Separating the two fluxes

Near a double contact the two eigenvalues are simple and the corresponding material line fields are transverse and $C^1$. Use local $C^1$ coordinates $x,y$ tangent respectively to the larger and smaller eigenlines. To obtain these coordinates, take a first integral from a flow box for each of the two nonzero local sections. Their differentials are independent. Write
$$
            X_x=aU,\quad X_y=bV,\qquad a,b>0,\quad
                |U|=|V|=1,\quad U\cdot V=0 .
$$
The functions $a,b$ are continuous. The ambient unit vectors $U,V$ are $C^1$ since one may compute them by normalizing the images of the original $C^1$ sections. In particular there is no need to differentiate the scale factors of the new coordinates.

On a relatively compact coordinate rectangle (1) has the form
$$
                \int U\cdot W_x\,d\mu-\int V\cdot W_y\,d\nu=0             \tag{2}
$$
for nonnegative finite measures. Indeed on a positive active line absorb $a$ times the squared coordinate of its $g$-unit vector into the first measure, and on a negative one use $b$ in the same way. The union of their supports contains the original support in this rectangle. Testing with $\psi U,\psi V$ shows that in distributions
$$
   \partial_x\mu=-(V\cdot U_y)\nu,\qquad
   \partial_y\nu=-(U\cdot V_x)\mu .                                     \tag{3}
$$

Here is an elementary measure observation. If a finite measure $\mu$ on a bounded open rectangle has distributional derivative $\partial_x\mu=\rho$ a finite signed measure, then $\mu$ is absolutely continuous with respect to $dx\otimes\tau$ for some finite positive transverse measure $\tau$. Indeed subtract the primitive given on tests $f$ by
$$
          \int\left(\int_s^{x_{\rm right}} f(x,y)\,dx\right)d\rho(s,y).
$$
This is absolutely continuous relative to $dx$ times the projection of $|\rho|$ to $y$. The remaining measure has zero $x$ derivative, hence is Lebesgue in $x$ times a transverse measure by the unit-integral bump argument in the fixed-target descent proof. Adding the transverse total variations proves the observation.

Since $\mu$ is carried on an area-zero set, Fubini now implies it is concentrated over a Lebesgue-null set of $y$'s. The same is true of $\rho=\partial_x\mu$: for each fixed compactly supported test of $x$, the measure it induces on the $y$ axis from $\rho$ is obtained by testing $\mu$ against minus its derivative, and hence is concentrated over that same null set. A countable dense family of such tests, or approximation by sums of products, gives the assertion for the whole signed measure. On the other hand (3) and the observation in the $y$ direction imply $\rho$ is absolutely continuous in projection to $y$, since $\nu\ll\tau'\otimes dy$. Thus $\partial_x\mu=0$. Interchanging the roles gives $\partial_y\nu=0$.

Consequently (2) yields $U_x\mu=V_y\nu$. The measures are mutually singular, since $\mu$ is concentrated over a null set of $y$'s and the projection of $\nu$ there is zero. This proves
$$
                     U_x=0\quad\mu\text{-a.e.},\qquad
                     V_y=0\quad\nu\text{-a.e.}                         \tag{4}
$$
The same argument does not require isolated arcs, a finite graph or discrete crossings.

## The simultaneous test

Apply (2) to
$$
        W=\chi(\phi)\big(UU^t-VV^t\big)(X-Q)
$$
with the cutoff from the first section. By (4) and orthogonality, in the $U$ component of the $x$ derivative the derivative of the matrix multiplier vanishes $\mu$-almost everywhere. For example $U\cdot V_x=-U_x\cdot V=0$ at such points. The corresponding statement holds for the $V$ component of the $y$ derivative $\nu$-almost everywhere. The two contributions in (2), with signs included, therefore have integrands
$$
    a\big(\chi+\chi'((X-Q)\cdot U)^2\big),
        \qquad b\big(\chi+\chi'((X-Q)\cdot V)^2\big)
$$
respectively. Their sum of integrals is strictly positive by the choice of support point. This contradicts (2), proving the assertion by the compact time and world-polynomial approximation argument of the first theorem. The limiting statement follows directly because a $C^2$ limit carrying the signed equilibrium measure of the polynomial-middle alternative must fail the new criterion.

For a finite spline partition in regular charts a useful way to meet the hypothesis is to rule out a determinant vanishing identically on an open element adjacent to a double contact, independently for the two signs. If the position and tensor are analytic inside each such element, a nonzero analytic scalar has a zero set of area zero: on countably many smaller rectangles expand in one coordinate, take a nonzero coefficient as an analytic function of the other coordinate, and use the one-variable isolated-zero property and Fubini. The finite edges are negligible. An honest check still has to cover all maximizing times, or rule out these identities uniformly in time. The result gives no step-size guarantee to one ppm.
