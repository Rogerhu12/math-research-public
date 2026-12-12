# R2274. Certified characteristic compressions and an infinite negative subspace on the fine sphere

**Computer-assisted theorem.** For the R2151 movie write $g=G(P_0)$ and $R_t=G(P_t)-g$. At each of the six times below a real characteristic wave on an open shoulder patch gives a strict *negative* first variation of the integrated squared relative metric error in the metric tangent of R2258. In addition the **position Hessian** of that energy has an infinite-dimensional negative subspace, even after imposing any prescribed finite list of scalar linear constraints on the displacement. No stationarity assumption is made.

### Directed contact calculation

Take the zero-based trial and contact indices from the R2179 witness archive. In the native shoulder frame let $B=\left(\begin{smallmatrix}a&b\\ b&c\end{smallmatrix}\right)$ be the moving second form with normal parallel to $P_x\times P_q$. Each calculation below verifies $D=b^2-ac>0$. For $\sigma=\pm1$ take the tangent
$$
 v_\sigma=
 \begin{cases}(-b+\sigma\sqrt D,a)& |a|>|c|,\\
 (c,-b+\sigma\sqrt D)&\text{otherwise}.
 \end{cases}
$$
These are null for $B$. For $v=(u,v')$ put $w=((gv)_2,-(gv)_1)$, so the covector $g w$ annihilates $v$. Compute $R_t(w,w)/g(w,w)$. Each listed integer $m$ means the ratio lies strictly between $(m-1)10^{-16}$ and $(m+1)10^{-16}$. The bound on the right is for the maximum absolute principal curvature at this same point.

|Time|Trial, contact|$m_-$|$m_+$|Curvature below|
|---|---|---:|---:|---:|
|$5/256$|1,1|−15229654|5226666|1.042820|
|.015225383132953851|1,1|−14438348|4969424|1.046076|
|1|2,0|−707604|−3789208|1.207800|
|.5|0,1|−2513314|2209235|1.170713|
|.25|1,1|−6534554|4830463|.873127|
|.75|2,0|−184040|−3527153|.908566|

The non-dyadic printed time denotes the stored binary64. The [directed calculation](../scripts/r2274/charge.py) uses the 320-bit Arb evaluation of [R2210](R2210-one-contact-eliminates-every-common-normal-height-on-the-locked-movie.md) including the six endpoint repairs, positive initial directional denominator and the exact two-by-two curvature formula. All six contact points and six times are evaluated. [Run 48911724269](https://github.com/Rogerhu12/math-research-public/actions/runs/48911724269), ZIP 16591017383, SHA-256 `50c57fd1898ba3c647be26f0aa9e0f0ca7f8093166ec61506e0efc034979cf3d`.

### Two distinct descent statements

For $I_t=\int\operatorname{tr}((g^{-1}R_t)^2)\,dA_g$ the derivative in a metric direction $H$ is $2\int\langle R_t,H\rangle_g\,dA_g$. The table supplies a unit characteristic covector $\ell$ with $\langle R_t,\ell^2\rangle_g<-2.5\cdot10^{-10}$ in every row, choosing the more negative column. Each strict inequality persists on a small open patch and a relative time interval by continuity of both separated lines. One can use smaller patches within smooth cells even at a cell edge. Choose nonzero smooth bumps there and nonnegative temporal weights one at the respective times with disjoint time supports away from zero. The sum of the weighted bump squares times the selected dyads gives a single continuous metric direction. Its derivative at each listed time is below $-5\cdot10^{-10}$ times the corresponding integral of the bump square. The actual compactly supported waves of R2238 in the local smooth characteristic coordinates realize this direction with remainder $O(\epsilon^{3/2})$ for an increment $\epsilon$, by taking $h=C\sqrt\epsilon$ with sufficiently large fixed $C$ and scaling the amplitudes by $1/C$. This also allows an arbitrarily small fixed $C^2$ cost, giving one movie with the same initial metric and strict decreases at all six times. By R2194 and R2245 choose that cost and then $\epsilon$ small enough to retain the geometric tests.

For the second claim fix any one time. The quadratic coefficient along a position test $V$ is
$$
 \int (|J_P V|_g^2+2\langle R_t,G(V)\rangle_g)\,dA_g .
$$
Take a smooth patch with a linear coordinate phase $\phi$ whose differential at its center is the selected covector. Shrink it so $\langle R_t,d\phi^2\rangle_g<0$ throughout. Inside any smaller disk take $V=n\,b\sin(k\phi)/k$ with nonzero smooth compactly supported bump $b$. Then $J_P V=-2B b\sin(k\phi)/k$ and $G(V)=b^2\cos^2(k\phi)d\phi^2+O(1/k)$. By integration in the phase variable the quadratic coefficient tends to $\int b^2\langle R_t,d\phi^2\rangle_g\,dA_g<0$. Use countably many disjoint smaller disks and a sufficiently large frequency in each. All finite linear combinations have diagonal quadratic form on these tests. Intersect their algebraic span with the kernels of the prescribed finite tests, including the first variation if desired. This still leaves infinite dimension.

Neither the energy gain nor the negative Hessian controls the full spectral maximum. The high-frequency tests of the second argument alone also give no fixed nonzero amplitude compatible with the curvature budget.
