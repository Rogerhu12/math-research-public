# R4040. A separate analytic test for the new six-field price

Use R3924's pressure carrier and graph. The pressure part of the signed Gram test is unchanged. In nanounits write $V,h$ for the added fields. For the initial and moving physical positions write $B,F$ for their differentials and $J,K$ for their second derivatives, in chart units. To R3800's signed price in chart coordinates add
$$
 -2\operatorname{sym}\bigl(B^t(B\,DV+J[V])\bigr)
 +10^{-9}dh\,dh^t
 -2h\,\frac{(F_x\times F_q)\cdot K}{\sqrt{\det G}}.                 \tag{1}
$$
Here $G$ may be the initial **old B** Gram without pressure. Indeed R3848 and R3580 give $\sqrt{\det(F^tF)/\det G}$ within $3.3\cdot10^{-9}$ of one. Thus the error from using this denominator is below $.0000002$ ppb in relative metric by the curvature bound. This avoids any inverse root of a time-dependent function.

On any one local coordinate $z\in[-1,1]$ expand each entry at zero. For $\rho>1$ put $r=(\rho+\rho^{-1})/2$. Use power series mass $\sum_j r^j\|A_j\|$ with any compatible norms, in particular the sum of absolute values as a majorant. For angular harmonics of frequency $m$ on a half-width $b$ take $e^{|m|br}$, reduced by one for the nonconstant part alone. For radial powers of degree $m$ in $z$ the weight is $r^m$. For a cosine of order $m$ on the full time variable restricted to a subinterval of fractional width $1/N$, take $T_m(1+r/N)$. Indeed its Taylor coefficients before restriction are bounded by the absolute endpoint derivatives divided by the respective factorials. These estimates work uniformly in the other real coordinates, with no joint complex extension required.

If the nonconstant part of the initial Gram has mass at most $.21^2\eta$, conjugate by the central inverse square root. Require the central Gram to dominate $.21^2 I$. In dimension two the determinant after conjugation then differs from one by mass at most $2\eta+\eta^2$. For the quadratic term use the mixed determinant, bounded by the product of operator norms from the trace formula with the adjugate. Thus the mass of the inverse denominator in (1) is at most
$$
 D=(.21^2\sqrt{1-2\eta-\eta^2})^{-1}
$$
when defined, by absolute convergence of the binomial series.

One may use Bernstein controls to bound the various splines on these cells. With original degree at most $p$, original width $w$ and local half-width $b$, multiply a bound on control norms by $(1+2rb/w)^p$. Indeed the derivative controls use $j$th differences, of norm at most $2^j$ times the control bound. For a time interval of an affine field the factor is at most $1+r$. Denote by $e$ the largest applicable factor for the three graph fields and their first derivatives. If $B,J,F,K$ now denote mass bounds, the sum in (1) has mass at most
$$
 M=2B(.396 eJ+9.81e B)+10^{-9}(293 e)^2+3.63 e F^2 K D.
$$
Use R3924 on each field control, with the same spatial degrees on every material subcell. For the cross product use $\|F_x\times F_q\|\le \|F\|_F^2/2$ and its two-slot form before summing. The estimate permits the corresponding bound by entry sums.

Interpolation on the Lobatto grid of degree $n$ in this axis costs at most $4M\rho^{-n-1}$. Indeed the coefficients of the Laurent expansion of $((u+u^{-1})/2)^j$ are nonnegative, symmetric, and have sum $r^j$ weighted by powers of $\rho$. Thus the Chebyshev coefficients above $n$ have total mass at most $2M\rho^{-n-1}$. Each discarded cosine costs at most twice its mass including alias. Telescope through the three axes, multiplying each later error by the preceding interpolation norms as in R3964. This lemma bounds interpolation of the added price. The differential series truncations, arithmetic, sampled price, metric comparison and all support cells remain separate tests.
