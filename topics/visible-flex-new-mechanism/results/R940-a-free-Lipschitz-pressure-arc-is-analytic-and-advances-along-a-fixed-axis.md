# A free Lipschitz pressure arc is analytic and advances along a fixed axis

**Proved.** Use the [$C^{1,1}$ pressure identity](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md) on a surface $S$ of reach at least $r$, with $T$ there zero (we use $T$ below for a unit tangent). Allow a value load $\lambda$ absolutely continuous with respect to surface area. Assume no radius-$r$ supporting ball has two distinct feet. Suppose in an open spatial region the position support is contained in a locally Lipschitz graph arc on $S$, with no other pressure entering the region. More precisely use a connected relatively closed arc in the region, locally a Lipschitz graph over a straight line, without endpoints in the region. We also allow a circle. Then either the arc carries no pressure, or the entire arc is **real analytic** and carries both signs with positive analytic arclength densities.

In the latter case orient the arc, write $x=x(s)$ in arclength, $T=x'$, $N$ the surface normal, $W=N\times T$, and let $\mu$ be total pressure per unit length. There are constant vectors $J,K$ with
$$
  J\cdot T=\mu,\qquad J\cdot W=0,\qquad
  |K-x\times J|=r\mu,\qquad
               0<|K\cdot J|\le r\mu^2 .                             \tag{1}
$$
Thus a circle is impossible, and every connected free arc has length at most
$$
      \operatorname{diam}(S)|J|\sqrt{r/|K\cdot J|}.
$$
In particular no infinitely long isolated strand winding through a bounded piece of the surface is possible. The result does not assume principal directions at any point of the carrier. It uses the zero area of the *arc*, with no area restriction on the support outside the region. It applies also with zero external load in the region.

## The two conserved vectors

The value load vanishes off the arc in this region by the distributional identity, and on it by absolute continuity. Denote the projected positive measure by $\nu$, and write
$$
            M=\int u\otimes u\,dF,\qquad
            B=\int \sigma u\otimes u\,dF
$$
as matrix measures on the arc (integrating out directions and signs). Put $A=2M-N\otimes N\,\nu$. Work on a local graph, with coordinate $z=e\cdot x$ for a constant vector $e$ such that $e\cdot T$ is bounded below by a positive number almost everywhere. We can vary $e$ in an open cone. Push the measures to this coordinate, indicated temporarily by brackets. Testing translations times scalar functions of $z$ gives
$$
       [A e] + r [N B(e,e)]'= J\,dz .                                \tag{2}
$$
Here the prime on a pushed measure is distributional differentiation in $z$. Indeed the first derivative of the left side vanishes. Spatial cutoffs can be taken identically one on the part of the arc under test and supported in the graph neighborhood. Thus $[N B(e,e)]$ has a locally bounded-variation density $H_e$, since it has measure derivative (subtract the cumulative integral of the derivative and the difference is constant).

The constant $J$ is intrinsic to the oriented arc. Pair it with any translation vector and evaluate the original pressure functional on that vector times a scalar transition from zero to one along the oriented graph, using the two derivative terms only. Formula (2) gives the pairing, as the first derivative of the transition has integral one. Two such transitions on a common graph patch give the same value since their difference is a compactly supported test along the arc, with ambient cutoffs made away from pressure. This argument also compares different axes $e$: at both ends the transitions are constant in whole neighborhoods of the arc. It gives agreement on overlaps and around the circle. The same reasoning applies to rotations below, since the pressure functional on any rigid field has pointwise zero integrand where the multiplier is constant.

Use next the rotation $\omega\times x$ times a scalar function of $z$. With $x_z=dx/dz$, the corresponding constant vector satisfies
$$
             K\,dz=x\times J\,dz+
                  r x_z\times H_e\,dz-2r[(B e)\times N].             \tag{3}
$$
Indeed differentiating the rotation in the mixed second derivative contributes $-2r[(B e)\times N]$. For the other terms use (2) and the product rule on $x\times H_e$. That rule holds for Lipschitz $x$ and a bounded-variation density by ordinary regularization, or one-dimensional integration by parts.

Finally test the dilation field $x$ times a scalar function $\psi(z)$. The constant multiplier contributes $\psi\,d\nu$, since $L_x=1$. The mixed term vanishes by $u\cdot N=0$. Thus
$$
       0=\int\psi\,d[\nu]+\int \psi'(x\cdot J+r x_z\cdot H_e)\,dz .
$$
The last dot product vanishes almost everywhere: $H_e$ is normal, and $x_z$ is tangent to $S$. Hence $[\nu]=(x_z\cdot J)\,dz$. In arclength $\nu=\mu\,ds$ with $\mu=T\cdot J\ge0$. In particular **all** the measures on the arc are now absolutely continuous in arclength, including any that were initially allowed to be singular.

## The transverse slots

Now write $M,B$ for arclength densities. At almost every point put $q=e\cdot T$, and let $\Pi$ project to the tangent plane of $S$. Equations (2) and (3) give
$$
 \begin{aligned}
   \Pi J&=2M e/q+r N' B(e,e)/q^2,\\
   K-x\times J&=r T\times N\,B(e,e)/q^2-2r(B e)\times N/q ,
 \end{aligned}                                                       \tag{4}
$$
with $N'$ now the arclength derivative. For the first equation, $H_e=N B(e,e)/q$ has measure derivative, so differentiation followed by tangential projection retains only the term with $N'$. This uses Lipschitz continuity of $N$ along the arc. Take a countable dense subset of the cone and use polynomial identities after clearing denominators. Then at a common full-measure set both equations hold for every $e$ with $q\ne0$, in particular $e=T+tW$ for every $t$.

The quadratic coefficient in the second equation gives $B(W,W)=0$. Write $a=B(T,T)$, $b=B(T,W)$. Orthogonality of opposite signs at identical sites, proved by (6) in the [rolling center argument](./R940-rolling-centers-localize-pure-pressure-even-at-C11-regularity.md), gives
$$
 a^2+4b^2=\mu^2\qquad\text{and}\qquad \mu M=B^2+b^2 I \quad\text{on the tangent plane}.
$$
To specify the second relation precisely, the identities needed here are
$$
               M(T,W)=ab/\mu,\qquad M(W,W)=2b^2/\mu
                         \quad(\mu>0).                               \tag{5}
$$
When both signs are present $B$ has eigenvalues the positive density and the negative of the other density, and $M$ is its matrix absolute value. Their absolute sum is $\mu$ and their product is $-b^2$. Hence $\mu M=B^2+b^2 I$ in the tangent plane, proving the identities. With a single sign the vanishing $WW$ slot forces the line to be $T$ and the formulas persist.

The linear coefficient in the first equation of (4) gives $MW+rbN'=0$. Wherever $b\ne0$ this yields
$$
               r N'=-(aT+2bW)/\mu .                                \tag{6}
$$
If $b=0$ and $\mu>0$, then $M=\mu T\otimes T$ and $|a|=\mu$. Dot the first equation at $e=T$ with $T$ and use $J\cdot T=\mu$. This gives $rN'\cdot T=-a/\mu$, of absolute value one. Since $|N'|\le1/r$ by the opposing balls, (6) persists. Now (4) at $e=T$ gives $J\cdot W=0$ and
$$
                  K-x\times J=r a W-2r b T,\qquad
                       K\cdot J=-2r b\mu .                           \tag{7}
$$
At zero density both right sides in (4) vanish. Thus $\mu$ has the continuous representative $|K-x\times J|/r$ on the entire graph.

## Extension along the graph

On any open interval of positive density, $T=(J-(J\cdot N)N)/\mu$ is locally Lipschitz after taking the continuous representative. Hence $a,b$ in (7) are continuous there. If $K\cdot J=0$, then $b=0$ and $a/\mu$ has constant sign on that interval. By (6) one of $x\pm rN$ is constant, contradicting the absence of double feet. As soon as there is any mass, $K\cdot J\ne0$. The bound $2|b|\le\mu$ gives (1) and the resulting fixed positive lower bound extends across the entire connected graph by continuity. Both signs have positive densities since $b\ne0$.

Finally $x'=T$, (6), the formulas for $\mu,T$ and (7) form an ordinary differential equation with analytic right hand side in $x,N$ throughout this positive region. Analyticity also follows by extending the formulas to a small complex neighborhood using a local square root for $\mu$, then iterating the integral equation on a sufficiently small complex time disk by contraction. The pressure densities are $(\mu\pm a)/2$. Integrating $J\cdot T=\mu$ proves the length and nonclosure assertions. This leaves open nonisolated sheets of arcs, junctions, and supports without such a local graph description.
