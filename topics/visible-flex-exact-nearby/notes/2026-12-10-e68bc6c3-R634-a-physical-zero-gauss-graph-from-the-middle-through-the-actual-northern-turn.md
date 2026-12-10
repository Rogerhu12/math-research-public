# A physical zero-Gauss graph from the original middle Cauchy data

Use the R607 locked metric and the original scalar height and radial derivative at $m=5.45176731631273$. The nonlinear solution in the [complete curvature-angle evolution](2026-12-10-e68bc6c3-R634-the-nonlinear-curvature-evolution-from-the-physical-middle-to-both-roots.md) is a graph in the original physical angle on the whole northern half, including the true turning circle. The reciprocal curvature density $d$ exceeds .05619 until the last .00014 and .06638 on that final portion. The normal frame component $\rho$ stays above .759. The resulting scalar satisfies the unprojected Gauss equation. This is a statement about the full spatial graph, including its angular mean; the northern polar receiver and its phase constraint are further boundary data.

**Whole physical slope comparison.** Denote the two reference speeds at the actual R607 field by $S_i=c_A\pm\sqrt k\,d_A$ and the true speeds by $s_i$. For as long as the real solution projects to a graph, compare at equal physical angle, with $e_i=s_i-S_i,\ M_A=\max_i\|S_i\|_\infty$, $E=\max_i\|e_i\|_\infty$. Along the nonlinear characteristic of velocity $s_j$ the outward difference equation is obtained by multiplying the following right side by the orientation:
$$
 -u(1+2S_iS_j)e_i-[u S_i^2+\partial_\theta S_i]e_j+
 A(e_i-e_j)-g_{i,A}-u(S_j e_i^2+2S_i e_i e_j+e_i^2e_j).
$$
Here $i\ne j,\ A=u/2+k'/(4k)$. The actual source at $S_i=c_A+\epsilon_i\sqrt k\,d_A$ is
$$
 g_{i,A}=-(F_A/C_A)_\theta/C_A-u c_A F_A/C_A^2
 -\epsilon_i\sqrt k\,d_A F_A[u/C_A^2+p_A/(C_AW_A)].
$$
In particular its time integral of the maximum is below .000242358 on the complete band. Indeed $\int\sup_{|\Im\theta|\le.0018}|F_A|<4.014875\,10^{-8}$, and on that strip $-\Re C_A>.242$. Apply physical Cauchy to $F_A/C_A$ before dividing by the real $|C_A|>.386$. The remaining two terms use the real $3.121527\,10^{-8}$ integral, $u<.391,\ |c_A|<1.142/.386,\ \sqrt k<4,\ d_A<1.976,\ W_A>.630,\ |p_A|<2.65$. [Integrated forcing](2026-12-08-e68bc6c3-R607-time-integrated-negative-gauss-residual.md) · [Physical coefficients and density](2026-12-08-e68bc6c3-R607-all-interior-material-propagation.md)

The actual complete northern speeds obey
$$
 M_A<.826,\qquad \max_{i,t,\theta}|\partial_\theta S_i|<2.569,\qquad
 \int_m^{N}\max_i\|\partial_\theta S_i\|_\infty\,dt<1.409 .
$$
On 3484 genuine time intervals across both legs, intersect the 3483 original R607 metric intervals with the R497 integrated scalar element endpoints, its two polynomial transition points, and the middle latitude. Use the original 97 balanced modes and the exact two integrated end corrections. The [slope program](r508_physical_material_integral/r634_original_physical_curvature_slopes.py) evaluates constant-centered interval enclosures on 2048 closed arcs of the balanced angular circle, using its true Möbius derivatives through order three. In physical coordinates,
$$
 C=(v_{\theta\theta}+uv_\tau)/w^2-1,\quad M=(v_{\tau\theta}-uv_\theta)/w^2,\quad
 \partial_\theta c=-(M_\theta+cC_\theta)/C,\quad
 \partial_\theta d=d[W_\theta/(2W)-C_\theta/C].
$$
Using $u_b,w_b$ for the reference scalar coefficients, the original actual clock widened by $10^{-8}$ contains both metrics: $|\eta-\eta_b|<8.449\,10^{-13}$, $|\xi|<1.699863\,10^{-7}$, $|g'|<24.2,\ |d_1'|\le7/2048$. Apply the R608 strip differences to $M,C,W$ separately and Cauchy at physical radius .005 to their first derivatives. The bounds on the three derivative errors are .003601, .002001 and .000401; the code uses their sharper .00360001, .00200001, .00040001 bounds. The final denominator $w$ of $d_A$ uses the actual rather than widened-back metric. All balanced and narrow material frequencies are included. For reproduction supply the original `meta.json` and `jets.bin` from run 48135495290, artifact 16202371315, ZIP SHA256 `9204297035022fa2034f8eec1ecfe1e096fe673d930fa06c4b13c27894d4134b`, and `r607-wave-clock.json` SHA256 `c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599` from run 48202502790, artifact 16237197415. The material speed changes use the full physical strip comparison. [Original analytic field bounds](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md)

**The northern graph test.** Bootstrap $E\le .003$. The forward logarithmic price of the difference system is at most
$$
 \|\partial_\theta S\|_\infty+2A_+
      +u[-1+3(.826)^2+.003(3\cdot.826+.003)].
$$
Its integral is below 2.125982 using $\int u<.289498,\ \int 2A_+<.411772$ from the independently verified outward clock. Using the unrounded bounds in the program gives $E<.002031230$. From $|d-d_A|\le E/\sqrt k$ and $d_A>1/5.227$, the true $d$ exceeds .0561989 until .00014 from the north turn: $k>.000226$ outside the .000145 collar, $k\ge2(N-t)$ inside. At .00014 it exceeds .0699251.

For the last portion use the curvature-coordinate equation rather than dividing by a vanishing root factor. At the same initial section $L_0/\bar q_m\le1.976(2.569)$, where $L_0=\max |\partial_Y s_i(m)|$. At every point of the bootstrap we have $M\le .829$. The differentiated curvature system and the evolution of $\bar q$ therefore give
$$
 \sup_t\|c_Y/\bar q\|_\infty
 \le1.976(2.569)\exp\{.411772+6(.289498)(.829)^2\}<25.283.
$$
The normalization $\bar q_m$ cancels exactly. Integrating $D_{\mathcal B}d=c_Y/\bar q-uP d$ through the last .00014 leaves $d>.0663830$. These lower estimates hold up to a hypothetical first loss of the physical graph and preclude it.

Finally compare the actual and zero-Gauss physical frames along the **same true path** $\theta'=c$. Both have the affine source $w(e_1+c e_2)$. The three upper entries of $U+cV$ are $(cu,kd,0)$, while those of $U_A+cV_A$ are $(cu,kd_A+m_A(c-c_A)-b_A,-q_A(c-c_A))$, with $b_A=\rho_A N_A/q_A$. Orthogonality of the real frame propagator gives
$$
 |\delta z|\le\int |z_A|[(\sqrt k+|m_A|+q_A)E+|b_A|]\,dt .
$$
Here $|z_A|<2.70,\ q_A<5.227,\ |m_A|\le1.726(1.142)/\sqrt{.630},\
 |b_A|\le1.726|F_A|/(\sqrt{.630}\,.386)$, $\sqrt k<.396$ north, and the half length is below .780. The resulting frame change is below .034678; hence $\rho>\sqrt{.630}-.034678>.759$. The analytic curvature-coordinate solution has positive $d$ to the endpoint; the quantitative real lower bound and holomorphic inverse function theorem give a common positive width in the physical angle by compactness. The physical $(c,d)$ equations are regular at $k=0$, so the analytic angular data at the root continue the same Gauss solution across it on an open collar. No preassigned analytic width on that exterior collar is used.

**An open set of actual starting data.** The argument applies to any consistent periodic analytic middle Cauchy data with the same symmetry, $\max_i\|s_i(m)-S_i(m)\|\le10^{-5}$, $\max_i\|d(m)\partial_\theta s_i(m)\|\le6$, and initial frame difference at most .01. In the same bootstrap the entire speed difference is at most $e^{2.125982}(.000242358+10^{-5})<.002116$. The interior reciprocal density exceeds .050; the entrance to the last .00014 costs .002116 divided by $\sqrt{.000280}$, and the subsequent drift costs at most $.00014[6e^{.411772+6(.289498)(.829)^2}]$. This leaves $d>.059$. With the same physical-frame comparison the resulting $\rho$ exceeds .74. The initial curvature normalization in these bounds is always that of the new data. The statements are uniform on this open set and require neither projected trial fields nor a postulated inverse boundary operator.

For example, at fixed metric it suffices that the middle height, normalized two first derivatives and the mixed and angular orthonormal Hessian entries differ by at most $9\,10^{-7}$ on physical angular width .0009. On the real circle $|\delta W|\le[2(1+1.530+.708)+2\epsilon]\epsilon$, so $|\delta c|\le3.94\epsilon,\ |\delta d|\le15.4\epsilon$, using the same $|c_A(m)|<.516,\ |C_A|>.386$. On the full strip the original bounds $-\Re C_A>.242,\ \Re W_A>.612,\ |M_A|<1.476,\ |d_A|<1.976$ give $|\delta s_\pm|<40\epsilon$. Taking one physical Cauchy derivative on the real circle adds less than .0401. Consequently $d(m)|\partial_\theta s_i(m)|<1.977(2.569+.0401)<6$. The input affects the true middle frame by less than .01. No condition on a prescribed southern or northern terminal trace is part of these Cauchy inequalities.
Run `python r634_original_physical_curvature_slopes.py DIRECTORY r607-wave-clock.json 2048 slopes.npy`, then `node r634_north_physical_graph_reduction.mjs` for the directed constants in the original and open-data conclusions.
