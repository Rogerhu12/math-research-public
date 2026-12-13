# R3176. A computable two-sided approximation of the all-time inverse-label value

Use R3172 on the **fixed** full 393 motion $P$ and $g_*=F_0^*e$. This result brackets the optimal reduced directional price, with exact interpolation of ambient heights at each real time. The time contribution to the gap is $O(1/N)$, both with independent static solves and with a single polynomial per original closed interval. A second contribution from the semidefinite pair grid is $O(1/n^2)$, independent of minimum label separation. All prices in the proof are in ordinary units.

Fix a finite-dimensional dictionary $\mathcal D$ of $C^1$ tangent fields on $X=F_0$. At each time allow $V\in\mathcal D$ with $\|V\|_\infty\le m$, $\|dV\|_\infty\le L$ as in R3092, and any ambient $C^{1,1}$ height $f$ with the three R3112 bounds $d,b,A$. Write $a_{\mathcal D}$ for the supremum over time of the infimum of
$$
 \sup_{x\in M}\|G(t,x)-D(V)(x)-2T(t,x) f(P(t,x))\|_{\rm op}.
$$
Use R3136's $G,D,T$, in particular the unnormalized triple product. No assumption is made on how minimizers vary in time. An **upper** bound strictly below $9.899\cdot10^{-12}$ suffices for the R3104 conclusion, using R3116 and the R3092 selection with the zero pair near the initial time. A lower bound concerns this dictionary and reduced test only.

## Material charges

Cover the material sphere by finitely many boxes with representatives $x_i$, comparing matrices in local orthonormal frames. Include enough labels for values to separate the dictionary. This is possible by finite dimension. For a basis choose an invertible square submatrix of Cartesian component evaluations. Multiplying its inverse by the component bound $m$ in the row sum norm gives a coefficient cap for every solution feasible even just at the labels.

Over each box relative to its representative and uniformly in time let
$$
 e_P,\quad e_G,\quad e_T,\quad e_D,\quad e_V,\quad e_{dV}
$$
bound variations of the indicated positions, matrices and fields in their respective operator or Euclidean norms. In the last three dictionary-dependent estimates use the coefficient cap. Use regular charts through the poles. Put
$$
 T_0=\sup\|T\|,\qquad
 B_s=e_G+e_D+2d e_T+2bT_0 e_P+
 2L\,\max(e_V/m,e_{dV}/L).
$$
Upper bounds may replace all suprema. If the tangent inequalities and actual height price $a$ hold at the labels, the whole-sphere price is at most $a+B_s$ after rescaling $V$ by
$$
 \alpha=1/(1+\max(e_V/m,e_{dV}/L)).
$$
Indeed the tangent budgets now hold globally. The rescaling cost at each representative is at most $2L(1-\alpha)$. Transport to every label of its box costs the other four terms, using the Lipschitz bound of $f$. The charges tend to zero with box diameters for fixed $\mathcal D$ and a fixed separating submatrix, by uniform continuity. For Lipschitz first derivatives in the dictionary these terms are at most linear in the diameters with fixed regular charts.

## Independent finite problems

On each of the 392 intervals parameterize normalized physical time by $t=(1+\cos\theta)/2$. Let $M_P,M_G,M_T$ bound the angular speeds of $P,G,T$ over the full sphere and all intervals. Use
$$
 B_t=M_G+2d M_T+2bT_0 M_P .
$$
These constants can be computed without directional nets. For example for any constant-in-time references on an interval, the uniform norms of the differences multiplied by $6,12,18$ respectively suffice by the trigonometric Bernstein inequality and duality. The reference may depend on the label. In particular $M_G=12(2.035\cdot10^{-9})$ suffices, and $T_0=3.025$ suffices by R3116 and the bound on the unnormalized area ratio.

Take the $2N+1$ angles $j\pi/(2N)$ on $[0,\pi]$. Solve at each of them on the finite labels using tangent values and derivatives, singleton height proposals, the exact R3112 single and pair constraints and the two matrix signs of the price. This is a static cone problem, using R3112 (3) at radius zero for the pairs. Write $l_N$ for the maximum of their optimal values over all intervals. Then
$$
 l_N\le a_{\mathcal D}\le l_N+\frac{\pi B_t}{4N}+B_s . \tag{1}
$$
Restriction gives the lower bound by necessity in R3112. For the upper bound at any real time take the nearest sample of its interval. The R3112 function interpolating its singletons is a function on **all** ambient space. Reuse that same function at the new positions and the same tangent field. The change of the matrix has norm at most $B_t$ times the angle increment. Now apply the material charge. Infima can be used by adding arbitrarily small price slack. For nonoptimal solves use any certified dual lower bounds on the left and the largest feasible primal price on the right.

## One coupled polynomial on each full interval

Let $a_{N,n}$ be the finite SDP optimum from R3172 with the same labels. Use unknowns $V,l_i,u_i,p_i$ of degree at most $2N-2$ on each original interval. Use single-point R3112 bounds, interval order, tangent budgets at the labels and the directional price at both interval endpoints. Use the sampled pair rows without subtraction. Allow endpoint intervals protruding beyond $[-d,d]$ as in the first R3172 repair. In particular $l_i\le d,\ u_i\ge-d$ are still enforced by the single-point inequalities. They imply $W\le2d+c$, all that was needed in the sampled error estimate. Impose no matching across the original knots.

Then
$$
 a_{\mathcal D}\le a_{N,n}+T_0\epsilon_n+B_s,\qquad
 a_{N,n}\le l_N+\frac{\pi B_t\sqrt3}{\sqrt{4N^2+2}}. \tag{2}
$$
For the first inequality, widen both ends of every interval by $\epsilon_n/2$ at a real time. The first repair of R3172 works also with starting intervals, by exactly the same pair and obstacle argument. Its price is at most $T_0\epsilon_n$, and the material extension applies. No smoothness in time of the interpolating ambient functions is needed.

To prove the second inequality, reflect the static solutions evenly onto the $4N$ angles $\theta_j=2\pi j/(4N)$ of the full circle. Let $r_j$ be the circular distance from $\theta$ to $\theta_j$. With
$$
 D_N(\phi)=\sum_{k=0}^{N-1}e^{ik\phi},\qquad
 H_N=\sum_{|k|<N}(N-|k|)^2=(2N^3+N)/3
$$
use weights
$$
 \omega_j=\frac{|D_N(\theta-\theta_j)|^4}{4N H_N}.
$$
They sum to one by exact circular quadrature through degree $2N-2$. The average of $\sin^2(r_j/2)$ is $N/(2H_N)$. Indeed multiplying by $\cos(\theta-\theta_j)$ increases the degree by one, still below $4N$. The first cosine moment of the weights is the adjacent product sum of $a_k=(N-|k|)_+$ divided by $H_N$. The difference between $H_N$ and this sum is $\frac12\sum_k(a_k-a_{k-1})^2=N$. Therefore
$$
 \sum_j\omega_j r_j\le\pi\sqrt{\sum_j\omega_j\sin^2(r_j/2)}
 =\frac{\pi\sqrt3}{\sqrt{4N^2+2}}=:\tau_N.
$$
Every weighted combination of the evenly extended input lists is an even trigonometric polynomial of degree at most $2N-2$, hence a polynomial in $t$ of that degree.

Average the tangent fields, singleton heights $h_i$ and vectors $p_i$ with these weights. Use intervals about the averaged heights of half-width $H=bM_P\tau_N$. The single-point conditions hold by convexity and widening. For each static solution replace its chord by the target chord at $\theta$, increasing the violation by at most $2bM_P r_j$. At this fixed chord the violation is convex by R3172. Averaging and subtracting $2H$ proves the exact pair condition, hence all SDP pair rows. For the directional tests the cost at the averaged height is at most $l_N+(M_G+2dM_T)\tau_N$ because the tangent term is linear and $|h_i|\le d$. Widening costs $2T_0H$ more. This proves (2) on the entire original interval with no reserve for evaluating the time polynomial.

In particular (1)–(2) give a two-sided approximation with no assumed conditioning of the optimizers. Any claim of success still requires the numerical price including all charges. Optimizing over a nested family of dictionaries dense in the global $C^1$ tangent fields also converges to the unrestricted reduced price if the material charges and either time error bound tend to zero, and $\epsilon_n$ tends to zero in (2). To see this, at any price strictly above the unrestricted value choose static pairs at every time with slack. Each pair works nearby by continuity. Take a finite subcover, approximate its finitely many tangent fields in $C^1$ and scale slightly to enforce both bounds. All these approximants belong to one sufficiently large dictionary. This last density step gives no common dictionary-size rate.

