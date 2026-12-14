# R3840. A simultaneous smoothing test with tangential and normal fields

In a planar material chart put $G=dY\,dY^t$, using rows for partial derivatives. Let $Y$ be $C^2$ with $\operatorname{Lip}(D^2Y)\le L$. It suffices that it is piecewise $C^3$ with $|D^3Y|\le L$ on finitely many closed grid cells and has matching two-jets. Write $N$ for its unit normal, $\mathrm{II}=N\cdot D^2Y$, and $\Gamma=D^2Y\,dY^tG^{-1}$ for the Christoffel coefficients. Consider
$$
 F=Y-dY^t V+hN .
$$
Here $V,h$ are $C^2$, supported in a common compact subset of the chart. Assume the following operator norm bounds, using the minimum stretch of $Y$.
$$
 s_{\min}(dY)\ge.21,\qquad (|dY|,|D^2Y|,|dN|)\le(3,8,10),
$$
$$
 (|V|,|dV|,|D^2V|)\le(2\cdot10^{-10},2\cdot10^{-8},.0004),
 \qquad (|h|,|dh|,|D^2h|)\le(4\cdot10^{-9},.000045,2.5).
$$
In particular all quantities use the true chart derivatives of the physical fields. Then almost everywhere
$$
 |\mathrm{II}_F-(\mathrm{II}+D^2h-\Gamma\cdot dh)|
 < 1.3\cdot10^{-6}+2.05\cdot10^{-10}L .
$$
For $L\le200000$ the cost is below $.000043$. The subtraction is the covariant Hessian correction.

Indeed set $A=dF\,dY^tG^{-1}$ and $b=dF\,N=dh-\mathrm{II}\,V$. Then
$$
 |A-I|\le |dV|+(8|V|+10|h|)/.21<2.19\cdot10^{-7}.
$$
For $c=A^{-1}b$ we have $|c|<4.501\cdot10^{-5}$ and $|c-dh|<1.61\cdot10^{-9}$. Since $dF=A\,dY+bN^t$, the oriented normal is
$$
 n=\alpha(N-dY^tG^{-1}c),\qquad
 \alpha=(1+c^tG^{-1}c)^{-1/2}.
$$
Thus $1-\alpha<2.3\cdot10^{-8}$, $|n-N|<.000215$, $dY\,n=-\alpha c$. The projection of $D^2Y+N D^2h$ is exactly $\alpha(\mathrm{II}+D^2h-\Gamma\cdot c)$. The error in this part is at most
$$
 2.3\cdot10^{-8}(10.502)+(8/.21)1.61\cdot10^{-9}.
$$
Differentiating $N\cdot N=1$ and $dY\,N=0$ twice gives normal and tangential bounds $100,(L+160)/.21$ for $D^2N$, respectively. For a unit direction the remaining product terms therefore cost at most
$$
 2\cdot10^{-10}L + 16(2\cdot10^{-8})+.0004(4.501\cdot10^{-5})
 +2(.000045)10(.000215)
 +4\cdot10^{-9}(100+.000215(L+160)/.21).
$$
Their sum gives the stated estimate by symmetry.

Suppose these bounds hold uniformly along a motion continuous in time in the spatial $C^2$ data, including the initial data. If the two signs $k g_F\pm(\mathrm{II}+D^2h-\Gamma\cdot dh)$ have a uniform reserve strictly exceeding the displayed error, $g_F=dF\,dF^t$, there is a spatial $C^2$ realization with curvatures strictly below $k$, costing arbitrarily little in Gram price. This also works simultaneously on any finite comparison list using identical initial data, with **one** resulting initial metric. It allows nonzero common initial height.

Indeed $F$ is uniformly $C^{1,1}$. Apply the same smooth compactly supported convolution kernel of radius $r$ in material coordinates to all maps, mixing with the original by a fixed smooth cutoff equal to one near the perturbations. On that neighborhood the averaged differential and the associated normals converge uniformly as $r\to0$. The difference of its Gram from the averaged Gram tends uniformly to zero. The projected second derivatives differ from the averages of $\mathrm{II}_F$ by at most the uniform bound on $D^2F$ times the largest normal difference on a kernel support, tending to zero. There is no derivative measure on seams since $dF$ is continuous. Thus the strict signs persist for small $r$. Off this neighborhood use uniform $C^2$ convergence on $Y$, also on the cutoff transition. Fixed positive $r$ gives time continuity in spatial $C^2$. The initial metric and every moving metric converge uniformly, and minimum stretch is uniformly positive, so the relative prices converge uniformly. Choose the radius once before defining this entire comparison, including time zero. This gives a new fixed initial map, with no claim of preserving a previously specified metric. The same radius and cutoff keep every common endpoint common. Alternatively average only $F-Y$. The additional term $Y-\bar Y$ tends uniformly to zero in $C^2$ and preserves the conclusion. This version keeps the original initial map when $V=h=0$ there, and preserves common endpoints whenever both $F$ and $Y$ agree there across levels. On a reflected cylinder use an even kernel and invariant cutoff. Global support, amplitude, all other charts and bounds on the input jets remain separate tests.
