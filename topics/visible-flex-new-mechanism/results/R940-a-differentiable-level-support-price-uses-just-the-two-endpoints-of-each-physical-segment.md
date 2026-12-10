# Differentiable level charges, including births of crossing pairs

For any real $v$ and $\delta>0$ put
$$
 \chi(f)=\tfrac12\left({f-v\over\sqrt{(f-v)^2+\delta^2}}+
                         {v\over\sqrt{v^2+\delta^2}}\right).
$$
Take all five fields $g=(-\omega_3,\omega_1,\omega_2,t_2,-t_1)$ on the oriented material quarter, with $f=t_3$. Replace the five signed sums in the [same-level support test](R940-each-vertical-translation-level-must-pay-both-intercept-supports-and-the-axis-height-from-its-own-crossings.md) by
$$
 \int\chi(f)\,dg.
$$
Every linear nonnegative inequality there continues to hold. Indeed $\chi(0)=0$ annihilates both mirror legs. Integrate the crossing sums over regular values with the positive weight $\chi'$. The result equals $-\int g\,\chi'(f)df$ by the one-dimensional area formula and hence the displayed expression by integration by parts. In particular this retains both intercept prices with the same regularization and does not test the two supports on different angular mixtures.

For a physical polygon with projected vertices linearly interpolated in the field coordinates, put $a=f_i-v$, $b=f_{i+1}-v$. The exact contribution of one segment to all five rows is
$$
 {g_{i+1}-g_i\over2}
 \left({a+b\over\sqrt{a^2+\delta^2}+\sqrt{b^2+\delta^2}}+
 {v\over\sqrt{v^2+\delta^2}}\right).
$$
This follows by taking the difference quotient of the primitive $\sqrt{x^2+\delta^2}$ and rationalizing. It is smooth through $a=b$, extreme values of $f$, and the coalescence of two roots. All these formulas use the full interval including negative $f$; omitting the term involving $v$ would ordinarily change a nonclosed quarter integral.

As $\delta$ decreases to zero at a regular nonzero value the charges recover the signed crossing sums by dominated convergence in the boundary integral. Taking finitely many positive widths is only a design objective, and cannot certify the sharp conditions.
