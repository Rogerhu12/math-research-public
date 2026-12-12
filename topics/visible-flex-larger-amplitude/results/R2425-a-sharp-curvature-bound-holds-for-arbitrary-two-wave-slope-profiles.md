# R2425. A sharp curvature bound holds for arbitrary two-wave slope profiles

Fix the R2417 chart, curvature allowance $k=\kappa(1+\delta)^2+E_{\rm II}$, $\gamma=g^{-1}(du,du)>0$, $e=(du)^\sharp/\sqrt\gamma$, and $k_0=\mathrm{II}_F(e,e)$. Use any smooth $2\pi$-periodic derivative profile $p(\xi)$ of mean zero and root-mean-square $A=|r_1|/h>0$ in the interacting R2238 cell. The opposite slope profile is any smooth periodic $q(\eta)$. Suppose the positive-Jacobian condition and curvature budget hold at all phases. Then $k>|k_0|$ and
$$
 h\ge {\sqrt3\,|r_1|\over\pi}
 \left[\left({\gamma\over k+k_0}-{1\over2b}\right)_+
      +\left({\gamma\over k-k_0}+{1\over2b}\right)_+\right]
 \ \ge\ {2\sqrt3\over\pi}\,{|r_1|\gamma k\over k^2-k_0^2}.
$$
The same conclusion holds for the other branch with $dv$. The inequality applies to nonsinusoidal profiles and imposes a curvature cost on each prescribed physical energy.

**Sharp one-dimensional slope inequality.** If $p$ has period $T$, minimum $l$, maximum $L$, and $-n\le p'\le m$ with $m,n>0$, then
$$
 {\rm sd}(p)\le {T\over\sqrt{12}}\frac{mn}{m+n}.
$$
For any continuous nonnegative test $\varphi$, integrate from a minimum to a maximum and back along the period. The fundamental theorem and the upper and lower slope bounds give
$\int_0^T\varphi(p(t))dt\ge (1/m+1/n)\int_l^L\varphi(z)dz$.
Take first $\varphi=1$ to get $R=L-l\le T/(1/m+1/n)$. Take next $\varphi(z)=(z-l)(L-z)$ on the range. The identity $(z-(L+l)/2)^2=R^2/4-\varphi(z)$ gives
$$
 {\rm Var}(p)\le {R^2\over4}-{(1/m+1/n)R^3\over 6T}.
$$
The right side increases on the allowed interval for $R$, proving the inequality. The asymmetric triangular slope that rises at $m$ and falls at $-n$ has uniform occupation on its full range and attains equality. Periodic mollification gives smooth profiles arbitrarily close at the same derivative bounds; a rescaling converging to one restores a specified rms.

**Apply the two physical phases.** The R2238 inverse-phase map has $2bs=p+q$, and its fast normal potentials satisfy $D_yW=(-p,-q)$. Hence $D_y^2W=-\operatorname{diag}(p',q')+(p',q')^T(p',q')/(2b+p'+q')$, for general periodic profiles. Choose an opposing phase with $q'=0$. At $p'=x$, the leading second form on $e$ equals $k_0-\gamma x/(1+x/(2b))$. Since the true normal-numerator and metric debts have been charged in $k$, the modulus must be at most $k$. At $m=\max p'$ and $-n=\min p'$ this requires
$$
 {1\over m}\ge c_+=\left({\gamma\over k+k_0}-{1\over2b}\right)_+,\quad
 {1\over n}\ge c_-=\left({\gamma\over k-k_0}+{1\over2b}\right)_+ .
$$
A nonconstant periodic slope takes both signs of its derivative, so $k>|k_0|$. Combining these bounds with the sharp slope inequality at $T=2\pi$ gives the result.

**Joint nonfolding price.** For a pair of nonzero physical roots define $D_i=\pi h/(\sqrt3|r_i|)$ and compute $c_{+,i},c_{-,i}$ for each axis. The single-axis bounds imply $D_i\ge c_{+,i}+c_{-,i}$. For $b>0$, nonfolding over *independent* phases also requires
$$
 \sum_i {1\over D_i-c_{+,i}}<2b.
$$
Indeed $1/n_i\le D_i-1/m_i\le D_i-c_{+,i}$, whereas the least value of $2b+p'_1+p'_2$ is $2b-n_1-n_2$. When $b<0$, use $c_{-,i}$ in the sum and $2|b|$ on the right by testing the two positive extrema. A nonpositive denominator is infeasible. With strict slack these scalar derivative-range constraints are attainable using independent smoothed triangular profiles: choose positive reciprocals of slope extrema summing to $D_i$, put as much as needed on the fold-controlling sign, and invoke the sharp construction. This attainability concerns the two selected directional tests and the nonfolding constraint. The full two-dimensional curvature spectrum, slow cutoff costs, and the higher-order metric still require separate evaluation.
