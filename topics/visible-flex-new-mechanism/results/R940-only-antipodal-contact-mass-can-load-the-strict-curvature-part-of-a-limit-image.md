# Only antipodal contact mass can load the strict curvature part of a limit image

**Proved.** Scale the lower reach to one. Let $S$ be a compact embedded $C^{1,1}$ surface with normal $N$. At almost every point use the shape matrix $B=D_SN$ on the tangent plane. The strict part is where both eigenvalues have absolute value less than one. This is a measurable condition at an individual point. No open neighborhood of curvature slack is required.

Use the [ambient focal functional](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md)
$$
                 L_{p,u,\sigma}(V)=-N_p\cdot DV_p N_p
                    +2u\cdot DV_p u-\sigma N_p\cdot D^2V_p[u,u]
$$
on unit tangent directions $u$ with signs $\sigma=\pm1$. Add the actual ordered contacts
$$
         p\ne q,\qquad C_\sigma(p)=C_\sigma(q),\qquad
                 C_\sigma(p)=p+\sigma N_p .
$$
These are exactly the distinct tight chords for the corresponding signed normal ball inequality. Indeed the tangent ball with two feet is on the same side at both and its center is on both normals. With $v=q-p$, $P_p=I-N_p\otimes N_p$, the negative derivative of the signed price $2\sigma N_p\cdot v/|v|^2$ under identity plus a small multiple of $V$ is
$$
 L_{p,q,\sigma}(V)=\frac{2\sigma}{|v|^2}
        \big[N_p\cdot DV_p(P_p v)-N_q\cdot(V(q)-V(p))\big].            \tag{1}
$$
Use $\dot N_p=-P_p DV_p^{\,T}N_p$ and $N_q=N_p-\sigma v$. Equivalently, with $\Delta V=V(q)-V(p)$,
$$
 L_{p,q,\sigma}(V)=-N_p\cdot DV_pN_p
        +2 v\cdot\Delta V/|v|^2
        -2\sigma N_p\cdot(\Delta V-DV_p v)/|v|^2.                       \tag{2}
$$
Thus the functional extends continuously to the focal one when the chord shrinks with a limiting direction. In particular all the following integrals are defined with just finite measures.

Let $F$ be a finite nonnegative measure on these records, including the tangent records, with
$$
            \int L(V)\,dF+\int_S h N\cdot V\,dA=0                       \tag{3}
$$
for every smooth ambient field, where $h$ is bounded. On actual contacts of sign $\sigma$ with $q=p+2\sigma N_p$ let $\nu_\sigma$ be the sum of the two endpoint marginals of the restricted measure. On the strict part,
$$
                h=\tfrac12\sum_{\sigma=\pm1}\sigma
                                \frac{d(\nu_\sigma)_{\rm ac}}{dA}
                       \qquad dA\text{-a.e.}                           \tag{4}
$$
Here the subscript denotes the absolutely continuous part. The ordering of the records does not matter for this formula. It applies even when nonantipodal pairs and focal pressures accumulate at the point with no uniform control on their number or separations.

Moreover, at almost every strict point having a contact of sign $\sigma$, each eigenvalue $k$ of $B$ satisfies
$$
                              \sigma k\ge -1/3 .                       \tag{5}
$$
In particular if there is positive area on the strict part with $h>0$, an actual pair of opposite sheets with this restriction for $\sigma=+1$ is required on positive area, and likewise for the other sign. At any lower reach $r$ the curvature test uses $\sigma r k$, and the coefficient in (4) for the original dimensionless chord price is $1/(2r)$.

## Strict sites and nearby contacts

Fix a strict site $x$ of differentiability of the tangent graph gradient. Use tangent coordinates $w$ with origin $x$, vertical unit vector $n=N(x)$, and write the graph height as $g(w)$. Then
$$
          g(w)=Q(w)+o(|w|^2),\qquad Dg(w)=DQ(w)+o(|w|),
             \qquad Q(w)=-w\cdot B w/2 .
$$
For an actual contact with first foot $x$, the function
$|q-C_\sigma(\,\cdot\,)|^2$ on the surface has a minimum there. Differentiation gives
$$
                     (I+\sigma B)P_x(q-x)=0.
$$
Strictness makes $I+\sigma B$ invertible. Thus $q=x+2\sigma N_x$, since it is different from $x$.

Consider all contacts with at least one endpoint in $B_t(x)$ as $t\downarrow0$. Call contacts of length less than one short and include all focal records there. Short chord lengths are uniformly $o(t)$. Otherwise on a subsequence the second endpoint must still approach $x$ by the antipodal assertion. Writing $\rho=|q-p|\gtrsim t$, both sites are within $O(\rho)$ of $x$, so the two gradient expansions give
$$
                |N_q-N_p|\le\|B\|\,|q-p|+o(\rho)<\rho ,
$$
contrary to $\rho=|N_q-N_p|$. The argument is independent of which foot was in $B_t(x)$.

Long chords tend to length two. We need the more precise statement
$$
                 |P_p(q-p)|+|P_q(q-p)|=o(t).                            \tag{6}
$$
Label the nearby endpoint $p$ for this proof. Let $p=p(w_0)$ with $w_0=O(t)$, and put $M=I+\sigma B$. The center graph satisfies, uniformly for $w=O(t)$,
$$
 \begin{aligned}
     P_x(C_\sigma(p(w))-x)&=M w+o(t),\\
     n\cdot(C_\sigma(p(w))-x)&=\sigma-\tfrac12 w\cdot BM w+o(t^2).
 \end{aligned}                                                        \tag{7}
$$
Set $z=q-C_\sigma(p)$, a unit vector tending to $\sigma n$. For every $w$ and $a=C_\sigma(p(w))-C_\sigma(p)$,
$$
                         2z\cdot a\le |a|^2 .
$$
Choose $w=w_0+t e$ with unit $e$ maximizing $(P_xz)\cdot M e$. The normal component of $a$ is $O(t^2)$, so (7) first gives $|P_x z|=O(t)$ by invertibility. Pass to limits $w_0/t\to b$ and $P_x z/t\to c$ on a subsequence. With $w=w_0+t e$ for any fixed $e$, divide by $t^2$ and let $t$ decrease. The terms linear in $e$ in the limiting inequality must vanish since both signs of arbitrarily small $e$ are allowed. Thus
$$
                     c\cdot M e-\sigma b\cdot BM e=0,
                     \qquad c=\sigma B b .
$$
Hence $z-\sigma N_p=o(t)$, including its normal component since both vectors are unit and tend to $\sigma n$. This proves (6) at the near foot, and at the other by equality of the two tangential chord lengths. The reasoning on arbitrary subsequences gives the uniform assertion.

## The short pressure has vanishing fourth-order density

At an area-typical such $x$, all long endpoint measures have $O(t^2)$ mass in $B_t(x)$ by finite-measure differentiation. Write $\mu$ for the first-site marginal of the short records, counting each focal record once. We show
$$
                             \mu(B_t(x))=o(t^4).                       \tag{8}
$$
Choose a nonnegative smooth cutoff $\chi_t$ equal to one on $B_t(x)$ and supported in $B_{2t}(x)$, with first two derivatives bounded by $C/t,C/t^2$. In the tangent coordinates $(w,z)$ use the ambient field
$$
                         V=\chi_t(w,z)\,(z-Q(w))\,n .
$$
On the surface its magnitude is $o(t^2)$ and its tangential first derivatives are $o(t)$ on the support. By (1) and (6), every long record touching the support contributes $o(t^2)$ individually. Its integral and the area load are $o(t^4)$.

For short records touching the support all endpoints lie in $B_{3t}(x)$, and (2) yields
$$
                       L=-\chi_t(p)(1+\sigma u\cdot Bu)+o(1),         \tag{9}
$$
where for a chord $u$ is the unit direction of its projection on the tangent plane at $x$, and for a tangent record use the analogous projected direction. To verify the second derivative term integrate along the straight chord. The height difference $z-Q(w)$ on the segment is $o(t^2)$ since both endpoint errors have that size and the chord length is $o(t)$. Its derivative in the unit chord direction is $o(t)$: at the first foot this follows from the tangential derivative bound and the normal component of the unit chord being half the chord length. It then holds along the whole segment by the bounded Hessian of $z-Q$. Hence all first and second cutoff derivatives in that term cost $o(1)$. The remaining second derivative tends to $u\cdot Bu$ up to $o(1)$ and the cutoff is $\chi_t(p)+o(1)$. The first derivative terms in (2) give $-\chi_t(p)+o(1)$. The focal computation uses the same estimates directly at the first site.

By strictness $1+\sigma u\cdot Bu\ge1-\|B\|>0$. Substitution into (3) gives
$$
                   \mu(B_t(x))\le o(1)\mu(B_{3t}(x))+o(t^4).
$$
After division by $t^4$ the coefficient of the larger-radius quotient is at most $1/2$ for all sufficiently small $t$, with the additive term tending to zero. Iteration proves (8).

## Recovering the load

Now use $V=n\phi((\,\cdot-x)/t)$ for a fixed nonnegative smooth radial test supported in the unit ball, positive near zero. All short terms are $O(t^{-2})$ on the records meeting its support, hence negligible after integration and division by $t^2$ by (8). In (1) the first-order term on long contacts is uniformly $o(1)$ by (6). The remaining term equals
$$
             -\tfrac{\sigma}{2}\big(N_p\cdot V(p)+N_q\cdot V(q)\big)+o(1)
$$
on those records. The sum of long endpoint measures of sign $\sigma$ restricted to the strict differentiability part equals $\nu_\sigma$ restricted to it by the first contact argument. Thus their absolutely continuous densities agree there, even if the other records accumulate on it. Take $x$ also typical for all these densities and for $h$. Dividing (3) by $t^2$ and passing to the limit gives (4) after cancellation of the positive plane integral of $\phi$.

## Curvature of the opposite sheet

For each sign put $T_\sigma(x)=x+2\sigma N_x$ and let $E$ be the strict sites where the corresponding antipode belongs to $S$ with opposite normal. At area density points of $E$ approximate any tangent direction by secants to $E$. On $E$, $N(T_\sigma(x))=-N(x)$ and the normals are one-Lipschitz in chord distance by the opposing ball inequalities. Thus for any tangent vector $w$,
$$
                       |Bw|\le |(I+2\sigma B)w|.
$$
In a principal direction this gives $(1+\sigma k)(1+3\sigma k)\ge0$, proving (5). In particular $I+2\sigma B$ has all singular values at least $1/3$. On $E$ the map $T_\sigma$ is its own inverse on the paired sites, and both directions are Lipschitz. Thus at almost every point of $E$ the other sheet also has a normal derivative. Differentiating along these same secants gives, after identifying the parallel tangent planes,
$$
           B_{T_\sigma(x)}=-B_x(I+2\sigma B_x)^{-1}.
$$

Formula (4) cannot in general be replaced by zero. On the unit sphere oriented outward take the inward sign and antipodal ordered pairs with first marginal area. The second marginal is the same area and (1) gives (3) with $h=-1$ everywhere. For an example on the strict part use the two flat faces of a rounded slab at separation two. Specifically take the radius-one parallel body of a closed round planar disk of radius three. Its boundary is $C^{1,1}$ and has reach at least one by convexity and the inner unit balls. On a subdisk of one face take area as the first marginal and the perpendicular antipodes on the other face. Equation (3) holds with $h=-1/2$ on the two subdisks and zero elsewhere. The remaining cases in the structural problem include loads where one curvature saturates and the use of actual antipodal contacts in the closed motion.
