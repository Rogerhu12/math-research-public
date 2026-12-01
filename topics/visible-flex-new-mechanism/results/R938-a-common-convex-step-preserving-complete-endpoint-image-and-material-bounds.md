# A common convex step preserving complete endpoint image and material bounds

Let $X_0(p)$ be the fixed initial shell, and let the complete terminal position depend affinely on real spatial controls. The parameterization of the intervening physical times is unrestricted in this result. We use the [complete terminal-image cover](R938-a-whole-position-enclosure-of-the-corrected-registered-strong-sphere.md) and the [two-chirality registration method](R938-registered-material-amplitude-from-rotation-cells-with-independent-active-labels.md) for two distinct tests. They use the same new physical coefficients.

Suppose $K$ ranges over a finite cover of the entire material surface. Choose proposed terminal positions $Y_j(p)$ and Euclidean centers $c_j$ for $0\le j\le m$, including the current state. Suppose $R_{Kj}$ bounds $\sup_{p\in K}|Y_j(p)-c_j|$. For a convex combination $Y_\lambda=\sum_j\lambda_jY_j$ let $c_\lambda=\sum_j\lambda_j c_j$. Then
$$
 \sup_p |Y_\lambda(p)-c_\lambda|\le\max_K\sum_j\lambda_j R_{Kj}.
$$
Every row is a linear inequality in $\lambda$. The right side uses each leaf's own bounds. Different proposals may require different centers, and different leaves may have different worst proposals. If $L_0$ is a true initial chord lower bound, a strict right side below $L_0/2$ gives
$$
 \delta_E\ge L_0/2-\max_K\sum_j\lambda_jR_{Kj}>0
$$
under both parity components and arbitrary translations. Cells proved to contain no material by a fixed material-level equation can be reused after every change of spatial coefficients.

For a Cartesian departure $Y=Y_*+\sum_k f_kd_k$, an alternative is to enclose the old $Y_*(K)$ in a rectangular box and $f_k(K)$ in $[m_k-e_k,m_k+e_k]$. For every corner $v$ of the box impose
$$
  |v+\sum_k m_kd_k-c|+\sum_k e_k|d_k|\le R.
$$
Convexity of the norm in the old position and the triangle inequality for the variable coefficients prove the bound on the whole leaf. Each row has a second-order-cone representation in unknowns $d_k,c,R$. For the zero step these eight corner bounds recover the original box's farthest-corner distance about the same center. No tangential or normal data have been frozen by this condition.

For the material comparison keep one probability measure on true labels for each tested rotation cell of each chirality. For its fixed weights $w$, write $V_R(Y)=\mathrm{Var}_w(Y-RX_0)$, where variance includes the optimal translation. At a proposed position $Y_j$ it has the exact affine lower support from $Y_*$,
$$
 V_R(Y_*)+2\,\mathrm{Cov}_w(Y_*-RX_0,Y_j-Y_*)=V_R(Y_j)-\mathrm{Var}_w(Y_j-Y_*).
$$
The covariance on the left contracts the spatial components. The same identity holds for every orthogonal $R$. If the right side is at least $h_{Cj}$ throughout cell $C$, keeping $w$ fixed across the proposals on this cell, then
$$
 V_R(Y_\lambda)\ge\sum_j\lambda_j h_{Cj},\qquad R\in C .
$$
Indeed the omitted term is precisely the nonnegative variance of $\sum_j\lambda_j(Y_j-Y_*)$. The lower bound may use different measures in different rotation cells. It cannot directly combine endpoint values optimized at different measures on a single cell. The two-component Davenport test with a single support per component is the unpartitioned case. Upper bounds on each displacement variance can be obtained from labelled Cartesian boxes and a fixed centering translation; the centered weighted variance is the least such mean square. Lower bounds on $V_R(Y_j)$ follow from genuine support boxes and the position error transfer, independently of the whole-image cover.

Thus all the material rows $\sum_j\lambda_j h_{Cj}>(0.3D_0^+)^2$ are again linear in the convex weights once their coefficients have been certified. They give the complete registered material inequality with a true upper bound on the initial diameter. A finite linear program can use both sets of rows while fitting the Gram and normal-sphere errors; the returned weights need an outward check. An unsuccessful chosen row can be sharpened, refined or replaced by a different witness. The endpoint argument imposes no metric or reach conclusion on the physical times between the shells.

The same material boxes also give a center-independent alternative. Choose the sign of a direction so its largest coordinate is positive, divide by that coordinate, and write it on one of the three square faces $(1,a,b)$ up to a permutation. Divide each face into $n^2$ squares and normalize the centers. Along a segment in one face the vector length is at least one, so normalizing is one-Lipschitz there. Every unoriented direction has chord distance at most $\sqrt2/n$ from a center direction and has absolute dot product with it at least $1-1/n^2$. Let $W_{vj}$ bound the complete physical width in each normalized center direction for each proposal. The width of the mixture in that direction is at most $\sum_j\lambda_jW_{vj}$, by taking the supremum of $v\cdot(Y_\lambda(p)-Y_\lambda(q))$ over both labels. Applying this to the direction of a diameter gives
$$
 \operatorname{diam}Y_\lambda(M)\le (1-1/n^2)^{-1}\max_v\sum_j\lambda_jW_{vj}.
$$
Subtracting this upper bound from the true initial chord and halving gives a second whole-image lower bound. The same position boxes already computed on the material cover supply all the widths. This uses no information about the location of a sphere center.
