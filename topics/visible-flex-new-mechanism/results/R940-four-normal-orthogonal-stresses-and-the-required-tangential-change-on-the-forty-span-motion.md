# Four normal-orthogonal stresses and the required tangential change

## Exact elimination of arbitrary infinitesimal normal changes

**Proved.** At one material point consider a compact continuous family of first and second forms $G_t,B_t$ of immersions $X_t$ in three-space. Write $B_t=N_t\cdot d^2 X_t$ for the second form. Use an orthonormal basis for a fixed auxiliary metric on this plane. A normal displacement $wN_t$ changes the first form by $-2wB_t$ at first order. For a symmetric matrix $E$ put
$$
  v(E)=\left(\frac{E_{11}+E_{22}}2,\frac{E_{11}-E_{22}}2,E_{12}\right),
  \qquad \|v(E)\|=|v_0|+\sqrt{v_1^2+v_2^2}.
$$
This is the operator norm. For the dual pairing with $s$ use
$$
   S(s)=\tfrac12\begin{pmatrix}s_0+s_1&s_2\\s_2&s_0-s_1\end{pmatrix},
   \qquad \|s\|_*=\max\left(|s_0|,\sqrt{s_1^2+s_2^2}\right).
$$
Then $s\cdot v(E)=\operatorname{tr}(S(s)E)$ and the dual norm is the nuclear norm of $S(s)$.

The exact absolute error after eliminating a common symmetric tensor and all scalar normal changes satisfies
$$
 \inf_{D,w}\sup_t\|v(G_t-D-2w_t B_t)\|
     =\max\sum_{i=1}^m s_i\cdot v(G_{t_i}),                            \tag{1}
$$
where $m\le4$ and
$$
 \sum_i s_i=0,\qquad \sum_i\|s_i\|_*\le1,\qquad
 s_i\cdot v(B_{t_i})=0\quad\text{at each selected time}.
$$
The infimum is unchanged if the $w_t$ must be continuous. This model allows any $D$ and measures absolute error in the indicated frame. Relative error on actual placements is treated below.

**Proof.** For fixed $D,t$ the distance of $v(G_t-D)$ to the span of $v(B_t)$ is the support function of the dual unit ball intersected with the orthogonal complement of that span. This follows from separation in the quotient norm, and includes $B_t=0$. If a larger strict tolerance is feasible at each time, a locally constant choice of $w$ near each time works with that tolerance. A partition of unity and convexity give a continuous choice. Thus the left side is the infimum over $v(D)$ of the maximum of the affine functions $s\cdot v(G_t-D)$ on the compact set of admissible $(t,s)$.

The maximum grows coercively on the linear span of these $s$. Indeed $\max |s\cdot z|$ is a norm there and all $s\cdot v(G_t)$ are uniformly bounded. Components of $v(D)$ perpendicular to the span are immaterial. At a minimizer the active $s$ have zero in their convex hull, since otherwise a strict separating vector would permit a small decrease by compactness. At most four of them are needed in dimension three. Absorb their nonnegative weights in the $s_i$. The common tensor cancels and gives equality. The reverse inequality follows by direct pairing.

For computation put $v(B_t)=(c,b)$ where $b\in\mathbb R^2$, and $v(G_t-D)=(a,x)$. Write $s=(\sigma,u)$. If $c\ne0$, the planar support calculation maximizes
$$
                (x-ab/c)\cdot u,\qquad |u|\le1,\quad |b\cdot u|\le |c|.
$$
The unconstrained disk optimizer suffices when it lies in the strip. Otherwise check the endpoints of the two chords cut by the strip. Restore $\sigma=-b\cdot u/c$. At $c=0$ take $\sigma$ of the sign of $a$ and maximize on the unit disk in $b^\perp$. This leaves a three-variable minimization, including at the parabolic and flat positions.

## Consequences on true positions

Fix any nonzero test in (1) of positive work. Suppress the time argument and use subscripts for its selected times. Set
$$
 W=\sum_i s_i\cdot v(G_i),\quad M=\sum_i\|s_i\|_*,
 \quad r=W/M,\qquad C_i=B_iG_i^{-1}B_i .
$$
Let $c_0,c_1,c_2$ be upper bounds for the operator norms of $G_i,B_i,C_i$, respectively. Let
$$
 P=\sum_i\max(0,-s_i\cdot v(C_i)),\qquad
 Q=\sum_i\max\left(0,\frac{\sqrt{s_{i1}^2+s_{i2}^2}-s_{i0}}2\right).
$$

### True normal graphs

Suppose $Y_i=X_i+w_iN_i$ with $|w_i|\le a$ and $|dw_i|\le d$ at the point, in physical length units and the auxiliary frame. Then
$$
   Y_i^*e=G_i-2w_iB_i+w_i^2C_i+dw_i\otimes dw_i .
$$
This follows by $dN_i=-dX_i G_i^{-1}B_i$ and orthogonality. Pairing with $S(s_i)$ eliminates the whole linear term. The least eigenvalue of each stress controls the gradient contribution. If a common metric gives relative error $\epsilon<1$, it is bounded above here by
$$
  \frac{L}{1-\epsilon}I,\qquad L=c_0+2ac_1+a^2c_2+d^2.
$$
Subtract it before pairing the first forms. The sum has absolute value at most $\epsilon ML/(1-\epsilon)$, since the stresses sum to zero. Hence, for $z=r-(a^2P+d^2Q)/M>0$,
$$
                        \epsilon\ge z/(L+z).                            \tag{2}
$$

### General changes with a derivative bound

For arbitrary positions $Y_i=X_i+U_i$, suppose $\|dU_i\|_{\rm op}\le h$. Let $\Pi_i$ be orthogonal projection onto the old tangent plane. Define
$$
       \delta=\max_i\inf_{\lambda\in\mathbb R}
                     \|\Pi_i dU_i-\lambda dN_i\|_{\rm op}.
$$
The normal part of $dU_i$ makes no linear contribution to the first form. In the tangential part subtract any multiple of $dN_i$ before pricing, since its contribution pairs to zero. The linear and quadratic work losses are at most $M(2\sqrt{c_0}\,\delta+h^2)$. The common metric is bounded by $(\sqrt{c_0}+h)^2 I/(1-\epsilon)$. Thus
$$
       \delta\ge
 \frac{r-h^2-\epsilon(\sqrt{c_0}+h)^2/(1-\epsilon)}
      {2\sqrt{c_0}} .                                                   \tag{3}
$$
This is a bound on tangential derivatives modulo the changes contributed by arbitrary scalar normal shifts. It makes no assumption of an integrable prescribed normal profile.

## Application to the actual forty-span motion

**Interval-certified lower bounds.** Take the [full physical array, compact fields, and old auxiliary middle metric](./R940-a-four-direction-test-and-the-true-endpoint-budget-on-the-40-span-closed-motion.md) for the forty-span trajectory. Use angular interval $j=33$ with local variable $x=-1$ and radial interval $k=53$ with local variable $u=1/2$, in the fine verification mesh. Use time in units of one link, with the whole motion spanning $[0,142]$. Use only times $0,1,23,106$. In an orthonormal frame of the auxiliary middle metric at this point,
$$
              r>75.24438046\times10^{-6}.
$$
This is a lower bound for (1) even if the normal shift is unbounded and is separately chosen at every time. It only concerns the **linear** normal change. For the actual nonlinear graphs (2) gives these strict lower bounds in ppm for any common relative comparison.

| $a$ | $d=.00036$ | $d=.004$ | $d=.008$ |
|---|---:|---:|---:|
| $.0002174$ | 74.9900 | 67.0668 | 43.1039 |
| $.001$ | 73.1835 | 65.3013 | 41.4624 |
| $.0054$ | 30.3654 | 22.7079 | — |

For arbitrary position updates reaching one ppm, (3) gives necessary tangential derivative changes.

| Upper bound $h$ on the derivative change | Strict lower bound on $\delta$ in ppm |
|---|---:|
| $.001$ | 36.6200 |
| $.003$ | 32.6181 |
| $.0054$ | 22.5360 |
| $.008$ | 5.1139 |

These bounds use no reach assumption and no restriction on the choice of comparison metric. The entries apply to the specified original trajectory as the center of the updates. They do not exclude larger changes or a new center.

### Reproducible witness

The [search](../scripts/r940_eliminate_independent_normal_displacements_before_the_common_tensor_fit_at_all_143_nodes.py) at 6c7716ea277dc9673f7afc0967979c206ce6a019 in [run 49257851538](https://github.com/Rogerhu12/math-research-public/actions/runs/49257851538), job 151543974276, tried 106 labels selected using the original common-metric discrepancy on a finer spatial grid. It sampled at half-link times for both halves and saved a floating-point stress in normal-stress.npz. The search is only a way of locating a test. Neither its upper estimates nor optimality is required.

| Object | SHA-256 |
|---|---|
| Archive 16736676687 | a256400650041364a59293ebb5441f24ef60a824b1e4bb08648751201b50cc98 |
| File | c94f19310ed79a4d9749b98c0cb08fbeaab29c61315c17d8b26e900ea3852ee8 |
| Little-endian binary64 search records | da04d78f7fc822845ca71511998eff1a74f6e2ea473835c35120fe55e6a4c6dc |

The [interval verifier](../scripts/r940_certify_the_eliminated_normal_pressure_and_the_missing_tangential_strain_of_the_40_span_motion.py) at 41f9b35d535c80d0f2ab4e561ed85c1dc6af61bc in [run 49258213914](https://github.com/Rogerhu12/math-research-public/actions/runs/49258213914), job 151545217255, reconstructs the exact two-jets using the same physical position reader and [curvature computation](./R940-one-material-tensor-for-the-72-control-sphere-motion-with-a-sharp-two-pose-test.md). Its additions to the raw second derivatives are tangential, so disappear after the normal projection. It applies the same triangular basis change at each time, obtained by Gram–Schmidt from the auxiliary reference at the point. With the indicated normal it computes $B_i$ and uses the two-dimensional identity
$$
 C_i=\operatorname{tr}(G_i^{-1}B_i)B_i-\frac{\det B_i}{\det G_i}G_i .
$$
A reversal of the chosen normal has no effect on the test.

Use the four rows of the saved stress with maximum component modulus above $10^{-10}$ as exact dyadic input $q_i$. Their final stresses are defined by
$$
 b_i=v(B_i),\qquad P_i=I-\frac{b_i b_i^\top}{b_i^\top b_i},\qquad
 z_*=\left(\sum_i P_i\right)^{-1}\sum_i P_i q_i,\qquad
 s_i=P_i(q_i-z_*).
$$
The denominators are strictly positive and the solve is nonsingular by interval arithmetic. Thus the exact vectors satisfy the four orthogonality equations and the exact sum is zero. There is no tolerance in these equalities. The verifier uses the sum of upper bounds on the four dual norms in place of $M$. In particular it divides the full positive numerator $W-a^2P-d^2Q$ by this upper bound after using upper bounds on $P,Q$. It obtains the stated lower bound on $r$, with $c_0<1.000063$, $c_1<3.321626$ and $c_2<11.033409$. The tables use the unrounded enclosures.