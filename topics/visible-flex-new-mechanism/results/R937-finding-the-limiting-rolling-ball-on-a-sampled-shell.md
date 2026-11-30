# Finding the limiting rolling ball on a sampled shell

The input is one physical shape at one phase. Retain the material labels and the normal at each source. The radius found below is a property of the finite set. A failed inequality at an exactly evaluated pair also applies to the full surface.

Fix a source position $x_i$, a unit normal $n_i$, and a sign $s$. Include every allowed target $x_j$, with reflections applied to the physical positions. Remove the identical label on the same sheet. Coincident positions with genuinely different physical labels require an injectivity check. Assume henceforth that $d_j=x_j-x_i\ne0$. For $s n_i\cdot d_j>0$ put
$$
 R_j=\frac{|d_j|^2}{2s n_i\cdot d_j}.
$$
Every other target permits any positive radius. Set $R_*=\min_jR_j$, taking $+\infty$ if there are no finite terms.

**Finite descent.** At a trial radius $r>0$, find a nearest allowed target to $x_i+s r n_i$. Write $j$ for its label. If the distance is strictly less than $r$, replace $r$ by $R_j$ and repeat. In fact
$$
 |d_j-s r n_i|^2-r^2=|d_j|^2-2s r n_i\cdot d_j.
$$
A strict hit has positive denominator and $0<R_j<r$. Each update selects a smaller number from a finite set. At the first query with no strict hit, every $R_k\ge r$. After at least one update the last hit attains equality, so $r=R_*$. If the initial query has no strict hit the conclusion is $R_*\ge r_{\rm initial}$. Process both normal signs and both source orders. The searches may use an ordinary Euclidean kd-tree, with a separate tree for each reflected target sheet. A single query at the prescribed radius identifies a penetration whenever any target penetrates. Iteration finds the greatest normalized penetration $r_{\rm required}/R_*-1$ whenever it is positive and the initial trial is at least the prescribed radius.

**A bound for early stopping.** At the current trial radius let $\delta=\min_j(|d_j|^2-2s r n_i\cdot d_j)$ and $u=\min_j|d_j|^2>0$. Then
$$
 \max_j \frac{2s r_{\rm required}n_i\cdot d_j}{|d_j|^2}-1
 \le \frac{r_{\rm required}}r\left(1+\frac{\max(0,-\delta)}u\right)-1.
$$
Every visited label gives a lower bound by direct evaluation. Actual distance enclosures are required to certify a numerical gap. Floating-point tree searches can select candidate labels. Re-evaluate such a candidate using the true material coordinates, both physical positions, and an enclosure of $N=X_t\times X_\theta$. With $d=x_j-x_i$, a strictly positive lower bound on
$$
 4r_h^2(N\cdot d)^2-|N|^2|d|^4
$$
together with $|N|^2>0$ and $|d|^2>0$ certifies a failed ball inequality for every required radius at least $r_h$. The offending sign is the sign of $N\cdot d$. When the shape changes, both positions and the source normal enter the derivative. The finite-set result leaves unsampled points and the diagonal curvature limit open.
