# A positive local optimum under material changes needs a connected set of expensive labels

**Proved.** Let $F_t$ be a continuous family in $C^2$ of immersions on a compact smooth closed surface $M$, $0\le t\le 1$, and $g_t=F_t^*e$. Define
$$
  E(p)=\min_{h>0}\ \max_{t,v\ne0}
       \left|\frac{g_t(p)(v,v)}{h(v,v)}-1\right|,\qquad
  E=\max_M E(p),\qquad K=\{p:E(p)=E\}.
$$
If $E>0$ and $K$ is totally disconnected, there are arbitrarily small changes $F_t\circ\phi_t$ with **strictly smaller** global error against one smooth metric. Here $\phi_t$ are smooth diffeomorphisms varying continuously in $C^2$, $\phi_0=I$, and they can fix any prescribed finite set of labels for every time. The same holds when all connected components of $K$ have sufficiently small diameter, with a size test below. A finite group preserving all $g_t$ may also be respected by the changes and by the new metric.

The image at each time is unchanged. Thus embedding, the entire normal tube, the initial diameter and any image displacement are unchanged. Any lower bound on material displacement certified by the pinned points is retained. A strict material margin can also be retained without pinning by sufficiently small changes. The improvements concern the uniform metric error only. No lower bound on repeated improvement to a prescribed tolerance follows.

## Preliminary facts and a descent criterion

Uniform positive upper and lower comparisons to a background metric give $E<1$. In any chart the optimizing tensors can be restricted to a compact subset of the positive cone by the inequalities
$$
                (1-E)h\le g_t\le (1+E)h .
$$
For this preliminary compactness argument use any uniform trial value less than one. This proves existence and continuity of the pointwise optimum by optimization over a fixed compact set locally. For every larger tolerance below one one may choose a smooth global comparison. Extend each pointwise minimizer with constant coefficients near its point, use the strict gap and compact time interval to retain the inequalities in that neighborhood, and take a finite partition of unity. Convexity in the comparison tensor gives the claim. The same argument applies after a material change.

Here is a useful sufficient condition. Take smooth spatial fields $V_t$ continuous in the smooth topology in time, and suppose for each $p\in K$ there is a tensor $B(p)$ such that both
$$
      E B(p)\ \pm\big(g_t+\mathcal L_{V_t}g_t-B(p)\big)>0             \tag{1}
$$
for all $t$. At $p$ the tensor is positive, and one can extend it locally to preserve both strict signs uniformly. Use finitely many neighborhoods covering $K$ and let $U$ be their union. Flow each $V_t$ for a common small positive parameter $s$, writing the result $\psi_{t,s}$. There is a uniform expansion
$$
           g_{t,s}=\psi_{t,s}^*g_t=g_t+s\mathcal L_{V_t}g_t+o(s).
$$
This uses only the continuity into $C^1$ of $g_t$. At each point of $U$ combine the old minimizing tensor $h$ with the local choice of $B$, using $h_s=(1-s)h+sB$. Then
$$
 E h_s\pm(g_{t,s}-h_s)
 =(1-s)\big(Eh\pm(g_t-h)\big)+s\big(EB\pm(g_t+\mathcal L_{V_t}g_t-B)\big)+o(s).
$$
Both sides of the comparison have positive slack of order $s$ after reducing the neighborhoods once so the strict terms have a uniform margin. On $M\setminus U$ the original maximum is strictly smaller. This proves strict descent at a single fixed $s$, and hence the smooth-metric version above. When $V_0\ne0$, replace each $\psi_{t,s}$ by $\psi_{t,s}\circ\psi_{0,s}^{-1}$ and pull back the comparison by $\psi_{0,s}^{-1}$. This makes the initial map the identity without changing the comparison error.

## A local size test

Work in a convex coordinate ball. Write $G_t$ for the coefficient matrices. Suppose
$$
 G_t\ge mI,\qquad \|DG_t\|\le L,\quad
 \|D(G_t-G_0)\|\le l,\quad\|G_t-G_0\|\le D,\qquad A_*=D/(2m).
$$
All norms are Euclidean operator norms in the chosen coordinates, including the differential into the space of matrices. For a compact part of $K$ lying within coordinate distance $r$ of a chosen $q$ in that ball, use the field
$$
             V_t(y)=A_t(y-q),\qquad
             A_t=\tfrac12G_t(q)^{-1}\big(G_0(q)-G_t(q)\big)
$$
near this part. The Lie derivative has matrix $DG_t[V_t]+G_t A_t+A_t^TG_t$. Since the two last terms at $q$ sum to $G_0(q)-G_t(q)$,
$$
       \|G_t+\mathcal L_{V_t}G_t-G_0\|\le (l+3L A_*)r .
$$
In particular
$$
                        (l+3L A_*)r< E m                             \tag{2}
$$
suffices for (1) with $B=g_0$. Also $V_0=0$. If $K$ is covered by finitely many disjoint open sets with closures separated, each carrying such a compact part with (2), cut off the fields inside these sets, keeping them unchanged near $K$. Each set may contain a single pinned point, in which case use that point as $q$. The cutoff derivatives affect only the complement of a neighborhood of $K$.

One can apply the same check to separated neighborhoods known to cover a high superlevel set, using a strict positive lower estimate for $E$ in (2). The precise locations and multiplicities of the true maxima need not be known. Both the geometric covering and the input bounds need justification when applying this to a numerical example.

## From components to separated neighborhoods

Fix a background distance. Choose a positive diameter $\delta$ small enough that every set of diameter less than $\delta$ lies in one of a fixed finite collection of coordinate balls as above, has coordinate diameter satisfying (2), and contains at most one prescribed point. Such a choice follows from compactness and uniform continuity on smaller balls covering $M$. Enlarge the finite prescribed set to its finite group orbit when needed.

If every connected component of $K$ has diameter less than $\delta$, the same holds for the pieces of a finite separated partition. To verify this, form equivalence classes in $K$ by finite chains of successive distances less than $1/j$. For each fixed $j$ these classes are relatively open and closed, finite in number by compactness, and mutually separated. If arbitrarily fine levels have a class of diameter at least $\delta$, successive finite choices give a nested sequence of such classes. Their intersection has diameter at least $\delta$ by compactness. It is connected, since a separation into two nonempty compact parts would eventually put the classes in two separated neighborhoods with chain step smaller than their distance. This contradicts the component assumption. At a successful level thicken the finitely many compact classes slightly to keep all the strict tests. This gives the required fields.

If a finite group acts smoothly preserving all $g_t$, then $K$ is invariant. Transport the fields by the group and average. Condition (1) with $B=g_0$ is affine in the vector fields, so strict descent persists. The flows are equivariant and one may average the comparison as well.

## Consequence for a fixed physical movie

A positive local minimizer under unrestricted small material changes must therefore have an active connected component of at least the size specified above. In particular a finite collection of sharp contacts, regardless of how many times or directions are active there, cannot by itself explain a positive local minimum. This criterion concerns $E(p)$ after eliminating the common tensor. A peak for one prescribed reference tensor, or isolated points on a sampled grid, do not certify its hypotheses.
