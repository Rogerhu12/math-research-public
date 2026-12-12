# R2202. Test all curvature directions by one affine matrix inequality

**Proved.** There is a convex family of trial positions around R2151 for which the complete metric and tube requirements follow from affine matrix inequalities. At each material point one Hermitian block of order eight tests *all* curvature directions at once. The center is strictly feasible. We give the loss compared with the true nonlinear tests. In particular, controlling actual curvature in this way does not require a first-order reserve for the tangential acceleration error.

### The physical test

Write $P$ for R2151, $g_*$ for its initial metric, $Y$ for a trial movie on the same material sphere, and $A=dY,\ U=dP$. Freeze the connection of $P_t^*e$ at each time. Define
$$
 L=A^TU+U^TA-U^TU,\qquad H=\nabla dY,\qquad c=3.0234,\qquad \epsilon=10^{-6}.
$$
Explicitly $H_{ij}=Y_{ij}-\Gamma_{ij}^k(P)Y_k$. Its normal projection for $Y$ is the true second fundamental form vector of $Y$ because the subtracted term is tangent to $Y$. The trial paths are continuous in spatial $C^2$, with $Y_0=P_0$. Impose $|Y-P|\le .00008$ and
$$
 L\succeq(1-\epsilon)g_*,
 \qquad
 \begin{pmatrix}(1+\epsilon)g_*&A^T\\ A&I_3\end{pmatrix}\succeq0,
 \qquad
 \mathcal M(v)=
 \begin{pmatrix}
 cL(v,v)&H(v,v)^T\\
 H(v,v)& cL(v,v)I_3
 \end{pmatrix}\succeq0\quad (v\in\mathbb R^2).
$$
Indeed $A^TA-L=(A-U)^T(A-U)\succeq0$. The middle test is exactly the upper Gram comparison by completing the square. Hence the lower test gives immersion, and the last test says $|H(v,v)|\le cL(v,v)$, sufficient for both principal curvatures in magnitude. By R2150, $Y^*e\le(1.006)^2P^*e$. The second window of [R2194](R2194-reach-transfer-from-length-distortion-and-a-short-chord-test.md) now gives embedding, reach above $.3307$, and both displacement requirements. At $P$ itself, R2150 gives a strict Gram reserve, and $H$ there is entirely normal with curvature below 3.0229 by R2245. The inequalities are strict for every nonzero direction at the center.

A design with variable initial surface can use the same formula for $L_0$ at zero. Replace the two Gram tests by
$$
 \begin{pmatrix} L_t & \sqrt{1-\epsilon}A_0^T\\
 \sqrt{1-\epsilon}A_0&I_3\end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}(1+\epsilon)L_0&A_t^T\\ A_t&I_3\end{pmatrix}\succeq0.
$$
Also impose $(1/2)g_*\preceq L_0$ and $A_0^TA_0\preceq(1.005)^2g_*$. They imply the needed comparisons to $Y_0^*e$ and the R2194 length budget. Having chosen a new initial condition one must freeze it for any refinement sequence.

### One all-direction matrix per point

Write $\mathcal M(v)=v_1^2 M_{11}+2v_1v_2 M_{12}+v_2^2 M_{22}$. Put
$$
 B=(M_{11}+M_{22})/2,\qquad C=(M_{11}-M_{22})/4-iM_{12}/2 .
$$
The test on $\mathcal M$ is equivalent to existence of a Hermitian $4\times4$ matrix $X$ with
$$
 \begin{pmatrix}X&C\\C^*&B-X\end{pmatrix}\succeq0 .
$$
In fact the polynomial at $v=(\cos\theta,\sin\theta)$ is $B+zC+\bar z C^*$ for $z=e^{2i\theta}$. Compress the proposed positive block by the column $(I,zI)^T$ for sufficiency.

For necessity, the cone of pairs $(B,C)$ obtained from positive blocks by summing their diagonal blocks and keeping their upper right block is closed. For a converging sequence of pairs, traces of their lifts stay bounded and hence a subsequence of the positive lifts converges. A real linear functional on these pairs has the form $\operatorname{tr}(SB)+2\Re\operatorname{tr}(T^*C)$ with $S$ Hermitian. It is nonnegative on this cone exactly when
$$
 \begin{pmatrix}S&T\\T^*&S\end{pmatrix}\succeq0 .
$$
Then $T=S^{1/2}D S^{1/2}$ for a contraction $D$ by restricting to the range of $S$ and taking a Schur complement. The kernel is killed on both sides by positivity. For a singular value decomposition $D=V\operatorname{diag}(d_j)W^*$, replace $d_j$ by independent signs of means $d_j$. Thus $D$ is a convex combination of unitaries. Their spectral decompositions give $T=\sum z_j S_j$, $\sum S_j=S$, $S_j\succeq0$, $|z_j|=1$. The functional is therefore a sum of traces against the positive polynomials at $\bar z_j$. Separation of closed convex cones proves the assertion.

On a closed box one may use any fixed connection in $H$, and any prescribed matrix field $U$ in $L$, retaining the same implications. For a polynomial representation, after clearing positive denominators and expressing the matrices in a common tensor Bernstein basis, require the block test at **each coefficient** with its own $X$. The common nonnegative weights then give the test for every point in the box. This sufficient discretization may be conservative. It avoids sampling tangent angles or differentiating eigenvectors at umbilics.

### Quantitative loss in the tangent test

Use a frame orthonormal for $P_t^*e$ at the point in question. Suppose $\|A-U\|\le a<1/2$ and $\sup_{|v|=1}|(\nabla d(Y-P))(v,v)|\le f$. The lower Gram test loses at most $a^2 P_t^*e$ relative to the actual lower comparison. For unit $v$ put $g=|Av|^2$, $l=L(v,v)$. Then $l\ge 1-2a$, $g\ge(1-a)^2$. The projection of the old normal into the new tangent plane has norm at most $a/(1-a)$, by testing against $Av/|Av|$. Consequently the new tangential part of $H(v,v)$ has norm at most $u=f+3.0229a/(1-a)$.

If the actual principal curvatures are at most $c-\delta$ in magnitude, $0\le\delta\le c$, the all-direction test follows whenever
$$
 \delta\ \ge\ \frac{c a^2+u^2/[c(1-2a)]}{(1-a)^2}.
$$
Indeed $cl-(c-\delta)g\ge \delta(1-a)^2-ca^2$ and $cl+(c-\delta)g\ge c(1-2a)$. Multiply to bound $u^2$ and add the squared normal estimate. For example $a\le10^{-4}, f\le .03$ require less than $.000305$ of reserve. This is smaller than the $.0005$ separation of the R2245 and R2194 curvature ceilings. For metric convergence one must tighten the lower-test loss as well. At $a=3\cdot10^{-6}$ it is already $9\cdot10^{-12}$ in the old frame. Recentring the affine comparisons around a previously accepted immersion removes that loss there. The lemma alone gives no fixed-input convergence rate.
