# The genuine one-sided cubic turning windows on the final threefold scalar

Use the final physical metric with $\eta=4.061398403453756\cdot10^{-6}$ and $\lambda=6.581255954053919\cdot10^{-7}$, and the exact turns in [the Q160 receipt](2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json). Write $A,B$ for its southern and northern zeros of conformal curvature, and $L=B-A$. The full closed windows of physical conformal width $h=10^{-6}$ satisfy

$$
20.53727 < \frac{-k(A+t)}{t} < 20.53752,\qquad
2.27346 < \frac{-k(B-t)}{t} < 2.27357
\quad(0\le t\le h).
$$

At $t=0$ the quotients take their continuous derivative values. The Q160 calculation encloses the Taylor coefficients of $k$ in normalized variable $t/h$ at the enclosed root, and also its ninth coefficient on the entire directed physical interval. Both endpoints of each turn box enter this calculation. The absolute flat-switch error vanishes on both windows. Since $k(A)=k(B)=0$ exactly, the constant term cancels algebraically. Division by $t$ gives coefficients $-k_j/h$ on the south and $(-1)^{j+1}k_j/h$ on the north, $j=1,\ldots,8$. The ninth-coefficient remainder is bounded by $e(t/h)^8$. After outward conversion to Q128 its integer upper coefficients are $1000001$ and $0$, respectively, in units of $2^{-128}$. The signed comparisons in the checker use the constant coefficient interval and the complete sum of the absolute values of the other coefficients.

For $\tau=A+Ls^2(3-2s)$ the true optical square root $\sqrt{-k}/w$ therefore equals $s\sqrt{L(3-2s)(-k/(\tau-A))/w^2}$ at the start and $(1-s)\sqrt{L(1+2s)(-k/(B-\tau))/w^2}$ at the end. The factors under the reduced square roots stay strictly positive on these windows, including the actual end circles. A finite candidate polynomial for each positive factor can be priced on a subcell by its entire squared residual divided by a lower bound for the positive candidate itself.

[Directed window program](2026-12-06-e68bc6c3-amplitude-final-divided-turning-windows.mjs) · [whole interval receipt](2026-12-06-e68bc6c3-amplitude-final-divided-turning-windows-receipt.json) · [cubic material element implementation](2026-12-06-e68bc6c3-amplitude-physical-cubic-cell-models.mjs). The exact metric JSON is Git blob `b844742506799542ecd964a445608022326d098d`. Invoke the program with the path to that JSON. These bounds apply to the two controlled metric windows independently of the trial transport or its spatial discretization.
