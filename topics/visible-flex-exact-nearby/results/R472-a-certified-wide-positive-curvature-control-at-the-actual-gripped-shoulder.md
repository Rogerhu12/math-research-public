# R472. A true positive curvature control up to $1.60$ on the gripped shoulder

On one fixed gripped lower disk of [R464](R464-a-longer-gripped-negative-shoulder-with-oblique-displacement-above-03434.md), each positive terminal value
$$
                    0<k_L\le1.60,\qquad k=w^2K,
$$
can be reached by an arbitrarily short smooth radial connector while the absolute principal curvatures of the **entire extended lower disk** stay below $4.95$. The exit has a genuine positive curvature germ and a complete physical Cauchy trace. The lower witness distance exceeds $.343$, and the conditional whole-positive-cap exclusion of [R468](R468-the-gripped-shoulder-excludes-every-matched-positive-polar-cap-from-its-witness-ball.md) applies at the exit. For each such choice [R470](R470-an-all-amplitude-fourfold-directional-curvature-chart-through-an-overhanging-positive-cap.md) consequently provides an actual upper disk matching the entire prescribed projected directional row on the same metric germ. Its other shape rows and its geometry remain to be matched and bounded.

## The pointwise admission threshold

At the incoming terminal circle write the scaled second form in the material orthonormal frame as
$$
 T(k)=\begin{pmatrix}(P^2+k)/Q&P\\P&Q\end{pmatrix}.
$$
Use the actual incoming $w,Q,P$ for now. The R464 and R468 bounds, with the strict margins retained by one fixed choice of the grip and first connector, give
$$
 1.8799<w<1.8801,\quad .179<Q<8.925,\quad |P/Q|<.923,\quad
 \|T(k_-)\|_{\mathrm{op}}<4.78w,\quad -.0056<k_-<0.             \tag{1}
$$
The bound on $k_-$ is obtained at the limiting terminal hyperboloid by the $x,y$ calculation in the last section of R470 and then by strict continuity at the fixed gripped disk. The bound $Q<8.925$ leaves room above the limiting $8.924050$. The earlier R468 tangent bounds leave a strict margin inside $.923$.

Let $M=4.95w$, $C=4.78w$. In particular $9.30<M<9.31$ and $Q<C<M$. The exact condition $T(k)<MI$ is
$$
 k<k_{\rm lim}=M\left(Q-\frac{P^2}{M-Q}\right).
 \tag{1a}
$$
Indeed the lower-right entry of $MI-T$ is positive and
$$
 \det(MI-T(k))=\frac{M-Q}{Q}(k_{\rm lim}-k).
$$
The old upper shape bound, applied in the same angle with the same $Q,P$, yields
$$
 P^2\le (C-Q)(Q-k_-/C).                                      \tag{2}
$$
This follows by multiplying the determinant inequality for $CI-T(k_-)$ by $Q$ and collecting the two occurrences of $P^2$.

When $.179\le Q\le3.5$, use the R468 shear ratio from (1) first. For $t\in[.179,3.5]$ the function
$$
 f(t)=t-\frac{.923^2t^2}{9.30-t}
$$
is concave, since $t^2/(9.30-t)=9.30^2/(9.30-t)-9.30-t$. Both endpoint values exceed $.175$. Thus $k_{\rm lim}>9.30\cdot .175=1.6275$.

When $Q\ge3.5$, use (2) instead:
$$
 k_{\rm lim}\ge \frac{M}{M-Q}
       \left((M-C)Q+\frac{k_-}{C}(C-Q)\right)
 >\frac{9.30}{5.81}\bigl(.17\cdot1.879\cdot3.5-.0056\bigr)>1.77.
$$
These two ranges cover the entire circle. In particular $k_{\rm lim}-1.60>.0275$ everywhere. The allocation accounts for the simultaneous shear and angular curvature at a single physical angle.

## Uniform shape and the actual smooth layer

At $k=1.60$ the matrix $T$ is positive definite. From (1) and (1a),
$$
 \det(MI-T)>\frac{9.30-8.925}{8.925}\,.0275>.00115.
$$
The trace of $MI-T$ is positive and below $2M<18.62$. The least eigenvalue of $MI-T$ exceeds $.00115/18.62>.0000617$. Dividing by $w<1.8801$ leaves a physical upper-eigenvalue margin greater than $.000032$. At frozen $w,Q,P$ the matrix is increasing in Loewner order as $k$ increases. Consequently throughout $k_-\le k\le1.60$ its largest physical eigenvalue stays below $4.95-.000032$ and its least remains above $-4.78$ by the incoming bound.

The angular analytic estimate in R468 applies to all controls with a common bound on $|u|,|k|$, without a bound on radial derivatives of $k$. On a layer of width $\varepsilon$, choose a smooth cutoff between zero and one that equals zero near its initial end and one near its final end. Interpolate from the continued old negative germ to the constant $k_L$ with this cutoff. The minimum value is at least $k_- -o(1)$ uniformly as $\varepsilon\to0$, since the continued old germ changes by $o(1)$. The maximum never exceeds $1.60$. Thus the frozen eigenvalue estimate applies with an $o(1)$ loss even if the old germ initially decreases. The true $P,Q,w$ converge uniformly on the layer to the incoming ones, with the convergence of both shape variables also in a smaller angular analytic strip. These estimates are uniform in all the terminal control values under consideration. The lower bound on $Q$ makes the entries of $T/w$ uniformly continuous on this compact parameter range. Choose the layer thin enough to retain the strict $4.95$ bound throughout. The untouched part of the lower disk has bound $4.78$.

The Gauss and Codazzi development of R468 now gives a $C^2$ join to the old lower disk, preserving period, embeddedness of the lower disk, the polar grip, and the strict witness inequalities. Those inequalities depend on the complete exit rim and frame, which converge to the old ones, and on the positivity of the final $K$. They hold for this bounded family of thin layers. At each exit $u>0$ and $Q>0$ and all radial metric jets can be copied into a strictly positive upper metric as in R470. If a completed embedding later has diameter at most $6.70$, the lower shape bound satisfies $4.95\cdot.03\cdot6.70<1$. This last scalar check is only the curvature part of a reach estimate and says nothing about self-approach of the completed surface.

The numerical constants above can also be checked by [exact rational arithmetic](../notes/2026-12-06-e68bc6c3-wide-positive-control-check.py).
