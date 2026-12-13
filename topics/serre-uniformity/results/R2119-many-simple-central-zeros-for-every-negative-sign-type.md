# Many simple central zeros for every prescribed negative-sign type

**Theorem (proved).** Use the notation, hypotheses and normalizations of [the exact-type second moment](R2119-near-linear-multiplicity-for-every-regular-type-with-bounded-twist.md), changing the root number to negative. For a sufficiently small absolute $c$ and sufficiently large absolute $C$ in the same conductor range, the number of distinct complex systems of the prescribed types with a simple central zero after twisting by $\omega$ is
$$
                       \gg_\epsilon\max(1,n^{1-\epsilon}/D).
$$

**Proof.** Differentiating the completed weight-two Mellin integral at the center, splitting it at the Fricke fixed height and using its negative sign gives
$$
 L'(g\otimes\omega,1)=2\sum_{(m,n)=1}
  a_m(h)\alpha(m)\omega(m) m^{-1}E_1(2\pi m/Q),\qquad
 E_1(v)=\int_v^\infty e^{-u}\,du/u .
$$
Indeed $\int_1^\infty e^{-v y}\log(y)\,dy=E_1(v)/v$, and the derivative of the completing factor times $L(1)$ vanishes. For the first moment on the vector Poincaré series the diagonal is $2\log Q+O(1)$. In [the near-quadratic first moment, §3](R2119-near-quadratic-twists-for-every-prescribed-regular-type-at-squarefree-level.md), replace $e^{-2\pi m/Q}$ by $E_1(2\pi m/Q)$ in the Bessel weight. On $m\ge1$ the new positive factor has supremum and total variation $O(\log(2Q))$. Thus partial summation for the zero-mean completed sums costs at most this extra factor. The mean contribution and the far modulus tail use sums of the absolute weights against fixed powers $m^j$, $j\ge0$; these stay $O_j(Q^{j+1})$ as follows either by comparison with the corresponding integral, or from $E_1(v)=\int_1^\infty e^{-vt}\,dt/t$. Consequently the total off-diagonal is smaller than one half of the displayed logarithmic diagonal by reducing the absolute constant in that theorem, uniformly as $n\to\infty$. This proves the derivative first moment already when the stated multiplicity bound is less than one.

The strip bound now uses
$$
        \sum_{m\ge1} E_1(2\pi m/Q)^2 e^{4\pi m y_0/R}/m
                      \ll \log^3(2Q).
$$
For $m\le Q$ use $E_1(2\pi m/Q)\ll1+\log(Q/m)$; for $m>Q$ use its exponential decay and the choice of $y_0$. This gives $\|\mathscr L'\|^2\ll D\log^3(2nD)/R$. The first moment has gained $\log Q/R$, whose square cancels the two added logarithms in this bound. The same argument now gives $\gg_\epsilon\max(1,n^{1-\epsilon}/D)$ distinct complex systems with analytic order exactly one for the prescribed negative-sign types and twist.
