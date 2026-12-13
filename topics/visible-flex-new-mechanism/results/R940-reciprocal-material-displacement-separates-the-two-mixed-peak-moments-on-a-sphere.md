# A second material change separates the two signs in the mixed moment on a sphere

**Proved.** In the [sphere pressure test](./R940-on-a-sphere-the-two-peak-pressures-and-their-mixed-moment-can-vanish-only-with-oriented-cancellation.md) keep the first two alternatives and replace its last one by the following stronger condition. On some common spatial line, for either choice of its unit representative $w$,
$$
               0\in\mathrm{conv}\,V_+(p,w)
                 \quad\text{and}\quad
               0\in\mathrm{conv}\,V_-(p,w).                              \tag{1}
$$
In particular, on each common line it suffices that the upper preimages **or** the lower preimages lie in some open material semicircle. The choice of sign and semicircle can be made independently for each such incidence. There is no small-angle condition involving the strain. More precisely at a foot supporting the residual equilibrium the two signs have the same spatial second moment, the same material second moment, and **separately zero** spatial-material cross moments. These assertions are necessary for positive infimum under the uniform strict geometric margins and the absence of the first two alternatives. They do not establish that the required margins persist in refinement.

## Acting in the reverse direction

Use the notation in (3) of the sphere pressure test. All assertions here are on one full first-jet limit graph at a time. In addition to its material change $V$ allow a smooth $\mathbb R^3$-valued function $B(p,z)$ with independent material and spatial variables. The following cost can be added to (3):
$$
       2\sigma w\cdot\left(\frac{d_p B(p,X)v}{r}
                            +D_z B(p,X)w\right)
               +C \sup_p |N(X(p))\cdot B(p,X(p))| .                       \tag{2}
$$
Here $N$ is the outward unit normal of the limiting image $S$, $r=|Av|$, $Av=rw$, and $C$ is a fixed finite constant independent of the chosen $B$ and its derivatives. The extra cost is sublinear. We will prove that a strict negative choice for the sum still implies the local descent rule of the two-pass lemma.

First apply the spatial displacement and normal terms of the previous proof, calling the new embedding $Y_0$ and its surface $S_0$. The two material changes below will leave $S_0$ exactly unchanged. The reach of $S_0$ has a uniform positive lower bound $R$ from the original tube budget. We use its signed distance $d_0$ on the tube of radius $R/2$, with positive exterior sign. It is $C^2$ with $|Dd_0|=1$, $\|D^2d_0\|\le 2/R$, by the normal coordinate formula. Along each input movie these distances are continuous in spatial $C^2$ locally on that tube. Indeed the normal coordinates and inverses are continuous in $C^1$ by the inverse function theorem with parameters, and the first derivative of distance is the transported normal.

For any small $\epsilon>0$ choose a smooth spatial vector field $n$ uniformly $\epsilon$-close to $N$ on $S$, with Lipschitz constant at most a fixed $C_0$. Such fields follow by cutting off the projected tube normal and mollifying, or extending the Lipschitz components of $N$ by infima of cones before mollification. Average over mirrors. After shrinking the input graph neighborhood and the step bound, $n$ differs by at most $2\epsilon$ from the unit normal on $S_0$. Here we use the convergence of the oriented surface graphs under the uniform tube estimate. In detail the graph frames converge locally with their tangent planes by compactness and uniqueness of the tangent plane of $S$. The near surfaces are single graphs over each smaller patch. The normal sign is determined by the outside component at an outer support patch and extends by connectedness. The small spatial changes have derivatives tending uniformly to the identity.

Put $\delta=h^2\rho\alpha$ with the weight of the previous proof. With $y=Y_0(p)$ define
$$
 \widehat Y(p)=y+\delta B(p,y)-\eta(p)n(y),
                 \qquad d_0(\widehat Y(p))=0 .                            \tag{3}
$$
Use the root near zero. For sufficiently small steps the derivative in $\eta$ of the distance has absolute value at least $1/2$ and constant sign on the required interval by the gradient bound and the approximation on $S_0$. The distance of $y+\delta B$ from $S_0$ is bounded by $\delta|Dd_0(y)B|+O_B(\delta^2)$. Consequently, with $b_0=\sup_p |N(X(p))\cdot B(p,X(p))|$,
$$
        |\eta|\le 2\delta(b_0+\epsilon)+O_B(\delta^2).
$$
In this line the input neighborhood is chosen small for the fixed $B$ so that the normal component at the actual points is bounded by $b_0+\epsilon$. This also proves existence of the root on a uniform short interval by monotonicity. Formula (3) is spatially $C^2$ with the required continuity in time. On differentiating, the term $Dd_0(\widehat Y)dY_0$ is $O_B(\delta)$ since $Dd_0(y)dY_0=0$. Thus $|d\eta|\le C_B\delta$, where $C_B$ can be taken independent of $\epsilon$ using the bound on $Dn$. In particular the change is $C^1$ small. As a map from $S_0$ to itself it is locally invertible and has degree one by continuing the parameter from zero in (3), hence is a diffeomorphism.

To compute the change of squared length, write $w_0=dY_0v/r_0$ and $r_0=|dY_0v|$ on an actual slot. The contribution from differentiating the term $-\eta n$, after division by $r_0^2$, has absolute value at most
$$
  2|\eta|\,C_0+2|d\eta(v)|\,|w_0\cdot n|/r_0+O_B(\delta^2)
       \ \le\ \delta\,(4C_0 b_0+C_B'\epsilon)+O_B(\delta^2).
$$
The second estimate uses the uniform lower speed and $|w_0\cdot n|\le2\epsilon$. The contribution of $\delta B$ to first order is exactly the first term of (2) times $\delta$, evaluated with $Y_0,r_0,w_0$ and with its indicated sign. This proves the bound with, for instance, $C=4C_0+1$, since $\epsilon$ is at our disposal after the finite fields are fixed. All squared remainder terms above use only first derivatives of the changes. No uniform modulus of continuity of curvature is required.

Finally precompose by the old inverse material change based on $V(p,Y(p))$ where $Y$ is the original input. The ordinary transported-slot denominator is unchanged from the previous proof. Replacing $Y_0,dY_0$ in the linear term by the original data costs $o(1)$ in the order-$h^2$ coefficient for the fixed fields. A strict negative choice for (3) of the sphere pressure test plus (2) thus gives the same high-test estimate as there, choosing $\epsilon$ for a small fraction of its slack. All lower tests change by $O(h^2)$. All estimates, including the graph displacement estimate and the zero-weight property, hold for both material changes together. This proves admissibility of the extra cost without requiring an inverse derivative of the limiting position.

## Consequence of separation

For clarity take the cone of sums of the old costs, (2), and arbitrary nonnegative continuous functions. It is convex by subadditivity of the supremum term, since any excess can be absorbed in the nonnegative functions. The orbit average of a strict choice would still be strict. In the absence of strict descent separate as in the sphere pressure proof and use an invariant probability $\tau$. The old tests are all still available, so in the absence of the first two alternatives we have the measure identities
$$
 T=0,\qquad U=0,\qquad \int\sigma r\,w\otimes v\,d\tau=0 .
$$
In particular the integral of the $D_z B$ term in (2) vanishes for **every** smooth $B$ by $T=0$ and continuity of $X^{-1}$ on $S$. Using both signs of $B$ leaves
$$
      \left|2\int \frac{\sigma}{r}\,w\cdot d_p B(p,X)v\,d\tau\right|
                                                            \le C b_0 .
$$
Take $B(p,z)=f(p)(I-n(z)\otimes n(z))a$ for a smooth scalar $f$ and a constant vector $a$. Let the smooth approximations $n$ tend uniformly on $S$ to $N$. The right side tends to zero. The partial derivative in the integrand holds $z$ fixed, so there is no term involving a derivative of $n$ there. Since $w$ is tangent, we obtain
$$
        \int \frac{\sigma}{r}\,(w\cdot a)\,df(v)\,d\tau=0 .
$$
This last equation alone is a divergence equation. To get the full measure identity use also an arbitrary smooth spatial scalar multiplier $\chi(z)$ on $B$. The same proof inserts $\chi(X(p))$ in the integral. Such multipliers are uniformly dense among continuous functions on the material sphere by the homeomorphism and polynomial approximation on the compact image. Choosing differentials of cutoff coordinate functions on smaller patches gives
$$
                  \int (\sigma/r)\,w\otimes v\,d\tau=0
$$
as a measure with material base, as claimed.

Since $u\ne l$, the two mixed identities separate the signs by a nonsingular two-by-two system. On a conditional measure at almost every foot we now have zero mean of $w\otimes v$ on each sign separately. The vanishing spatial and material tensors give equality of their respective second moments between signs. As in the earlier test at most two distinct spatial lines occur and on any used line the two signs have the same positive mass. The representatives of distinct lines are linearly independent. Therefore the oriented preimages on each used line have mean zero separately for the upper and lower tests. This proves (1), and the two-pass lemma finishes the contradiction if all alternatives are absent.
