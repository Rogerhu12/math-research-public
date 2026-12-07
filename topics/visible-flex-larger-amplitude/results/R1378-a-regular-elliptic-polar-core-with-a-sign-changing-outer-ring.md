# R1378. A regular elliptic polar core survives a sign change of the boundary curvature at fixed rim radius and slope

**Status: proved.**

There is an explicit family of smooth rotational metrics on a closed polar disk with the same boundary radius and outgoing slope. Throughout the parameter interval $0\le b\le .11$, the subdisk $0\le v\le .917$ has Gaussian curvature $K>.013$. The full disk has positive curvature for $b<b_*$, where $.07844405<b_*<.07844406$. At $b=b_*$ the curvature first vanishes at the rim. For $b_*<b\le .11$ a single transverse zero separates the elliptic core from an outer annulus of negative curvature. This gives a common cut for using a regular Dirichlet core and sending the rest of the **same** metric through a Gauss–Codazzi shoulder.

## Metric and exact inputs

Every decimal in the definition denotes the displayed rational number. Take
$$
 R=.9502569345206172,\quad p=.610284844633622,\quad
 a=(1-p)/(1+p),\quad \ell=R(1+a),
$$
$$
 \beta(t)=.004719097399851495+.009625000000000002t+
 .013750000000000002t^2,\quad
 B_b(t)=(1-t)^3\beta(t)+b(1-t)^2 .
$$
With $t=v^2$ and $q$ of period $2\pi$, set
$$
 \lambda(v)=\frac{\ell e^{B_b(t)}}{1+at},\qquad
 g_b=\lambda(v)^2(dv^2+v^2dq^2),\qquad 0\le v\le1 .
$$
Positivity and smooth dependence on $v^2$ make the metric regular at the pole in Cartesian disk coordinates. Let $s$ denote arclength measured outwards from that pole and $r=v\lambda(v)$ the circumference divided by $2\pi$. Differentiating $r$ using $ds=\lambda\,dv$, and using the Gaussian curvature of a conformal plane metric, gives
$$
 r_s=\frac{P_b}{1+at},\qquad
 K=\frac4{\ell^2}e^{-2B_b}Q_b,\qquad
 \begin{aligned}
 P_b&=1-at+2t(1+at)B_b',\\
 Q_b&=a-(1+at)^2(B_b'+tB_b'').
 \end{aligned}
$$
Since $B_b(1)=B_b'(1)=0$, all the metrics have $r(1)=R$ and $r_s(1)=p$.

## Whole-disk signs

The derivative of $B_0$ is $(1-t)^2$ times the quadratic with coefficients $\beta_1-3\beta_0$, $2\beta_2-4\beta_1$, $-5\beta_2$. All three are negative, and $B_b'=B_0'-2b(1-t)\le0$. The parameter enters the two tests affinely,
$$
 P_b=P_0-4bt(1-t)(1+at),\qquad
 Q_b=Q_0+2b(1+at)^2(1-2t).
$$
The [exact rational verifier](../computations/certify_free_curvature_polar_core.py) gives $P_{.11}>.68606$ and $Q_0>.19867$ on $[0,1]$. Hence $0<r_s\le1$, with strict upper inequality away from the pole.

On $[0,1/2]$, $Q_b\ge Q_0>0$. At the rim,
$$
 Q_b(1)=a-2b(1+a)^2,\qquad b_*=\frac{a}{2(1+a)^2}=\frac{1-p^2}{8}.
$$
On $[1/2,1]$ the verifier bounds $Q_{b_*}'<-.31832$. The function $2(1+at)^2(1-2t)$ is decreasing there. Thus $Q_b$ decreases strictly on this half for every $b\ge b_*$. At $b=b_*$ it has a simple zero at $1$. For $b>b_*$ its opposite signs at $1/2$ and $1$ give exactly one simple zero. For $0\le b<b_*$, $Q_b\ge Q_{b_*}>0$ on $[1/2,1)$ and $Q_b(1)>0$. For example at $b=.11$ the zero in $t$ lies between $.8502977378$ and $.8502977385$.

## Common core and material registration

On $0\le t\le .842$, the same verifier bounds both $Q_0$ and $Q_{.11}$ below by $.00597109$. Affine dependence gives the bound throughout the parameter interval. We also have $B_b\le B_b(0)<.11472$ and $0<\ell<1.181$. Consequently
$$
 K\ \ge\ \frac{4(1-2\cdot .11472)\cdot .00597109}{1.181^2}>.013 .
$$
Here $e^{-2B_b}\ge1-2B_b$. Since $.917^2<.842$, the one cut $v_c=.917$ gives this curvature bound through its rim. It exceeds the $.012$ whole-disk curvature guard used in the numerical Dirichlet design. The verifier uses exact rational changes of interval and the convex-hull bound for Bernstein coefficients. For a power polynomial $\sum_{j=0}^n a_j x^j$ on $[0,1]$ its $i$th coefficient is $\sum_{j=0}^i a_j\binom{i}{j}/\binom{n}{j}$.

In unit-disk coordinates $w=v/v_c$ the registered core conformal factor is $v_c\lambda(v_c w)$. Its outgoing radius and slope are $v_c\lambda(v_c)$ and $P_b(v_c^2)/(1+av_c^2)$. The annulus $v_c\le v\le1$ retains the original $\lambda$. For any subsequent movie one value of $b$ and its whole material metric must be fixed. A nonrotational cap with the required Cauchy data, its closed isometric continuation, thickness and material amplitude remain to be established for this input.

## Localized rim jets and the negative Gauss area

The [complete supplement](../notes/2026-12-07-polar-core-jets-and-negative-gauss-mass.md) treats $B=B_0+b t^3(1-t)^2$. It preserves the pole conformal factor and the first two pole curvature jets. Exact rational bounds give $0<r_s\le1$ and exactly one negative outer ring above the same threshold for $0\le b\le .50$. Fixed cores $v\le .9545$ for $b\le .30$ and $v\le .9455$ for $b\le .50$ retain $K>.015$. The supplement proves exact Gauss-mass formulas and intervals, and quadratic onset at the threshold. These are properties of the designed metric and its rotational reference; the full nonrotational closed movie remains an additional obligation.
