# From integrated strain to uniform strain on the identical physical movie

**Proved.** Let $X$ be a smooth compact connected embedded surface without boundary. Use its actual induced metric $g_X$. Let $F_t:X\to Y_t\subset\mathbb R^3$ be smooth embeddings depending continuously in the smooth topology on a compact time interval and starting at inclusion. Assume reach at least $R>0$ throughout. Write $s_t\ge q_t>0$ for the singular values from $g_X$ to Euclidean space. Suppose
$$
     \sup_t\int_X \left[(s_t-1)_++(1-s_t q_t)_+\right]\,dA_X
                              \le I .                                 \tag{1}
$$
For sufficiently small $I>0$ there are smooth embeddings $G_t$ depending continuously in the same topology, starting at inclusion, with
$$
 \begin{aligned}
            G_t(X)&=Y_t,\\
     \sup_{t,x}|G_t(x)-F_t(x)|&\le C_R\sqrt I,\\
       (1-C_R\sqrt I)\,g_X&\le G_t^*e\le(1+C_R\sqrt I)\,g_X .          \tag{2}
 \end{aligned}
$$
Only $R$ enters the constants. In particular this conclusion preserves the entire reach function, diameters and unmarked displacements, with an $O_R(\sqrt I)$ loss in the marked test. No upper bound on the pointwise input strain is needed. At a fixed $X$ this gives a route to uniform refinement at its *unchanging* metric, provided the integrated costs tend to zero with strict room for the marked condition. For $I=0$ the input itself is isometric, by continuity and $s\le1\le sq$.

### Local mean chord distortion

Suppress $t$. Write $l=I^{1/4}$. Use the [two-sided chord estimate](./R940-integrated-one-sided-stretch-and-area-loss-control-every-chord-in-both-directions.md) including its small-chord version (5) and local graph bounds. For any two points in $B=X\cap B_l(x)$ put $d=|y-z|$, $a=|F(y)-F(z)|$. Both lengths are $O_R(l)$, and
$$
                  |a-d|\le C_R(l^3+\sqrt I).                          \tag{3}
$$
The image lies in a single target graph over a disk of radius $C_R l$ around $F(x)$. A stronger **mean** bound holds:
$$
       \int_B\int_B |a^2-d^2|\,dA_y\,dA_z
                       \le C_R l^4(l^4+I).                            \tag{4}
$$

To see this for the positive part of $a-d$, join the base coordinates $u,v$ in the source tangent chart by a Euclidean segment and lift it to the graph. Its length exceeds the chord by at most $C_R l^3$ by the slope bound. The additional image length is bounded above by
$$
            C_R l \int_0^1 (s-1)_+((1-b)u+bv)\,db
$$
in these graph coordinates. For $b\le1/2$ integrate first in $u$, costing at most four times the full integral of the integrand on the chart. For $b\ge1/2$ integrate first in $v$. Area factors are bounded. The double integral of the positive length defect is thus at most $C_R(l^7+l^3 I)$. Multiplication by $a+d\le C_R l$ gives the required half of (4).

For the reverse length defect use $F^{-1}$ on the target disk. Its integrated upper stretch excess is at most $I$ by change of variables in the chord estimate. With target area as measure the identical bound holds on any subset including $F(B)$. To restore the source area weights, note that $F_*(dA_X|_B)$ is dominated by target area on $F(B)$ plus a positive measure of mass at most $I$, by the second term of (1). In the double integral with at least one such excess measure, the integrand in (4) is bounded by $C_R l^2$ on $F(B)\times F(B)$. Hence the additional cost is at most $C_R l^2(l^2 I+I^2)$. This proves (4).

### Smoothed differential at every foot

Fix a smooth nonnegative radial ambient kernel supported in the unit ball and positive on the half ball, writing it as $K(|z|^2)$. On $X$ use the probability measure
$$
       d\mu_x(y)=\frac{ K(|y-x|^2/l^2)\,dA_y}
                            {\int_X K(|z-x|^2/l^2)\,dA_z}.
$$
Write $B_F(x)=\int F\,d\mu_x$ and use $B_X$ for the same formula with the identity. The denominator is comparable to $l^2$. Differentiating $\mu_x$ in any unit tangent $v$ gives a signed measure $\nu_v$ of total mass zero, supported in $\overline B$, with area density bounded by $C_R l^{-3}$. The derivative-product identity yields
$$
 |dB_F(v)|^2-|dB_X(v)|^2=-\tfrac12\iint (a^2-d^2)\,d\nu_v\,d\nu_v
                  =O_R(l^2+I/l^2)=O_R(l^2)                            \tag{5}
$$
by (4).

For clarity the identity average satisfies $|dB_X(v)|^2=1+O_R(l^2)$. Write $y=x+(u,f(u))$ in a fixed frame at the point of evaluation, with $f(0)=0$, $Df(0)=0$, $|f|\le C_R l^2$, $|Df|\le C_R l$ on this patch. In $u/l$ variables the kernel argument differs from its flat value by $O_R(l^2)$ and the area factor from one by $O_R(l^2)$. The derivative of the unnormalized weight is
$-2 K'(|y-x|^2/l^2)(u\cdot v)/l^2$.
In the scaled variables, after multiplication by $l$, this also differs by $O_R(l^2)$ from the flat formula. The normalized first moment derivative in the tangent plane therefore differs by $O_R(l^2)$ from the flat derivative $v$ (translation of the planar probability kernel). The normal derivative is $O_R(l)$ by the height bound and total variation of $\nu_v$. These arguments require only the slope and height bounds. They also show that the tangential part of $B_X(x)-x$ is $O_R(l^3)$ and its full norm $O_R(l^2)$.

### Position and projection

Here a crude smoothing loss of order $l$ can be improved to order $l^2$. In the source tangent chart use the two sites $z_i$ over the vectors $(l/2)e_i$ for two orthogonal unit vectors. Put $w_i=F(z_i)-F(x)$. By (3) and polarization,
$$
 \big|\langle B_F(x)-F(x),w_i\rangle
      -\langle B_X(x)-x,z_i-x\rangle\big|\le C_R(l^4+l\sqrt I).
$$
The second inner product is $O_R(l^4)$. The $w_i/l$ have Gram matrix tending uniformly to $I_2/4$ by (3), and their normal components in the target frame at $F(x)$ after division by $l$ are $O_R(l)$. The normal component of $B_F(x)-F(x)$ is itself $O_R(l^2)$ by the target graph. Resolving in this frame gives $|B_F(x)-F(x)|\le C_R(l^3+\sqrt I+l^2)=O_R(l^2)$.

Project $B_F$ by the smooth nearest map of $Y_t$, obtaining $P_F$. Projection moves the point by $O_R(l^2)$. The component of $dB_F(v)$ along the normal at $F(x)$ is $O_R(l)$, by integrating the normal heights against $\nu_v$. The normal at $P_F(x)$ differs by $O_R(l^2)$ since the chord is that small. Thus orthogonal projection onto this new tangent plane loses only $O_R(l^2)$ in the squared norm. The remaining factor in the derivative of nearest projection differs from the identity on this plane by $O_R(l^2)$ by the curvature bound and signed distance. Together with (5) this gives the asserted squared-speed estimate for $P_F$. This local diffeomorphism of compact surfaces is homotopic to $F$ by projection of straight segments and hence is a single-sheeted covering by degree. The same applies to $P_X$.

Finally set $G_t=P_{F_t}\circ P_X^{-1}$. This fixes the initial position. Its metric estimate follows by division of the two uniform inequalities. For position comparison, $|P_X^{-1}(x)-x|\le C_R l^2$ and the chord estimate for $F_t$ on such a pair gives a further $O_R(l^2)$, with no bound on its pointwise Lipschitz constant. Smooth dependence of nearest projections on these smooth surfaces locally in their tubes, by normal-coordinate inversion, gives the asserted time continuity. This proves (2).

The calculation concerns a sufficient convergence objective, not any particular computed fit. It uses the integrated loss at every time. It does not infer convergence from a small average at finitely many stations.
