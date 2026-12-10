# R1652. A gap at equal area and identical marked conformal structure

For the two **actual endpoint images** of the area-normalized [R1640 closed motion](R1640-one-marked-conformal-class-for-the-whole-broad-torus-motion.md), let $I_i$ be their metrics. This pair has the same marked conformal class. The quadratic energy test of [R1632](R1632-a-conformal-gap-on-the-thick-torus-with-any-material-registration.md) therefore cannot separate it. Nevertheless, for any two diffeomorphisms $\Phi_i$ from one material torus to these parameter tori, of either orientation and in arbitrary marking classes, and any continuous positive metric $g$ there,
$$
       \max_i\sup \|g^{-1}\Phi_i^*I_i-1\|_{g,\mathrm{op}}>.067035 .
$$
The time-dependent rescaling for equal area is included. This tests the full common metric, allowing arbitrary changes of the material labels. A bound on each of the three components in a $g$-orthonormal frame would have to exceed half this lower bound at some point for at least one component. We require no regular registration path between the two configurations.

## A paired integral independent of the registration

Write $D_{p,I}(\xi)=\int|\xi|_I^p\,dA_I$, $p'=p/(p-1)$. Suppose the two spectral errors are at most $e<1$, $T=(1+e)/(1-e)$. For one form $\alpha$ from the terminal surface and one $\beta$ from the initial surface pull both back via their respective registrations. Then
$$
 \left|\int\alpha\wedge\beta\right|^p
       \le T^{p/2}D_{p,I_1}(\alpha)D_{p',I_0}(\beta)^{p-1}.       \tag{1}
$$
Indeed in an orthonormal eigenframe for the terminal metric relative to the initial one the eigenvalues satisfy $T^{-1}\le l\le L\le T$. The maximum factor for the wedge against the product of the pointwise norms and the area density $dA_1^{1/p}dA_0^{1/p'}$ is $\sqrt L/(lL)^{1/(2p)}\le\sqrt T$. Integrate and use Hölder. Diffeomorphism invariance allows either energy to be computed in its own physical coordinates.

Take $\alpha$ in the integral class $dx$ on the terminal torus, $\beta$ in class $dy$ initially. As in R1632 use $x=q/(2\pi), y=r/2$ modulo one. If their wedge integral vanishes, replace $\beta$ by an initial $\gamma$ in class $dx$. This pairs nontrivially since the two initial classes form an integral basis. A nonzero pairing has absolute value at least one, regardless of orientation.

## The actual terminal speed

Use the [integral enclosures](../notes/2026-12-10-r1652-independent-speed-and-complementary-energy-pairs.md) below. At the initial surface the quadratic energies of explicit $dx,dy$ representatives are respectively below $.273228406$ and $3.660508775$. At $h=1$, the $dy$ trial at speed increment $.09765$ has quadratic energy below $3.659638614$. The $dx$ trial at $.09832$ has quadratic energy below $.273164303$. Quadratic energies are scale invariant. The products
$$
       .273228406(3.659638614)<1,\qquad .273164303(3.660508775)<1
$$
put the true minimum angular energy at the lower speed above the initial minimum and at the upper speed below it by the unit wedge inequality. The unique crossing of R1640 is strictly inside this interval. In particular no sampled estimate of its zero is needed.

## Eighth powers on the whole speed interval

Let $A_i$ be the unscaled areas. The terminal length scale is $\sqrt{A_0/A_1}$. With $p=8$, the terminal unscaled energy for $\alpha$ must therefore be multiplied by $(A_1/A_0)^3$. For the chosen forms the [directed comparison](../notes/2026-12-10-r1652-independent-speed-and-complementary-energy-pairs.md) gives
$$
     D_{8,I_1}(\alpha)D_{8/7,I_0}(\beta)^7<.584446338 .
$$
For the other possible pairing take the initial quadratic $dx$ trial as $\gamma$. By Hölder,
$$
                D_{8/7,I_0}(\gamma)^7\le A_0^3 D_{2,I_0}(\gamma)^4 .
$$
Since $A_0<25$, $A_1<A_0$ and the unscaled terminal eighth power is below $10^{-6}$, this alternative product is even below $.0001$.

Consequently $1<T^4\,(.584446338)$. Solving the inequality gives the stated result. Common conformal structure and equal total area here coexist with a strictly macroscopic local distortion. Replacing at least one of the endpoint images or changing the scale prescription requires a separate argument.
