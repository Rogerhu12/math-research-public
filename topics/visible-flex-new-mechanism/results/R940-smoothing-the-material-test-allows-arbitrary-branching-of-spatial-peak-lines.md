# Removing the line count near simultaneous peaks by a smoothing in material coordinates

**Proved.** Use the [full jet graphs and sphere setting](./R940-on-a-sphere-the-two-peak-pressures-and-their-mixed-moment-can-vanish-only-with-oriented-cancellation.md) and the same strict geometric margins for a sequence tending to the infimum. Suppose this infimum is positive. Take $u=\sqrt{1+e_*}, l=\sqrt{1-e_*}$ and let $D$ on each graph be the feet of simultaneous upper and lower peaks. We show that the following conditions cannot hold graph by graph.

* On $D$ at each imposed mirror the two signs give one spatial line each and these are distinct. This condition is omitted for a search without the spatial mirrors.
* In an open neighborhood of $D$ there is a continuous field $R$ of isometries of the material tangent planes into the spatial tangent planes at the limiting positions $X(p)$. Use the equivariant field in the mirror setting. For every upper test there, $Av=uR v$.
* In this neighborhood, almost everywhere, put $S=\mathrm{sym}(R^*dX)$, with adjoints in $g$ and the Euclidean metric. Require
$$
                S\ge lI,\qquad \mathrm{tr}\, S\ge 2l+\gamma                  \tag{1}
$$
for some $\gamma>0$. One may always shrink the neighborhood first. There is no common $\gamma$ requirement between graphs.

In particular one can have **arbitrarily many signed peak lines at a foot**, even whole circles, away from the mirrors. There is no assumed $C^1$ regularity of the position projection. No alignment of the lower test differentials is required. A convenient stronger sufficient condition for the last two assumptions is a common continuous polar isometry for all jets in this neighborhood, with no jet having both speeds $l$ there. Indeed on a smaller compact neighborhood the trace gap then holds by compactness, and the closed convex matrix inequalities on the symmetric parts pass to $dX$ by local averaging. To see the passage directly use charts with continuous orthonormal frames. On small balls the corresponding inequalities with frames frozen have errors tending uniformly to zero for the approximating jets, by compact graph convergence. Integrating against nonnegative smooth test functions and using distributional convergence of the derivatives gives the inequalities almost everywhere.

## Separation without deciding on any line fields

Work at one graph. All signed tests use the normalization of (3) in the sphere pressure test. Its full linear tests with fields $W,V$ are allowed, together with the same positive spatial squares supported off the mirrors and meeting the image only in a smaller open neighborhood of $D$ with closure in the one above. First we prove a strict choice. Suppose separation gives the measure $\tau$ of that proof, with spatial tensor $T$ and material tensor $U$. The positivity test gives $T\ge0$ off the mirrors in the smaller neighborhood, with no restriction on the number of lines. Outside $D$ there is locally just one sign or no tests.

Here are details of the one change needed at the mirrors. At a point of $D$ on a mirror the central two lines are distinct and one is normal to the mirror. On that plane any point nearby with both signs has the same uniqueness and separation by hypothesis. Testing with the normal coordinate as in the sphere pressure proof eliminates the transverse column of $T$ on the plane. At a point with a single sign there, every slot carrying mass must therefore be tangent. If the negative central line is normal then locally there is no negative mass on this plane. At an intersection at most one of the two mirrors can carry negative mass locally. On that one the negative slots carrying mass are tangent and the positive ones have zero mass by transversality. The other plane has zero negative mass nearby in this case: its transverse direction is the negative central line, while any positive slots on it must be tangent to that other plane. In using the strip argument below such positive slots are permitted and assigned to the positive part.

Near a point with possible negative plane mass let $n$ be that plane's normal. Write $T=T_+-T_-$ by its spectral parts. The negative part is carried by the plane with zero normal component. Off the plane the positive part equals $T$. In this region, measured against the projected unsigned slot mass, denote the two scalar sign densities by $a,b$. Then $b\le a$ by the trace inequality. Where positive directions are within sine $\epsilon$ of $n$ and negative directions within sine $\epsilon$ of its orthogonal complement, we have
$$
          n^t T_+ n\ge(1-2\epsilon^2)a,\qquad
       \mathrm{tr}((I-n\otimes n)T_+)\le\epsilon^2 a .
$$
These cones hold with $\epsilon<1/4$ on a fixed small neighborhood by closedness. They hold with arbitrarily small $\epsilon$ near compact pieces of the support of $T_-$, since a negative slot is present there and any positive direction there is normal. Positive semidefiniteness bounds the tangential part of $T_+ n$ by the square root of the product of the two displayed component traces. The same strip argument as in the sphere pressure test thus applies to the spectral parts themselves. Namely $\mathrm{div}(T_+n)=0$ bounds the mass of $n^t T_+n$ in a strip of width $s$ on smaller balls by $O(s)$. The tangential derivative contribution of a strip cutoff is a bounded measure in the limit, supported on $\mathrm{supp}\, T_-$ by equilibrium, of variation at most $C\epsilon$ near each fixed compact portion of that support. Hence it vanishes. This proves separate equilibrium of the two parts even with branching off the plane.

As in that proof radial tests give $T=0$, and the trace-free material equilibrium gives $U=0$. We also have the zero mixed measure $\int\sigma\,Av\otimes v\,d\tau=0$. This already contradicts the upper alignment: at each conditional measure both signs have the same mass by the trace, the upper slots have $\langle Av,Rv\rangle=u$ and the lower slots have $\langle Av,Rv\rangle\le l$. Thus finite strict fields exist. Call their strict margin $8d>0$. In all subsequent estimates one can reduce $d$. Making any of the positive squares smaller can only improve an upper test. A lower test may lose a fixed bounded amount if we do that.

## A material test selecting at most two directions

Take two further nested invariant neighborhoods of the amplitude incidences in the original graph, with closures inside the region of (1). Take a smooth cutoff $\chi$ supported in the larger and equal to one on the smaller. Smooth $X$ on a scale $\delta$, obtaining $X_\delta$. On the support of $\chi$ put
$$
                S_\delta=\mathrm{sym}(R^* dX_\delta).
$$
These are continuous. Uniformly on this set, as $\delta\to0$,
$$
  X_\delta=X+o(1),\quad
  lI-o(1)I\le S_\delta\le uI+o(1)I,\quad
  \mathrm{tr}\, S_\delta\ge 2l+\gamma-o(1).                           \tag{2}
$$
Indeed use smooth chart convolutions with a fixed partition, then average under the symmetries. Terms with derivatives of the partition cost $o(1)$ by uniform convergence. In each convolution use (1), the Lipschitz bound $u$ on $X$ and uniform continuity of the chosen frames and $R$. Thus the errors tend to zero without any assumption on continuity of $dX$.

Use an additional smooth material field
$$
               V_1(p,z)=\chi(p)P(p)(z-X_\delta(p))
$$
with $P$ uniformly approximating $R^*$. Choose $P$ first and $\delta$ small after its derivative bound is known. Up to an arbitrarily small uniform error the additional test in (3) of the cited proof is $-2\chi b$ with
$$
         b=\sigma\left(\langle Rv,Av\rangle-g(v,S_\delta v)\right).
$$
The error from differentiating $\chi P$ tends to zero for fixed $P$. On all peak slots in the support of $\chi$, $b\ge-o(1)$ by (2) and upper alignment. On a lower slot,
$$
                 b=g(v,S_\delta v)-l+\tfrac{l}{2}|w-Rv|^2,
                   \qquad w=Av/l .                                    \tag{3}
$$

Choose $0<\beta\ll\min(\gamma,u-l)$, with the precise smallness specified by the required directional tolerance below. On the image multiply all square amplitudes by a common cutoff between zero and one, equal to one at incidences with $\lambda_{\min}(S_\delta)\le l+\beta$, vanishing on a neighborhood of those with $\lambda_{\min}(S_\delta)\ge l+2\beta$. This is possible by compactness, the homeomorphism $X$ and a smooth spatial cutoff, averaged over the symmetries. In particular the retained closed supports meet the image only where the latter threshold is not exceeded. At every removed or attenuated lower slot $b\ge\beta$ and $\chi=1$.

On the retained supports the eigenvalue gap of $S_\delta$ is at least $\gamma/2$ by (2), once $\beta<\gamma/12$ and $\delta$ is small enough. On any peak test there with $b\le\beta$, the spatial direction is uniformly close to the $R$ image of one of its two orthogonal lines. For an upper test use $g(v,S_\delta v)\ge u-\beta$ and (2), which force squared projection onto the smaller line at most $2(\beta+o(1))/\gamma$. For the lower sign use (3) and (2) to bound squared projection onto the larger line by the same expression and $|w-Rv|^2$ by $2(\beta+o(1))/l$. The two reference lines are continuous on these supports, with no smoothness or derivative estimate required.


## Order of choices for the actual motion

Here are details ensuring that the attenuation, line selection and displacement can all be used with the same fixed constants. Normalize changes by the old squared length as in the sphere pressure proof.

1. After the finite separation choose $\rho$ for the normal perturbation with the given tube budget. Use the [random normal displacement](./R940-normal-perturbations-with-short-line-control-and-a-bounded-spatial-Hessian.md) and [short primitives](./R940-pointwise-metric-control-from-short-primitives-near-a-C1-compact-set.md) with residual tolerance below $\rho d l^2/(100u^2)$ on the selected directions. This fixes an angular tolerance and a bound $C_1$ on the absolute normalized order-$h^2$ coefficients on all directions for the spatial changes and the old material test.
2. These choices can use **all smooth attenuations of the fixed list bounded by one**, allowing the final upper bound on $h$ to depend on the particular cutoff. Indeed in that normal construction the terms with a derivative on a fixed amplitude gain a factor $h$ in the scaled first- and second-derivative bounds, and also in $h$ times the Lipschitz bound on the normalized fluctuation. One can require $h\|Db\|_\infty+h^2\|D^2b\|_\infty<1$ for each attenuated amplitude $b$ and then take it as small as required. The short-line estimates use these bounds, the number and phases of the terms and the original support regions. The primitive gradient bound on a frozen orthogonal pair is independent of the pair and of the later partition. Terms differentiating that partition are $o(1)$ for each fixed partition. Thus $C_1$ may include the primitive gradients before any choice of $S_\delta$.
3. Choose $\beta$ to give less than a quarter of the angular tolerance in the preceding projection estimates. Choose $M$ so large that $M\beta>C_1+10\rho d$. Make the approximation by $P$ and then the choice of $\delta$ so accurate that the errors in the cost of $M V_1$, including the negative allowance for $b$, are smaller than $\rho d l^2/(100u^2)$. Then fix the attenuation and the spatial partition for the two lines. The short primitive estimate applies on the retained supports at slots with $b\le\beta$, using the remaining angular tolerance for freezing and for passage to nearby high tests. Away from the active supports the fluctuation vanishes and missing partition weight can use zero as usual.
4. With hat weight $\alpha$ of the [two-pass lemma](./R940-two-passes-in-time-for-local-descent-rules-without-common-frames.md), use the additional material field with weight $a=\min(1,K\alpha)$ and size $h^2 M$, and the old strict construction with weight $\tilde a=\max(0,(K\alpha-1)/(K-1))$ and size $h^2\rho$ in the linear terms. Use $\sqrt{\tilde a}$ on the normal amplitudes. Take $K>100u^2/l^2$. Add the two material fields inside the same exponential before taking the inverse. At any peak in the smaller neighborhood with $b\ge\beta$ the extra term dominates the full cost $C_1$ whenever $\tilde a>0$. If $\tilde a=0$ its cost is at worst the small approximation error, and $\alpha\le1/K$. On the remaining peaks the strict fields retain their margin: an upper sign only benefits from attenuation, a lower sign here has no loss, and on the retained supports the directional correction controls the fluctuation. Outside the smaller neighborhood there is no amplitude contribution and the additional material term costs at most the approximation error. The same estimates work on nearby high tests with small extra slack by compactness, splitting for example at $b=3\beta/4$ in the smaller neighborhood. The range from $3\beta/4$ through $\beta$ permits either estimate, with the directional bound on its closed support and the large material gain on the other side.

Consequently the signed normalized change divided by $h^2$ is bounded above by $-2\rho d\alpha+\rho d l^2/(8u^2)$ on high tests after choosing $h$ small, using $\tilde a\ge\alpha-1/K$. The bounds are uniform over the corresponding incoming intervals. Lower tests have $O(h^2)$ changes. As in the sphere proof take $s=h^2\rho d l^2$ in the two-pass lemma, using $l^2/2<|dY(v)|^2<2u^2$ locally. The spatial and material maps preserve the required regularity, small graph displacement and tube allowance by exactly those constructions. This contradicts a positive infimum if the conditions hold everywhere.
