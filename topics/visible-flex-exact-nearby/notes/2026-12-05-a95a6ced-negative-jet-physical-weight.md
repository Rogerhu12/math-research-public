# Physical weights for the differentiated R400 error

This supplement compares to the identical dyadic raw-angle Taylor field and uses the continuous residuals, clock bounds, endpoint jumps and paired FFT ledger of the [all-slab proof](2026-12-05-a95a6ced-negative-jet-verification.md). It is a second comparison on the same genuine frozen negative body.

Write $X,Y$ for the two early R400 fields $u/n-v,-u/n-v$ or the two late fields $u-nv,-u-nv$. Put $z=n^2$ early, $z=1$ late, $\lambda=An$ early, $\lambda=A$ late, and $D_+=\partial_t+\lambda Y\partial_\theta,\ D_-=\partial_t-\lambda X\partial_\theta$. The regular nonlinear part of $D_+X$ is $\beta Y(1+zX^2)$ and that of $D_-Y$ is $\beta X(1+zY^2)$. The logarithmic norm of the remaining two-by-two linear matrix is at most the same $\zeta$ used in R400. The true weight $\omega=-v$ is everywhere strictly positive by the negative continuation theorem. The following exact identities retain the sign of the leading transport term:
$$
 zXY=n^2v^2-u^2=:d,\qquad
 D_+\log\omega=\lambda Y_\theta+\beta(1+d),\qquad
 D_-\log\omega=-\lambda X_\theta+\beta(1+d).
$$
Indeed $X+Y=2\omega$ early and $X+Y=2n\omega$ late. Differentiating the sum on a $+$ characteristic adds $\lambda(X+Y)Y_\theta$ to the sum of the two right sides; on a $-$ characteristic it subtracts $\lambda(X+Y)X_\theta$. The singular linear sum vanishes early, and equals $(n'/n)(X+Y)$ late. Division by $2n$ cancels the latter contribution exactly.

Let $\delta X=X-\bar X$ and likewise for $Y$. On a time slab define $S_j$ to majorize the common $L^\infty$ norm of $\omega^j\partial_\theta^j(\delta X,\delta Y)$, $0\le j\le2$. Write $\mu\le\omega\le m$, $e_0=S_0$, $e_1=S_1/\mu$, $T_i=H_i+e_i$ for $i=0,1$, where $H_i$ bounds the $i$-th angular derivatives of the two approximate transformed fields. Put $D=n_{\max}^2m^2\ge d$ and let $r_j$ majorize the two actual transformed residuals. It suffices to integrate the following increasing inequalities with right-hand sides evaluated on whole positive boxes:
$$
\begin{split}
 S_0'&\ge[\zeta+\beta(1+3zT_0^2)+\lambda H_1]S_0+r_0,\\
 S_1'&\ge[\zeta+\beta(2+3D+zT_0^2)+\lambda H_1]S_1
       +m[r_1+6\beta z H_1T_0e_0+\lambda H_2 e_0],\\
 S_2'&\ge[\zeta+\beta(3+4D+zT_0^2)+\lambda(H_1+e_1)]S_2\\
 &\quad+m^2[r_2+\beta z(6H_2T_0e_0+6T_1^2e_0+12T_0T_1e_1)
                  +\lambda(H_3e_0+3H_2e_1)].
\end{split}
$$
All displayed radial coefficients on the right can be replaced by their true interval upper bounds.

To verify these inequalities, subtract the two equations on a true characteristic. For the $X$ component the new source is $-\lambda\delta Y\bar X_\theta$ besides the regular and singular source differences and residual. On differentiating $j$ times the commutator includes $-j\lambda Y_\theta\partial_\theta^j\delta X$. The derivative of $\omega^j$ cancels that term and leaves $j\beta(1+d)$. This calculation applies at the same material point to the $Y$ row with both signs reversed. The same scalar weight multiplies both rows of the singular linear system, preserving its logarithmic norm $\zeta$.

In $\partial_\theta^j(YX^2-\bar Y\bar X^2)$, for $j=1,2$, the principal error terms are $X^2\partial_\theta^j\delta Y+2XY\partial_\theta^j\delta X$. The second term is diagonal with signed coefficient $2d\beta$, hence the coefficient bound $2D\beta$. The remaining top-order terms contain only approximate $j$-th derivatives times field differences and cost at most $6H_jT_0e_0$. At $j=2$ the two lower monomials before differencing are $4XX'Y'+2Y(X')^2$. Telescoping gives the additional $6T_1^2e_0+12T_0T_1e_1$. The residual in the differentiated transport, after the exact cancellation, costs at $j=1$ at most $\lambda[H_1 S_1+mH_2e_0]$. At $j=2$ the remaining commutator is $-\lambda Y_{\theta\theta}\delta X_\theta$. Its error part costs $\lambda e_1 S_2$ and its approximate part at most $\lambda m^2H_2e_1$. The other twice-differentiated product costs $\lambda[H_1 S_2+m^2(2H_2e_1+H_3e_0)]$. These are the claimed rows. Smooth interior estimates pass to the root in the same weak $W^{2,\infty}$ sense as R400.

For the late unscaled $v,v_\theta$ comparison use R400's two original inequalities, substituting $S_0,S_1/\mu$ for the lower unscaled errors. The transport forcing term $\lambda|v|\,|\delta u_\theta|$ is at most $\lambda S_1$, because the mean/difference giving $\delta u_\theta$ has weight $\omega$. Likewise $\lambda |v|\,|\delta u_{\theta\theta}|$ is at most $\lambda S_2/\mu$. At the switch multiply $S_0,S_1,S_2$ by $n(t_s)$. The entering $v,v_\theta$ errors are bounded by the outgoing early $S_0,S_1/\mu$. Across any dyadic jump, multiply its earlier unweighted $j$-jet cost by $m^j$. The original two unscaled $v$ jump costs are unchanged.

For the weight enclosure the bootstrap requires the unweighted $S_0$ early and $v$ error late to be $<.001$ on each entire scalar box. The field's upper physical $v$ norm plus $.001$ supplies $m$. A lower bound is computed on each of the eight stored time intervals. At either stored Fourier endpoint enclose $\min(-\bar v)$ by the common long-double spatial FFT, its paired evaluation error, and $\pi W_1(v)/(2N)$ for the nearest-node discrepancy. The actual dyadic field on each slab satisfies
$$
 |\bar v_t|\le r_{v,0}+A(h_0 k_1+k_0h_1)+\beta k_0(1+h_0^2+n_{\max}^2 k_0^2),
$$
where $h_i,k_i$ are its physical $u,v$ derivative envelopes. Subtract the cumulative integral of this bound and all intervening $v$ jumps from the nearer available endpoint lower bound, using both endpoints and taking the maximum. Charging the entire current cell and its jump bounds its full time interval. Subtract $.001$ to enclose the true $\omega$. Every computed $\mu$ must be positive. Cumulative sums have at most 1536 long-double additions; the implementation separately enlarges them by $10^{-10}$. All remaining errors and stepwise first-exit tests use the same outward reserves as the original comparison.

The [weighted program](2026-12-05-a95a6ced-negative-jet-weighted.py) returns five actual physical errors for the same reconstruction. Each component can be combined by minimum with the independent original R400 upper bound.
