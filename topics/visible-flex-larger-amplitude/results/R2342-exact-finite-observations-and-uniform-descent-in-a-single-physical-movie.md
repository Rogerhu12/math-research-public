# R2342. Exact finite observations with simultaneous uniform descent

**Theorem.** Take any center $Q$ from R2338 with $m=\|R\|>0$, $R=g-G(Q)$. Let $X$ be the continuous symmetric tensor paths vanishing initially with uniform $g$-spectral norm. Let $L:X\to\mathbb R^k$ be a bounded surjection, for instance independent moments or entry evaluations at any finite list of positive times. For every $0<\eta<m$ and every sufficiently small $s>0$ there is an actual movie $Y$ with $Y_0=P_0$ and
$$
 L(G(Y)-G(Q))=sL(R),\qquad
 \|G(Y)-G(Q)-sR\|\le s\eta .
$$
The full error is at most $(1-s)m+s\eta$, while the selected measurements of the error are multiplied **exactly** by $1-s$. An arbitrarily small spatial $C^2$ budget may be specified in advance. The time and geometry statements of R2338 persist.

### A simultaneous compact family

For any compact $D\subset X$ and $\delta,\rho>0$ there exist, for every sufficiently small $s>0$, continuous choices $H\mapsto Y_s(H)$ on $D$ with original initial position, cost below $\rho$ in $C([0,1];C^2)$ and
$$
 \left\|\frac{G(Y_s(H))-G(Q)}s-H\right\|\le\delta .
$$
This requires continuity **of the positions** in the parameter.

Use one cutoff near zero time, losing less than $\delta/5$ uniformly by compactness. Work on the remaining compact interval of smooth polynomial centers. Fix one system of disjoint R2258 spacetime boxes before selecting fields. Its polar argument works at every time with these boxes. Cover $D$ by finitely many balls of radius $\delta/10$ centered in $D$ and use a continuous partition of unity. For each representative approximate its cut target by a continuous linear variation and finitely many nonnegative characteristic loads supported compactly inside the boxes, to within $\delta/5$. Use the zero approximant on a common initial collar. Combine their linear fields and their *loads* by the partition weights. This costs at most $\delta/10$ more. Use the same ordered unit covector squares for each occurrence of a given box.

Approximate each resulting continuous square root of a nonnegative coefficient by finite sums of products of continuous parameter weights with spatially smooth functions on the box. Use a second finite net in the uniform norm, then smooth its finite list with a common cutoff in the box, avoiding the initial collar. The finite sums have uniform spatial derivative bounds and the errors after squaring can have total norm below $\delta/5$. The same small amplitude factor and wavelength $\sqrt{s}/c$ then work for all parameters. R2238's inverse phase change is smooth with a common denominator margin. The physical formula is continuous in the parameter in spatial $C^2$ and R2258's uniform errors can use the remaining $3\delta/10$. Extend by $Q$ near zero.

### Exact measurement equations

Choose a bounded linear right inverse $B$ of $L$ by lifting a basis, and $a>0$ so small that $a\|B\|<\eta/2$. Apply the compact-family assertion on $D=\{R+Bx:|x|\le a\}$ with $\delta<\eta/2$ and $\|L\|\delta<a$. The continuous self-map
$$
 x\longmapsto -L\left(\frac{G(Y_s(R+Bx))-G(Q)}s-R-Bx\right)
$$
of the closed ball has a fixed point by Brouwer. Its movie satisfies both conclusions. An open ball of nearby measurements is also attained by adding a constant of length less than $a-\|L\|\delta$ to this self-map. The radius and admissible $s$ can shrink with the measurement list or the accuracy. No extrapolation to $s=1$ or to a limit over dense grids follows.
