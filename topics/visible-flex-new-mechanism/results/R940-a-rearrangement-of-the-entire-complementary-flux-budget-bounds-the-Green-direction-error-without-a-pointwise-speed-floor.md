# Allocating a global Green-flux error budget

On the full physical hemisphere let $u$ be the true Green potential with the registered singular part at the pole and zero waist trace. Let $v$ be a conforming trial with the same pole and trace. Suppose a complementary flux comparison has established $\int|\nabla u-\nabla v|^2\,dA\le D^2$. Write $m=\operatorname{sech}^2(v)$ and $c=|\nabla v|^2$ with respect to the actual physical metric. Then for every $\lambda\ge0$,
$$
 \left\|\operatorname{sech}v\,(\widehat{\nabla u}-\widehat{\nabla v})\right\|_2
 \le 2\sqrt{\lambda D^2+\int(m-\lambda c)_+\,dA}.
$$
At a critical point one can assign any unit representative. For $c>0$, the squared distance between the unit directions is bounded by $4\min(1,|\nabla u-\nabla v|^2/c)$, by the triangle inequality and $||a|-|b||\le |a-b|$. Define $x$ as this minimum and set $x=1$ where $c=0$. Then $0\le x\le1$ and $\int cx\le D^2$. The result follows from $mx\le\lambda cx+(m-\lambda c)_+$. On a finite positive quadrature table the optimal upper bound is found by sorting $m/c$ in decreasing order, spending the budget on the ordered cells, and interpolating the last cell. This exact optimization is for the information in the single scalar budget. Flux fields with more local information can give stronger estimates.

For the full vector $\operatorname{sech}u\,\widehat{\nabla u}$ there is an additional amplitude error. If $C_D$ is a true waist-Dirichlet Poincaré constant, that error is bounded by $C_D D/2$ since $|(\operatorname{sech})'|\le1/2$. A stream comparison for the trial vector supplies the remaining term of the residual upper bound. The angular estimate never requires division by a uniform positive lower bound for the approximate speed. For comparison, substituting $\lambda=b^2$ gives no larger an angular bound than $2bD+2(\int_{m>b^2c}m)^{1/2}$, including before optimizing in $b$.

The eighteenth curved source records the six separate material patch contributions, the cells with largest primal-flux discrepancy, and the optimum for each finite quadrature table. The displayed continuous inequality calls for upper enclosures of the true primal-flux budget and physical deficit integral, including the analytic pole tail. Finite Gaussian sums alone do not supply those enclosures.
