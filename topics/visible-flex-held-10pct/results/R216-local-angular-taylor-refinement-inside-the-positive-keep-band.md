# R216. Moving angular Taylor expansions extend the keep collar into its positive-curvature band

The R208/R210/R215 normalized spatial rim and its complete two-jet generate an embedded exact periodic isometry for the fixed keep metric c9ab1417 on
$$
 663/2500=.2652\le r\le R .
$$
Its width exceeds .02979999999999998. Measured from the actual interior curvature zero $r_c=.2659326605557509\ldots$, the extension into the next positive-curvature region has width greater than .00073266055. This larger interval uses the original metric, spatial frame and material coordinates at the same rim. A new convergent sequence consists of finite **local** angular Taylor polynomials, posed at moving real centers. The estimate applies uniformly to every center around the full physical circle. A global closed-surface extension remains a distinct problem.

## Regular through the type change

Put $x=\log(r/r_c),\ t=-x,\ n=II_{\theta\theta}/r,\ m=II_{r\theta},\ z=1/n,\ v=m/n,\ q=rE_r/(2E),\ c=d\psi/d\theta$. All angles below are the original raw material angle $\psi$ of the normalized spatial curve. $E=1+w^2$ is the signed keep profile. At $r_c$, R215 gives a strip $S>.01049752$, $\sup|f|<.877050$ for $f=\log(-16n)$, $\sup|v|<1.64325$ and $\sup|v_\psi|<6.25991$. In particular, $z=-16e^{-f}$ is analytic there and $|z|\le A=16\exp(\sup|f|)<38.578$. Let $V,Z$ be the signed R215 modulus and derivative upper bounds for $v$. Let $C,C_1$ bound the Wiener norms of $c,c_\psi$ on every strip of width $\le.035$, as in R215.

The exact physical evolution in increasing $t$ is
$$
 z_t+cv z_\psi=cz v_\psi+z\ell,\qquad
 v_t+cv v_\psi=-c qz z_\psi+(1-q)v+v\ell,\qquad
 \ell=(v^2+qz^2)/E.                                             \tag{1}
$$
This follows by differentiating $z=1/n$ and substituting the two original Codazzi equations. It uses no division by a square root of $q$. Conversely $n=1/z,\ m=nv,\ rII_{rr}=(m^2+q)/n$ give the original Gauss and Codazzi equations wherever $z\ne0$.

## One angular norm valid at every center

For each real entering angle $\psi_b$, freeze the **real** velocity $a_b=c(\psi_b)v(0,\psi_b)$, center at $\psi_b+a_bt$, and use $\eta=\psi-\psi_b-a_b t$. In (1) the spatial transport coefficient becomes $cv-a_b$. Subtract the two entering constants $z_b=z(0,\psi_b), v_b=v(0,\psi_b)$. On local analytic Taylor series use the Banach algebra norm $\|b\|_\rho=\sum_{j\ge0}|b_j|\rho^j$, and put $\beta=.01,\ \rho(0)=.004$. The initial weighted oscillation is bounded by
$$
 U=\beta\|z-z_b\|_\rho+\|v-v_b\|_\rho
 \ \le\ \beta A\,\frac{\rho(0)}{S-\rho(0)}
          +Z\,\frac{\rho(0)}{1-\rho(0)/S}<.277943.
$$
This uses the Cauchy coefficient bounds for the full incoming $z$ and for $v_\psi$. In particular the oscillation estimate for $v$ does not pay the constant velocity $v_b$.

For a finite Taylor section of degree $M$, truncate the initial series and apply the projection to each complete right side at the end, retaining the known smooth coefficient $c(\psi_b+a_b t+\eta)$ prior to projection. In any ball of the above norm, bound $\|z\|\le A+U/\beta=Z_*,\ \|v\|\le V+U=V_*$, and $\|\ell\|\le L=V_*^2+Q Z_*^2$, where $Q=\sup_{\rm cell}|q|$. By expanding the exact Fourier series of $c$ about the moving real center, its Taylor norm is at most $C$, since the sum of the absolute Taylor series for each Fourier exponential is $e^{|j|\rho}$. Likewise
$$
 \|cv-a_b\|\le C U+C_1V(CVt+\rho(0)).
$$
Here $\|c(\psi_b+a_bt+\eta)-c(\psi_b)\|\le C_1(|a_b|t+\rho)$ comes from integrating its derivative between the centers and then along the Taylor variable.

The coefficient of the unknown derivatives, in the weighted sum with relative coefficient $\beta$, is at most
$$
 A_* = C U+C_1V(CVt+\rho(0)) + C Z_*\max(\beta,Q/\beta).
$$
Shrinking $\rho$ with speed $A_*+.001$ absorbs all of these terms: the weight derivative of the local Taylor norm is exactly $\rho'\sum j|b_j|\rho^{j-1}$. The lower-order comparison is
$$
 D^+ U\le (\beta Z_*+V_*)L+(1+Q)V_* .                          \tag{2}
$$
These estimates require the full positive-band coefficients, with only absolute values entering $Q$; uniform reality and positivity of $E$ are sufficient.

The checker divides the interval from the signed R215 isolating bracket of $r_c$ to $663/2500$ into 160 original physical cells, expanding each cell to cover the uncertainty in its entering radius. For the $i$-th affine interpolation in radius, its upper endpoint uses the upper root bracket and its lower endpoint uses the lower root bracket. These cells cover the true material interval. Their upper time costs $(h-l)/l$ sum to less than .002759. Each signed macro and its derivative is enclosed by the original R215 interval evaluator. The maximum cell $Q$ is below .000178918. Solve the increasing scalar comparison (2) with the verified supersolution boxes of R215, using the entire box to pay the radius loss. This gives
$$
 U<.313521,\qquad A_*<1.564683,\qquad
 \rho(t)>.00096960
$$
at all times. In particular no finite Taylor section can blow up. The construction does not impose artificial boundary data at the sides of the moving Taylor discs.

## Full convergence and compatibility of the moving charts

Projection has norm at most one in the local series algebra. For any fixed $0<\epsilon<.00016$, the derivative satisfies
$\|\partial_\eta b\|_{\rho-\epsilon}\le\|b\|_\rho/\epsilon$, by $j(\rho-\epsilon)^{j-1}\epsilon\le\rho^j-(\rho-\epsilon)^j$. The unprojected polynomial right sides are bounded there uniformly in $M$ by the preceding bounds. Passing from $\rho-\epsilon$ to $\rho-2\epsilon$ bounds the discarded Taylor tail by a fixed constant times $(1-\epsilon/\rho(0))^{M+1}$. For two different cutoffs, the coefficient multiplying derivatives of their difference is bounded by the same $A_*$ and is absorbed by the common shrinking radius. The remaining differences are Lipschitz in the two fields on the smaller disc: all state coefficients in (1) are polynomials, the other physical coefficients are prescribed and bounded, and the differentiated comparison field is bounded by its $\epsilon$-gap estimate. The upper Dini derivative of the difference is consequently at most a uniform finite Lipschitz constant times the difference plus the two omitted tails. The initial Taylor tails have the same geometric bound. Scalar integration proves that the full sequence is Cauchy uniformly in time and in the initial real center on the fixed radius $1/4000$, and indeed on all the moving smaller discs just described. On compact smaller discs its differentiated equations converge as well. The integral identity yields a genuine solution of (1); the same argument with zero omitted tail gives local uniqueness. Equivalently, on the remaining strictly positive strip one can apply ordinary local analytic uniqueness for this analytic first-order Cauchy system. The complex radius of the limiting holomorphic function at each time is at least $\rho(t)$, by taking the union over arbitrarily small $\epsilon$.

The centers remain ordered and cover the real circle. Their real angular derivative differs from one by at most $t(C_1V+CZ)<.017271$. Choose a fine finite periodic chain of such centers spaced by less than one tenth of the smallest certified disc. Adjacent discs overlap on a connected time interval from the initial line through every attained radius. The local solutions agree initially, hence agree there by uniqueness and continuation on the common analytic neighborhoods. The finite chain covers the circle, and any extra center agrees with its neighbors. Reflection and a full turn give a real periodic original solution. At $r_c$ its actual entering germ agrees with R215. This argument gives agreement both with R215 on its old short positive appendage and between the moving charts along the larger interval.

The local finite Taylor equations do not need to divide by $z_M$. For the true limit, along a characteristic of $cv$ the $z$ equation is linear in $z$ with multiplier $c v_\psi+\ell$. On the real circle all coefficients are continuous, so real $z$ never vanishes. For a compact smaller complex disc, run the characteristic backwards in the moving coordinate: the speed has modulus $\le\|cv-a_b\|_\rho<A_*+.001$, strictly less than the outward expansion speed of the backwards disc. The trajectory stays in the preceding discs, and the continuous multiplier is bounded on the compact trajectory. The entering $z=-16e^{-f}$ is nonzero there; the complex limit is therefore nonvanishing. Thus the physical shape fields reconstructed from the local Taylor limits solve the complete original equations. On compact subsets sufficiently large Taylor orders can likewise be inverted, and the differentiated convergence yields convergence of the reconstructed unprojected Codazzi residuals. This finite sequence is defined in local analytic coordinates; no additional old annular boundary-value solve is inferred.

## Real frame and embedding

At the center of any moving Taylor disc, $|v_\psi|\le U/\rho$, by its linear Taylor coefficient; the moving centers cover all real angles. The verifier sums on each full cell the growth bound
$\Delta t(CU/\rho+L)$ for $|\log |n||$ along the true real characteristic, using the cell upper $U$ and lower $\rho$. The total is below .373944 and $|n|<.219145$ there. As in R215, $|m|\le |n|V_*$ and $|m^2+q|/|n|\le |n|(V_*^2+QZ_*^2)$. The radial frame integrals from the prescribed R208 spatial rim therefore extend the exact periodic isometry. Over the entire collar the signed spatial bounds are
$$
 |X_h-R(\cos\psi,\sin\psi)|<.030120,\qquad
 |T_h-(-\sin\psi,\cos\psi)|<.013291,\qquad \nu_z>.777286 .
$$
The horizontal angular slices have winding one and positive polar-angle derivative; at a fixed polar angle the radial derivative of the horizontal radius is positive by $r\sqrt E\,\nu_z>0$. This proves embedding, and preserves the original normalized spatial two-jet at $R$.

Run keep_positive_local_series.py with the signed outputs of R215 and R210 (--curves and --rim), the raw keep boundary (--raw), fixed geometry 80c24803 (--geometry), and --out. The code reuses the exact metric evaluator and rational comparison-box arithmetic from R215.

## Source and generated output

- [keep_positive_local_series.py](../scripts/resume_980f70e5/keep_positive_local_series.py): SHA256 `a4dfaf926120edb5527ddd069fa5fb62d6da214a6f4c0f13a2699884a5b9c326`.

- Generated `keep-positive-local-series.json`: SHA256 `d70752e5fe9695ca3bd945d16d56915e971973452002df33b7df15e8959bc5e4`; regenerated from the listed original inputs, not stored as a repository input.
