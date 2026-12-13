# The exact integral Smith factors of the opposite ordinary interpolation and a fixed unit row of the genuine opposite table

Use the marked ray $\pi\equiv1\bmod2\cdot90^2$ and the first-layer quotient $B=\Psi_\pi/\Psi_{\bar\pi}$ of the [pure opposite pole theorem](2026-12-13-the-original-four-digit-layer-on-pure-opposite-division-poles-with-no-old-calibration-and-an-exact-reciprocal-identity.md). Put $m=(p-1)/6$ and $s=x^{-3}$. Let $s_i$ run over the $m$ nonzero connected six-unit orbits and $t_j$ over the $m$ opposite six-unit orbits in this same coordinate. Then
$$
 Q_c(s)=\prod_i(s-s_i),\qquad Q_e(s)=\prod_j(s-t_j),\qquad B=Q_c/Q_e.  \tag{1}
$$
For every $1\le r\le6$ the full transfer of opposite $s$-jets of length $r$ to connected $s$-jets of length $r$, with constant zero at $s=0$ and with the connected derivative of order $k$ scaled by $\delta^k$, has Smith factors
$$
                        \delta,\delta^2,\ldots,\delta^{rm}             \tag{2}
$$
up to units. Here $\delta=s_1$ has valuation $1/m$ at the study prime. This transfer applies in particular to the actual row $G$ on both sides. Some highest factors disappear on a fixed smaller space forced by the original old zeros. A unit linear functional of the unmodified opposite value table is given explicitly below.

## The two integral coordinate changes

The divisors in (1) agree on the six-unit quotient. The multiplicative constant is one because $s=\infty$ is represented by $U=(0,15)$ and $B(U)=1$ by the exact old phase. Work over the local integer ring containing both node sets. The $t_j$ have distinct nonzero finite reductions: the opposite subgroup is étale, the quotient map by the six units identifies precisely each six-unit orbit, and no nonzero point here belongs to the fixed two- or three-division subgroups. At the connected nodes $v_p(s_i)=1/m$, since $s=t^6+O(t^{12})$ in $t=-x/y$. For a fixed generator of the connected group, $t([a]S)/t(S)$ reduces to $a\bmod p$; hence the $s_i/\delta$ have distinct nonzero reductions, the sixth powers in $\mathbf F_p^\times$.

For a polynomial $P$ of degree at most $rm$ with $P(0)=0$, form the pair
$$
              H=P/Q_e^r,\qquad H^*=-P/Q_c^r=-H/B^r .
$$
The input data are the $r$ Hasse derivatives (Taylor coefficients) of $H^*$ at the $t_j$. The output data are the first $r$ Hasse derivatives of $H$ at the $s_i$, multiplied in order $k$ by $\delta^k$. Both are square systems of size $rm$. At the $t_j$, multiplication by $-s/Q_c^r$ is an integral unit in every truncated local ring. Evaluation of the coefficients of $P/s$, of degree $<rm$, at the opposite fat points is an integral isomorphism by the Chinese remainder theorem, since the nodes remain distinct on reduction.

At the connected nodes write $s=\delta y$. The output jets are the ordinary Hasse jets in $y$ of $P(\delta y)/Q_e(\delta y)^r$. The denominator is an integral unit at every reduced node $y_i=s_i/\delta$, and the $y_i$ are again distinct on reduction. Evaluation of polynomials in $y$ with powers $1,\ldots,rm$ is an integral isomorphism on these fat nodes: multiplication by $y$ is a unit and degrees $0,\ldots,rm-1$ give the Chinese remainder isomorphism. The coefficient of $s^k$ in $P$ acquires exactly the factor $\delta^k$. This proves (2). For the actual row take $P=Q_e^r G(1-B^r)$; (1) and the pure opposite pole theorem show this is a polynomial of the indicated degree with zero constant. Now $H^*=G(1-B^{-r})$, so the input and output are the actual jets of $G$ at their respective sets of nonzero nodes.

## Highest factors removed by the old points

At $s=\infty$, $G$ vanishes because $G(U)=0$, and $1-B^r$ vanishes as well. Thus $\deg P\le rm-2$. Let $\mathcal U$ be the set of distinct finite $s$-coordinates of nonzero nonprimitive points of $E[90]$, omitting the points over infinity. This set excludes all genuine old pole orbits. Put $s_2=-1/225$, the common image of the nonzero two-torsion, and
$$
                      D_0(s)=(s-s_2)\prod_{w\in\mathcal U}(s-w).
$$
The function $1-B^r$ vanishes at all these nodes, and $G$ vanishes at the two-torsion. Hence $P$ is divisible by $sD_0(s)$. These statements hold on the quotient itself because all three rational functions $G,B,P$ are invariant. At both sets of study nodes $D_0$ is an integral unit, including after reduction for sufficiently large $p$. Set $k_0=rm-2-\deg D_0$. On the smaller polynomial space with these divisibilities and degree bound, the nonzero Smith factors are $\delta,\ldots,\delta^{k_0}$, for large $p$. Indeed write $P=sD_0 A$ with $\deg A<k_0$. The two fixed unit multipliers disappear from the jet lattices, and the rectangular evaluation of the first $k_0$ powers is saturated by injectivity on the residue-field polynomials. These are necessary linear constraints on the true row; the calculation does not assert its coordinates span this whole smaller space.

## The exact unit reading

For $r=1$ put $d_j=-Q_c(t_j)/Q'_e(t_j)$. All $d_j$ are study-prime units. Partial fractions with $H(0)=0$ give, for every input vector $v_j=H^*(t_j)$,
$$
                 H(s)=\sum_j d_j v_j
                                 \left(\frac1{s-t_j}+\frac1{t_j}\right).
                                                                            \tag{3}
$$
Taking $v_j=G(t_j)$ makes this precisely $G(1-B)$. In particular $\sum d_j v_j/t_j=\sum d_j v_j=0$ by the double zero at infinity. At a primitive translation label $P_{\rm old}$ of residue $r_{P_{\rm old}}$ at $-P_{\rm old}$, evaluation of (3) at $s(P_{\rm old})$ is $(\pi-\bar\pi)r_{P_{\rm old}}E_1^*(P_{\rm old})$. These evaluations have only unit interpolation denominators. Multiplying each by $x(P_{\rm old})^3$ and summing the full old row gives
$$
                    (\pi-\bar\pi)\sum_{P_{\rm old}}
                      r_{P_{\rm old}}x(P_{\rm old})^3 E_1^*(P_{\rm old}).
$$
The sum is a fixed nonzero algebraic number by the [nearest old orbit estimate](2026-12-13-a-rational-two-term-dilation-of-the-original-source-has-a-unit-normal-derivative-with-the-same-old-poles-at-almost-every-ordinary-prime.md), and $\pi-\bar\pi$ is a marked unit. This is a unit row on the genuine opposite data at every sufficiently large prime on this ray. It is distinct from the angular reading whose depth controls the original usual primary.
