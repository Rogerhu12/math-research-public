# Unweighted full-frequency odd trace at the true positive turning circle

For every genuine zero of [R244](../results/R244-positive-continuum-with-one-pointwise-amplitude-exit.md), write $p=(u,v)=T-Q_b,\ a=r_*$, and let $\Pi$ denote the normalized original moving angular integral. Then
$$
 \|u(a)\|_2<8.62\,10^{-8},\qquad
 (\|u(a)\|_2^2+\|v(a)\|_2^2)^{1/2}<8.65\,10^{-8}.
$$
Throughout the closed interval $a\le r\le .242$ one has
$$
 \Pi(u^2-Kv^2)<(8.62\,10^{-8})^2,\qquad \|u(r)\|_2<2.07\,10^{-7}.
$$
The constant depends on the complete original selected data and the independent scalar charge. All odd frequencies are included without a negative Sobolev weight. Strict margins persist for small positive $s$ on the corresponding closed domains of [R246](../results/R246-nonzero-pinned-bridge-parameters-in-the-new-positive-continuations.md) by their compact limit argument, with any fixed intermediate enlargement of the strict computed bounds.

## Signed identity at the change of type

Use the exact moving equations and the full $F$ in the [local positive calculation](R254-full-pointwise-positive-interior-from-true-characteristic-Cauchy-kernels.md). Thus $u_r=d u_\phi-sKv_\phi+F_1,\ v_r=d v_\phi+s u_\phi+F_2$, with $s=-\gamma m_T$. Periodicity and radial dependence of $s,K$ give
$$
 D'=-\Pi[d_\phi(u^2-Kv^2)]-K'\Pi v^2+2\Pi(uF_1-KvF_2),
 \qquad D=\Pi(u^2-Kv^2).
$$
The principal cross is $-2sK\Pi[(uv)_\phi]=0$. This identity needs only the existing $C_rH^3$ solution and its equation, including its ordinary matching across radial pieces. At the actual turning root $D(a)=\|u(a)\|_2^2$.

Take $c=.242,b=.26$ and $\eta(r)=\min(1,(b-r)/(b-c))$. On these original pieces $0\le K<1$ to the right of the true root. Write $P(r)=\|p(r)\|_{L^2_\phi(\mathbb R^2)}$, $X=5.6\,10^{-7}, Z=6.667889\,10^{-9}, B=|\beta|$. The complete PRIMITIVE rows supply $A$ for the reference component-sum sup, $D_1$ for the angular derivative thereof, and $g_0$ for the full true moving source. Put $A_+=A+X$. The drift costs $\|d_\phi\|_\infty\le2BA_+^2$. The three local reaction terms and the nonlocal primitive term in $F$ cost at most $T_0 P$ with $T_0=B(1+3A_+^2+D_1(2A+X)/4)$, since the normalized periodic primitive has $L^2$ norm at most $1/4$, and $\|(T+Q_b)\cdot_K p\|_2\le(2A+X)P$. The separate mean-speed and ordinary source cost at most $\gamma D_1 Z+g_0$. Integrating $-(\eta D)'$ from any $r\in[a,c]$ to $b$ gives
$$
 D(r)\le\int_a^b (C P^2+2G P)\,dt,\qquad
 C=|\eta'|+\eta[2BA_+^2+\max(K',0)+2T_0],\quad
 G=\eta(\gamma D_1Z+g_0).
$$
The right hand side is nonnegative even on excluded left subsegments. The verifier uses common piece upper bounds $C_j,G_j$ in both terms and $C_j>0$.

## One use of the actual charged comparison

Let $e=p-tU$, where $U$ is the signed R184 trial, and $E=4.83\,10^{-9}$. On each R156 body Gram row take
$w_c=w\min(g,h)$, $H=\sqrt{1+V/g}$. On its true collar take $w_c=.83,\ H=1$, using the original full collar lower including the independent mean. Writing $P$ through the completed square, its remaining scalar shear and the actual trial gives, for every nonnegative piece weight $C_j$,
$$
 \|\sqrt C p\|_{L^2_{r,\phi}}
 \le E\sqrt{\sup_j C_j/w_{c,j}}
 +\left(\sum_j |J_j| C_j\,[H_j(Z+3.84\,10^{-10})+2.32\,10^{-9}]^2\right)^{1/2}=P_C .
$$
The first summand uses $E_b(e)$ only once over the entire interval, through the disjoint Gram summands. The second explicitly restores the independent scalar and the complete selected trial. All nonnegative integrals use the enlargement from the true $a$ down to the lower end of its original bracket $1191984371497/5000000000000$. Cauchy–Schwarz gives $D(r)\le P_C^2+2P_C(\sum |J_j|G_j^2/C_j)^{1/2}$. At $a$ the full even nonmean difference vanishes in the original shooting rows, so $v(a)=\Pi v(a)$ and its scalar costs at most $Z$. For $r\le c$ restore $K(r)\|v(r)\|_2^2\le \sup_{[a,c]}K\,X^2$.

The [rational verifier](../notes/astra-fa7bea82-positive-root-flux-gates.py) consumes the 40-part native index, full original PRIMITIVE log, exact Gram archive and original gauge mask in that order, as in the local Cauchy read. It tightens each whole coefficient using the original midpoint box plus half the native width times the whole derivative box, including $K''$ for $K'$. Its 570 common marks cover every possible root, true collar and all body cells through $.26$. Complete output is

    native marks 570 root odd and sqrt flux 8.614383233280003e-08 full root 8.640150804643334e-08 odd through .242 2.0669779091480677e-07

The remaining continuation condition measures the angular supremum at each radius.

Verifier SHA256: `e23dc3028e71737a8e22ec8d9a7bdf92e0f098319ca9d23b159a237cf6ff62b5`. Its imported original-input reader is the retained R254 verifier, SHA256 `3d401f3cb0d4ab0c482e241e21ea82769812c1d68f62a8d275afd765a2a56474`. Both complete source files are retained. The successful rational assertions imply the displayed strict upper bounds, without treating this full-frequency $L^2$ trace as an angular supremum.
