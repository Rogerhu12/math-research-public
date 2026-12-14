# Two matching directions or four crossing directions determine the optimal common metric

**Proved.** Let $G_t(x)$ be the continuous positive definite first forms of any compact family of placements on a compact smooth surface. This includes continuous time. The optimal **relative** Gram error over all smooth common metrics, as an infimum, has an exact formula involving no unknown metric. A worst test uses a single material point, with either one direction in two positions or four directions on two intersecting chords. Four positions can be necessary even for a smooth path of embedded spheres of reach one. We also obtain the one-sided derivative of the fully reoptimized error.

Here there is no orbit, angle or symmetry restriction on the comparison tensor. For the specialized rotational diagonal problem see the [three-angle theorem](./R940-three-angles-sharply-determine-the-best-rotational-metric-of-a-whole-parallel-and-a-regular-unit-tangent-sphere.md).

## Exact tests

Fix any auxiliary smooth metric. At a material point choose unit vectors $v_i$ in that metric, times $t_i$ and two groups of nonnegative weights, each totaling one. The only coupling is
$$
             \sum_+ a_i v_i\otimes v_i=\sum_- b_i v_i\otimes v_i.       \tag{1}
$$
Write
$$
 A=\sum_+a_i G_{t_i}(v_i,v_i),\qquad B=\sum_- b_i G_{t_i}(v_i,v_i).
$$
For $\mathcal E(g)=\sup_{x,t,v\ne0}|G_t(x)(v,v)/g_x(v,v)-1|$ the answer is
$$
         \boxed{\displaystyle\inf_{g\ {\rm smooth}}\mathcal E(g)
              =\max_{x,\ {\rm tests}}\frac{A-B}{A+B}}.                 \tag{2}
$$
In particular a smooth metric with error strictly below a given target exists exactly when the maximum is strictly below it.

It suffices to take **one term per group in the same unoriented direction**, or **two terms per group** as follows. In an auxiliary orthonormal frame send the line of $(\cos\theta,\sin\theta)$ to $(\cos 2\theta,\sin 2\theta)$. Take two chords of this circle with distinct endpoints crossing in their interiors. The first chord gives the positive directions, the second the negative ones. The two pairs of weights are the barycentric coordinates of the intersection. Times may repeat. Only these two types are needed, and their maximum in (2) is attained.

## Proof

For any admissible error $q<1$, (1) implies $A/(1+q)\le B/(1-q)$ by direct comparison with $g$. Such a $q$ always exists by taking a sufficiently large multiple of the auxiliary metric. Now work at one point with symmetric $2\times2$ variables $T$. Put $P_v=vv^\top$, and let $q_0$ be the optimal error there. A minimizer exists since for $q$ bounded away from one the feasible $T$ are uniformly bounded and positive definite. Consider
$$
 \Phi(T)=\max_{t,v,\pm}
 \left\{G_t(v,v)-(1+q_0)T(v,v),\
             (1-q_0)T(v,v)-G_t(v,v)\right\}
$$
over all auxiliary unit directions. Its minimum is zero. A strictly negative value would imply positive definiteness and allow a smaller error, and is impossible also at $q_0=0$.

At a minimizer the active gradients $-(1+q_0)P_v$ and $(1-q_0)P_v$ have zero in their convex hull. Indeed a strict separating direction would decrease all active values uniformly. By compactness it would decrease all sufficiently near-active values as well, and a small step would lower the maximum. In the three-dimensional space of symmetric matrices at most four active gradients suffice. One can simply eliminate affine dependences from a convex combination until at most four coefficients remain. The hull of the compact active set is compact by this same reduction.

The two weighted sums are equal after their respective factors $1\pm q_0$. Their traces match, so separately normalizing the two groups gives precisely (1). Activity gives
$$
          A=(1+q_0)\sum_+ a_iT(v_i,v_i),\qquad
          B=(1-q_0)\sum_- b_iT(v_i,v_i),
$$
and hence equality in (2) at this point. Since $P_v$ has trace one, its two free coordinates $(P_{11}-P_{22},2P_{12})$ are exactly the circle coordinates above. If either group has a single direction, extremality on the circle forces every direction to agree. If a direction occurs on both sides, those two active terms alone already suffice. In every remaining case there are two distinct endpoints on each side, positive weights, and intersecting chords as stated.

Over the whole surface use the compact space of tests with at most two entries in each group, allowing zero weights and coincident directions. The maximum exists. The pointwise argument just given realizes it in the indicated restricted types. For any strictly larger tolerance less than one, extend a feasible tensor at each point by constant coefficients in a local chart. Strict inequalities persist on a neighborhood uniformly in time by compactness. A smooth partition of unity combines these tensors because the inequalities at a fixed tolerance are linear in the comparison metric. This proves (2). It does not require that a smooth minimizer attain the infimum.

## Sensitivity with no derivative of a fitted center

Suppose $G_t$ varies with a scalar parameter $s$ with uniform first derivative at zero. The right derivative of (2) is
$$
    \max_{\text{maximizing tests at }0}
          \frac{2(B\dot A-A\dot B)}{(A+B)^2}.                         \tag{3}
$$
Use the compact two-plus-two test space including degeneracies. For the lower bound fix any maximizing test. For the upper bound pass to a convergent subsequence of maximizers at $s\downarrow0$. Their limit is maximizing at zero and the expansion of the ratio is uniform. For a position update $F_t+sW_t$, each directional term has derivative $2\langle dF_t(v),dW_t(v)\rangle$. Thus each worst test gives a sparse row coupling at most four physical positions. Keeping only pairwise contacts as in the [first seventeen-position search](../notes/R940-paired-and-crossing-material-directions-on-the-seventeen-physical-positions.md) can omit necessary directions.

## Four are necessary on actual smooth closed surfaces

Take the unit round material sphere, with horizontal unit vectors $e_1,e_2$ and $u_\pm=(e_1\pm e_2)/\sqrt 2$. For any of these vectors $u$ use round latitude $x\in[-\pi/2,\pi/2]$ with pole $u$. Preserve longitude and replace latitude by
$$
          f(x)=x+\alpha\sin x\cos^3 x .
$$
Fix $0<q\le1/2$. For $e_1,e_2$ take $\alpha=\sqrt{1+q}-1=:a$. For $u_\pm$ take $\alpha=\sqrt{1-q}-1=:-d$. These are smooth diffeomorphisms to the same embedded unit sphere, with reach one. Indeed in polar distance the new polar distance is a smooth odd function with derivative one at the pole. The derivative of $\sin x\cos^3 x$ is $y(4y-3)$ for $y=\cos^2 x$, in $[-9/16,1]$. Since $9d/16<a<d$, the meridional speed lies in $[\sqrt{1-q},\sqrt{1+q}]$. Equality is possible only at $x=0$ and on the indicated side. For $x\ge0$ let $X=\pi/2-x,\ Y=\pi/2-f(x)$. The angular speed $\sin Y/\sin X$ lies between $1$ and $Y/X$ by monotonicity and concavity of sine, and the latter ratio is an average of the meridional speed. At a pole the limiting ratio is one. Oddness covers the other hemisphere. Consequently the round comparison metric has error at most $q$, and equality is possible only in the meridional direction on the corresponding equator.

At the north pole for the original vertical axis, the four forms are
$$
 I+q P_{e_1},\quad I+q P_{e_2},\quad I-q P_{u_+},\quad I-q P_{u_-}.
$$
The equal weights on each side satisfy (1), giving (2) exactly $q$. At any maximizing point all terms with positive weight must attain their signed round bounds, by equality in the comparison with the round metric. A positive and a negative equator meet only at the two original vertical poles. At each, (1) requires both positive directions and both negative directions, because these pairs are opposite diameters of the doubled-angle circle with different endpoints. Hence any proper subset has strictly smaller optimum. For a smooth continuous-time example, use four disjoint smooth amplitude pulses from zero to the specified $\alpha$ and back, each attaining its extremal amplitude once. At intermediate amplitudes both bounds are strict everywhere. The same argument requires all four peak times.

The last example isolates sharpness of the metric test. Its image is constant. Neither a large marked motion nor a changing image is inferred from it.
