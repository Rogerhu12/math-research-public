# R3348. A strict decrease of both the global and terminal errors

Write $P$ for the original fine movie, $U$ for the early R3236 correction and $M$ for the terminal supremum. Prices are in ppb with $D=10^9$. All comparisons below retain $g_*$ and the 393 knot times.

## Recovering a disk contact

[R3336](https://github.com/Rogerhu12/math-research-public/actions/runs/49132460040) doubled the R3320 angular subdivision to 144, increasing the angular derivative sum bound to 552. The best of three nonzero candidates on the selection grids actually had $M>.926175$ at disk strip 259, radial node 20, sector 76, angular node 19. Its whole-domain upper bound was $.936215$.

[Run 49136080119](https://github.com/Rogerhu12/math-research-public/actions/runs/49136080119) returned to 72 spans and added the axes of 14 shoulder and 28 disk contacts from those strip lower bounds to the fitting grid. A four-grid selection took three quarters of the first proximal trial and one quarter of its correction trial. Call the final binary displacement $V$ in ordinary units. R3320 with the R3308 and R3332 caps gives, throughout the final interval, curvature below $3.023850$, $D|V|<11.46$ and $D\|dV\|_{g_*}<1017$. These bounds hold also on the segment from zero. Reach remains above $.330655>D_0/10$, with $\delta_{\rm mat}>.6636543$ and $\delta_E>.0653543$ including the tiny scaling below.

The R3320 verification uses $\|W\|_{\rm op}$ from the symmetric two by two formula with reserve $10^{-10}(1+\|W\|_{\rm op})$ for first-order coframe errors. Other estimates retain the Frobenius bound. Allow absolute tensor contractions below $.003$ with additive reserve $1.5\cdot10^{-16}$ per entry. On all 800 shoulder and 497 disk strips the terminal comparisons give

Surface | Absolute lower | Contraction upper | Expansion upper
---|---:|---:|---:
$P$ | .74529478 | .750761 | .742658
$P+V$ | .62424913 | .628839708 | .627770851

The new lower contact is on disk strip 249 at radial node 16, sector 40, angular node 17. Both shoulder signs are below $.529947$ on the new surface.

## No extra knot

Let $u$ be the affine coordinate of the last interval, extended by zero to all earlier times. Take $N=2^{20}$, $b=u^N$, $q=.0005344/D$ and
$$
                  Y_s=\sqrt{1+sbq}\,(P+sU+sbV),\qquad 0\le s\le1.
$$
At the last time $M(Y_1)<.628306$ by the two signed bounds. Interpolation in $s$ costs at most $.001035s(1-s)$ by R3320 since $1017^2/D<.001035$ and $|q|$ times the difference of the unscaled errors is below $2\cdot10^{-12}$. Therefore $M(P)-M(Y_s)>.11595s$ for $s>0$.

For an initial unit direction let $e$ be its signed expansion error on $P$. On the last interval $|e|\le1.368742$ by R3344. Markov's inequality on $[0,1]$ gives $|e'|\le288\cdot1.368742$ and $\|\partial_u dP\|\le72\cdot1.00001$ by degrees 12 and 6. Thus the error on the **full** position $\sqrt{1+q}(P+V)$ changes from its terminal value by at most $150000(1-u)$, by differentiating $e+2D\,dP\cdot dV+D|dV|^2$ before scaling. At fixed time the extra term $|q|$ times the difference of the two unscaled errors is below $10^{-7}$, so $1017^2/D$ plus this term and its scaling still fit $.001035$ for interpolation with parameter $sb$. Putting $x=N(1-u)$, the absolute price of $Y_s$ there is at most
$$
 1.368742+sb\,[150000(1-u)-.73]
 \le 1.368742+e^{-x}\max(0,.144x-.73)<1.370 .
$$
The final inequality follows by differentiation. R3344 on the other intervals now yields
$$
 E(Y_1)<1.380495,\qquad E(P)-E(Y_s)>.10054536s\quad (s>0).
$$
One can also keep the R3344 balanced change on knots 23 and 24 for $E(Y_1)<1.380489366$. The terminal mesh recipe is direct evaluation of $P+V$ followed by the common length multiplier. The high power localizes the gain close to the endpoint and gives no claim of uniform speed control.

[Artifact 16686295510](https://github.com/Rogerhu12/math-research-public/actions/runs/49136080119/artifacts/16686295510), `terminal-vector.npz` SHA-256 `3d16b24cc71de1161e9e615bdf138952f2842642bd916007fa933fa9cae57dc6`.
