# R2206. Eliminate common normal heights and control smoothing of the actual graphs

**Proved.** A single normal height carried by a moving reference changes the metric *differences* by a pointwise quadratic, without derivatives of the height. At R2151 regularity a direct normal graph may have insufficient differentiability. The following strict test includes the smoothing step and its actual curvature cost.

Write $P_t$ for R2151, $a_t=P_t^*e$, $n_t$ for its oriented normal, $A_t=dP_t$, $dn_t=-A_tS_t$, $b_t=a_tS_t$, $c_t=a_t S_t^2$. Write $\Delta B=B_t-B_0$. For one $C^2$ scalar $f$ on the material sphere put $Y_t=P_t+f n_t$. Direct multiplication gives
$$
 Y_t^*e=a_t-2f b_t+f^2c_t+df\otimes df,\qquad
 \Delta(Y^*e)=\Delta a-2f\Delta b+f^2\Delta c .
$$
Thus at a single point any three material directions and times give three scalar quadratic tests with the *same unknown*. In particular if $r,l,q$ are the three vectors of constant, linear and quadratic coefficients, each row divided by its initial $a_0$ length squared, $w=l\times q$ gives $w\cdot r$ for every height. If $Y_0^*e\le B a_0$ and $w\ne0$, the relative operator error is at least $|w\cdot r|/(B\|w\|_1)$. This test is independent of any spectral truncation of $f$.

**A denominator for thick graphs.** For $|f|\le.00008$ suppose the initial graph is a $C^2$ embedded surface with reach at least one tenth of its diameter, allowing a different regular parametrization. Then one may use $B=1.002$. Indeed its diameter exceeds two by the R2118 initial opposite marks and the R2151 position bound, so its reach exceeds $.2$. On the graph the old signed distance equals $f$. Its ambient Hessian has norm at most $1/(.3308-.00008)$ by the old tube. On any unit speed geodesic of the new image the second derivative of signed distance therefore has magnitude below $8.1$. The centered difference with step $s$ bounds its first derivative by $.00008/s+8.1s/2$. Optimize in $s$ to obtain $df^2\le .001296 Y_0^*e$ as quadratic forms. Consequently one can use
$$
 B=(1+3.0229\cdot .00008)^2/(1-.001296)<1.002
$$
or the indicated larger number.

**Sufficient geometric budget.** Use $a_t$ norms for all derivatives at each time. Take uniform bounds $F,p,j$ on $|f|,|df|,|\nabla df|$, and $L$ on the essential operator norm of $\nabla S_t$. With $k=3.0229$ and $m=1-kF>0$, a bound for the actual normal curvature almost everywhere is
$$
 K_f=\frac{k}{m}+\frac{j+(p/m)(2pk+FL)}{m^2}.
$$
In fact $dY=A(I-fS)+n\,df$. Its smaller singular value in this frame is at least $m$. A unit normal is $(n-Aw)/\sqrt{1+|w|^2}$ for $w=(I-fS)^{-1}\operatorname{grad} f$. The covariant second derivative on a unit vector $v$ is
$$
 n\{a(Sv,(I-fS)v)+\nabla df(v,v)\}
 -A\{2df(v)Sv+f(\nabla_v S)v\}.
$$
For the first term use $|a(Sv,(I-fS)v)|\le(k/m)|(I-fS)v|^2$. Bounding the rest gives the formula. In particular a constant height of magnitude at most $.00005$ passes the curvature test $K_f<3.0234$.

**Smoothing.** R2151 has bounded third spatial derivatives on each open piece, uniformly over time. At a pole the nonpolynomial Cartesian terms are finite sums of $r^j$ times smooth angular functions with $j\ge3$, whose third derivatives are bounded off the origin. Across the finitely many latitude junctions the two jets agree. In smooth collar coordinates this gives uniform spatial $C^{2,1}$ and hence finite $L$. Thus $Y$ has uniform spatial $C^{1,1}$ and is continuous in spatial $C^1$ over time.

Suppose $F<.00008$, $K_f<3.0234$, and the quadratic metric test gives a strict uniform error below one ppm relative to $Y_0^*e$. Smooth $Y$ in space by nonnegative mollifiers on finitely many larger coordinate patches and combine on their interiors with a smooth partition of unity. The positions and first jets converge uniformly including time. For fixed smoothing radius the result depends continuously on time in spatial $C^2$. In a second derivative the terms with differentiated partition functions sum to $o(1)$ by first-jet convergence. In the remaining averages project onto the new unit normal. Replacing this by the local original normals costs $o(1)$ by uniform continuity and the uniform essential second derivative bound. Changing coordinates in these derivatives adds tangent terms annihilated by the original normals. Thus on chart-unit $v$ the projected second derivative is bounded in magnitude by $K_f|dY(v)|^2+o(1)$, uniformly. The positive tangent lower bound gives curvature at most $K_f+o(1)$.

All three strict tests persist for small radii, including comparison to the smoothed initial metric. Since the length distortion over $P$ is at most $1+kF+p$ before smoothing, imposing $1+kF+p<1.006$ suffices to apply R2194 and recover thickness and both displacement inequalities. The smoothed initial immersion must then be frozen. Varying the smoothing radius in this construction does not constitute a fixed-input refinement.

For actual $C^2$ unit fields $N_t$ one can also work directly. The coefficient linear in $f$ becomes $\Delta(A^T dN+dN^T A)$, the quadratic coefficient becomes $\Delta(dN^T dN)$, and the extra error is the symmetric sum of $\Delta(A^T N)\otimes df$ with its transpose. Even in this version the $df\otimes df$ terms cancel exactly. The formula also applies after modifying the moving base positions, which changes the three test rows.
