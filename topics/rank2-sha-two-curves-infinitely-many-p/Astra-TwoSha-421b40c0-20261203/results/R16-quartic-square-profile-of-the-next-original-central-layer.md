# R16 — A quartic square profile in the next common layer of the original short central weights

**已证明；中间进展。** For $(d,b,\lambda)=(137,1,137)$ or $(219,3,73)$ set $M=p+1$ at a sufficiently large inert prime $p$. Use the rational square roots $R_{jM}$, the matched markings and the exact eigenframe of [the original short central block](../../Astra-ShaPair-4ec5e805-20261203/results/R5-all-short-central-weights-determine-one-square.md) (issue #17, R5). The statement below is insensitive to the signs of all the roots. Suppose the original first digit vanishes, equivalently $R_M\in p^2\mathbf Z_p$. There are $A_p,B_p\in\mathbf F_p$ such that for every $1\le j\le p-1$
$$
 \left(\lambda^{-j}\frac{R_{jM}}{p^2}\right)^2
 \equiv j^2(A_p+B_pj)^2\pmod p.                                 \tag{1}
$$
In particular either every $R_{jM}$ on this interval belongs to $p^3\mathbf Z_p$, or all but at most one have valuation exactly $2$. The second possibility by itself gives no bound on ordinary $\Sha[p^\infty]$.

### The integral block through four resonances

We retain the notation of #17 R5. Thus $B_d=1/q_d$, $X_d=tU_d/B_d$, $e^M=p$, $W=X_d(ey)/e$, $c=-D_d^2\in\mathbf F_p^\times$. All bars on series over the ramified disk are taken modulo its maximal ideal. The raw-section coefficients before scaling lie in the ring of integers of a fixed unramified extension. Let $a_0=F_b(0)$, a unit, let $c_b=-D_b^2$, and use the normalization constant $C$ of the exact identity #17 R5(7). R5(1) first gives $R_{jM}\in p^2\mathbf Z_p$ for the entire interval. By R5(3),(7),
$$
 G_j=p^{j-4}\kappa^{(d)}_{jM}\ \in\mathcal O,\qquad
 g_j=\overline{G_j}=\overline{C\lambda a_0}\,
       \lambda^{-8j}c_b^j\,\overline{R_{jM}/p^2}^{\,2}.
                                                                    \tag{2}
$$
In particular $c/c_b=\lambda^{-6}$ and $g_jc^{-j}=\overline{C\lambda a_0}(\lambda^{-j}\overline{R_{jM}/p^2})^2$.

Use the same integral polynomial $Q$ in the genuine operator $\mathcal T$ as R5, killing every noncentral eigenvalue of degrees through $(p-1)M$ and having the same unit reduction $Q_0$ at every central eigenvalue in this range. Thus $F_Q=Q(\mathcal T)F_d$ is integral in the raw parameter. In raw degrees at most $4M$, its rescaling divided by $p^4$ has only the contributions
$$
 G_j Q(\eta_{jM})\, q_d(ey)W^{jM},\qquad 1\le j\le4,
$$
because $\kappa_0=0$, and $E_n=q_dX_d^n$ starts in degree $n$. Each contribution is integral as a formal series on rescaling. For degree $r>4M$ use integrality of the entire raw $F_Q$ to get $r/M-4>0$ for the scaled valuation. Set $S=1+c y^M$. The contribution of index $j$ reduces, before the degree cutoff, to $g_jQ_0 y^{jM}S^{-(jM+1)}$. In the retained interval we may replace $S^{-(jM+1)}$ by $S^{-(j+1)}$ since $S^p=1+O(y^{pM})$. Consequently the full coefficientwise reduction is
$$
 \overline{F_Q(ey)/p^4}=Q_0\sum_{\ell=1}^4 a_\ell y^{\ell M},
 \qquad
 a_\ell=\sum_{k=1}^\ell\binom{\ell}{k}(-c)^{\ell-k}g_k.          \tag{3}
$$

Multiply (3) by $B_d(ey)$ and use the integral inverse of $W$. In the residue series $T=W^M$, $S=(1-cT)^{-1}$ modulo $T^p$ and $y^M=(S-1)/c$. Thus for $j<p$ the coefficient obtained from $y^{\ell M}S$ at $T^j$ is $\binom j\ell c^{j-\ell}$, with the binomial zero for $j<\ell$. On the original eigenframe side the same coefficient of $W^{jM}$ is $Q_0 g_j$. We obtain
$$
 \frac{g_j}{c^j}=\sum_{\ell=1}^4\binom j\ell a_\ell c^{-\ell}.   \tag{4}
$$
This is an identity of the actual central coefficients for each $j$ of the interval.

### Recovering a genuine square polynomial

Dividing the right side of (4) by the unit $\overline{C\lambda a_0}$ gives a polynomial $P\in k[J]$ of degree at most four with $P(0)=0$, where $k$ is the residue field of the markings. By (2) its values at $0,1,\ldots,p-1$ belong to $\mathbf F_p$ and are squares. Interpolation at five distinct rational residues (for $p>5$) therefore gives $P\in\mathbf F_p[J]$.

If $P=0$, take $A_p=B_p=0$. Otherwise decompose $P=aV^2H$ with $a\in\mathbf F_p^\times$ and $H$ monic squarefree. If $H$ has positive degree $h$, the quadratic character sum of $P$ differs from that of $aH$ by at most $\deg V\le2$. The latter sum has absolute value at most $(h-1)\sqrt p$ by the classical Weil bound for a squarefree polynomial and a nontrivial quadratic character, also valid for $h=1$ by translation. Here $h\le4$; in degrees three and four the same estimate follows from the elliptic Hasse bound, counting the points at infinity. Since every value of $P$ is zero or a square, its character sum is at least $p-4$. These bounds contradict one another for $p\ge37$. Hence $H=1$. A nonzero value of $P$ exists since $p>4$, so $a$ is a square in $\mathbf F_p$. Now $P(0)=0$ forces its degree-at-most-two square root to be divisible by $J$. Thus $P=J^2(A_p+B_pJ)^2$, including linear or constant cofactors and the identically zero case. Substitution into (2),(4) proves (1) and the valuation alternative.
