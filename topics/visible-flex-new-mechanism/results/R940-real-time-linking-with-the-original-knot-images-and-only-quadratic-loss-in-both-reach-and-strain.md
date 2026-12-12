# Real time linking with the original knot images and only quadratic loss in both reach and strain

**Proved.** In the [material position-net theorem](./R940-linking-position-nets-of-thick-spheres-with-only-quadratic-added-metric-error.md) retain the same hypotheses. Denote by $d_i$ the actual uniform position difference of consecutive embeddings $X_i,X_{i+1}$, bounded by $E^2$. There is a continuous spatial $C^2$ motion $Y$ retaining
$$
       \|Y_t^*e-g\|_{g,\rm op}\le E+C E^2,\qquad
       \operatorname{reach}Y_t\ge R-d_i/2
$$
on the entire $i$-th gap. It has uniform spatial second derivative bounds. All **original knot images** occur exactly and one may prescribe any fixed finite set of material marks to retain their positions **at every knot**. A fixed $C^{2,1}$ central embedding in the net may itself be retained, with its entire labeling. The other labels change by at most $CE^2$ at the knots.

Thus the true initial diameter and unmarked displacement at the chosen knots are unchanged. Opposite-label marked lower tests at those knots are retained exactly by including the labels in the finite set. There is no loss proportional to $E$ in the available tube radius. The constants in the spectral and label bounds are asymptotic, depending also on the finite mark configuration. This result still requires the same actual position nets on the chosen fixed metric.

## Starting maps with the marked positions fixed

Let $P_i$ be the smoothed positions of the position-net theorem, retaining the given center if prescribed. Choose fixed smooth scalar interpolation functions $\psi_j$ on the material surface with $\psi_j(p_k)=\delta_{jk}$ at the finite distinct marks. Add
$$
                    \sum_j\psi_j (X_i(p_j)-P_i(p_j))
$$
to each $P_i$. This costs $O(E^2)$ in spatial $C^2$ and is zero for a retained center. Use the same notation for the resulting maps. Symmetries are allowed as before, enlarging the finite set to whole orbits and averaging the interpolation rule. On each gap put $P_t=(1-t)P_i+tP_{i+1}$ with local time in $[0,1]$. The estimates of the position-net proof give
$$
 \begin{gathered}
 |P_t-X_i|+|P_t-X_{i+1}|\le CE^2,\qquad
 \|DP_i-DP_{i+1}\|_\infty\le CE,\qquad \|D^2P_t\|_\infty\le C,\\
 \|P_t^*e-g\|_{g,\rm op}\le E+CE^2 .
 \end{gathered}                                                   \tag{1}
$$
In particular $P_t$ need not have the desired image, but its derivatives are controlled. If $n_i$ is the unit outward normal of $X_i$ at the same material label then $|n_i\cdot DP_i|\le CE$ by the estimate on averaged first derivatives in that proof. Thus $|n_i\cdot DP_t|\le CE$ also, with the same conclusion for the other endpoint.

## Uniform transverse fields

Use the signed distances $a,b$ to the original images on this gap. By the [signed-distance theorem](./R940-interpolating-the-real-images-by-signed-distance-costs-at-most-half-the-position-gap-in-reach.md), $|a-b|\le d_i$ globally. In a ball of radius $R/4$ centered on the first image, for $E$ small both signed distances have Hessian norm at most $2/R$ by the normal coordinate formula $|k/(1+u k)|\le 1/(R-|u|)$ for the principal curvatures. In particular at the center
$$
                   |\nabla a-\nabla b|\le C\sqrt{d_i}.
$$
This follows by taking one-dimensional difference quotients over a distance $\sqrt{R d_i}$ in arbitrary directions using the two Hessian bounds, or immediately if $d_i=0$. Moving the second gradient from the first material image point to the second one costs another $O(d_i)$. Thus $|n_i-n_{i+1}|\le CE$ at corresponding labels with their **outward** signs, and both normals are uniformly Lipschitz in material charts by the tube and metric bounds.

Regularize each $n_i$ by the same chart averages at scale $E$ and call the result $W_i$. These need not be unit fields. The Lipschitz bound gives
$$
           |W_i-n_i|\le CE,\qquad |DW_i|\le C,\qquad |D^2W_i|\le C/E
$$
by putting derivatives on the kernels and subtracting the value at the center. These estimates relative to either current endpoint hold also for $W_t=(1-t)W_i+tW_{i+1}$. All norms are in fixed charts and the estimates are uniform over all knots.

## Recovery of the exact physical images

Put $f_t=(1-t)a+t b$. In the $CE^2$ neighborhood used below its gradient differs by $O(E)$ from either endpoint normal at the corresponding label. At $P_t$ its value is $O(E^2)$, its spatial ambient Hessian is bounded, and differentiation along $W_t$ gives $1+O(E)$. Consequently there is a unique small real solution
$$
                 f_t(P_t+u_t W_t)=0,\qquad |u_t|\le C'E^2          \tag{2}
$$
at every material point. Indeed the line derivative stays greater than $1/2$ over the needed interval, so the intermediate value theorem gives both existence and local uniqueness. It is spatially $C^2$ and varies continuously in that norm. At the ends of adjacent gaps the equation, map and transverse field coincide and so do the selected solutions. At every input mark at a knot the solution is exactly zero. The same is true everywhere at a retained center.

Write $Y_t=P_t+u_t W_t$. Differentiation of (2) gives
$$
 Du_t=-\frac{\nabla f_t(Y_t)\cdot(DP_t+u_t DW_t)}
                    {\nabla f_t(Y_t)\cdot W_t}=O(E).
$$
A second differentiation gives $D^2u_t=O(1)$ by (1), the Hessian bound and $|u_t||D^2W_t|\le CE$. Therefore $D^2Y_t$ is uniformly bounded. Also
$$
                DY_t-DP_t=W_t\otimes Du_t+O(E^2).
$$
The term of size $O(E)$ has scalar product with each old first derivative of size **only $O(E^2)$** because $|W_t\cdot DP_t|\le CE$. Squaring gives the asserted spectral bound. This is why the projection is made on regularized transverse lines, not by differentiating the nearest-point map twice.

The new positions are injective. On uniformly small material balls use the uniform immersion lower and second derivative bounds in fixed charts, by subtracting the linear approximation. For more distant labels the original image chords have a common positive lower bound as in the position-net theorem, and the position changes are $O(E^2)$. By (2) each image lies in the connected regular zero set of the signed-distance theorem, and is open there by equal dimension and immersion, and closed by compactness. Thus it is that entire zero set and inherits its two-point reach bound. This completes the construction.

In particular for a fixed positive tolerance $\epsilon$, an actual chain whose spatial error budget satisfies $E+CE^2\le\epsilon$ and whose original tube budget is at least $.1D_0+\max_i d_i/2$ has the two desired continuous bounds. A sequence of finer chains on the same metric with $E\downarrow0$ and fixed positive geometry margins would have true whole-time errors tending to zero. The knot-existence problem and effective spectral constants must still be addressed for the actual low-error spheres.
