# R2529. Pure angular bounds suffice for the all-time material-speed repair, with explicit radial and two-jet costs

**Proved.** Use the scalar graph $h=U(y,h_q)$ of R2525, where $y=(q,x,\dots)$, on a compact family of circles. The coefficients may vary substantially in the other variables. Only their pure angular derivatives need a small upper bound. The following test applies to the two true position charts of R2521 as well as to a single shoulder.

Write $P,M>0$, $A=\|U_{qp}\|$, $B=\|U_{pp}\|$, $C=\|U_{qq}\|$, $\gamma=A+BM$, taking suprema on $|p|\le P$. It suffices that
$$
 \|U_q\|<P,\qquad C+2AM+BM^2<M,\qquad 4\gamma<1 .
$$
The discriminant and branch hypotheses are those of R2525. The remaining indicated derivatives of the coefficients need to exist and be bounded, with no smallness constraint. These inequalities may use different constants on a finite covering by closed parameter intervals, provided they cover the full circle at each parameter. The limit starts from the same zero graph on overlaps.

**Parameter costs.** Along the characteristics of R2525 the pure angular bound yields $|p|\le P,\ |p_q|\le M$. For a parameter $x$, set
$$
 L_x=\frac{\|U_{qx}\|+\|U_{px}\|M}{1-\gamma},\quad L_q=M,\quad
 J_i=\|U_{pi}\|+B L_i .
$$
Then $\|p_x\|\le L_x$. The differentiated equation has source $U_{qx}+U_{px}p_q$ and coefficient $U_{qp}-1+U_{pp}p_q$. For $i,j\in\{x,q\}$ and a smooth $V=V(y,p)$ define
$$
 H_{ij}(V)=\|V_{ij}\|+\|V_{ip}\|L_j+\|V_{jp}\|L_i+\|V_{pp}\|L_i L_j,
 \qquad K_{ij}=H_{ij}(U_q)+M H_{ij}(U_p).
$$
Second derivatives of $p$ are bounded by
$$
 W_{qq}=K_{qq}/(1-3\gamma),\quad
 W_{xq}=(K_{xq}+J_xW_{qq})/(1-2\gamma),\quad
 W_{xx}=(K_{xx}+2J_xW_{xq})/(1-\gamma).
$$
Indeed the equation for $p_{ij}$ has the same scalar coefficient as the first parameter equation, with two further terms
$(U_{pi}+U_{pp}p_i)p_{jq}+(U_{pj}+U_{pp}p_j)p_{iq}$. Its remaining source has magnitude at most $K_{ij}$. Integrating from zero gives these bounds successively. At third order sort the derivatives by the number of parameter indices. Each term formed by replacing a parameter index by $q$ has already been bounded. The remaining diagonal coefficient is at most $-1+4\gamma$. All lower-order sources are bounded. This proves the uniform $C^2$ compactness and parameter regularity used in R2525 with only the displayed pure angular smallness. The argument applies one-sided on native radial pieces whose two parameter derivatives agree. A passive time parameter may merely be continuous in the required coefficient norms, by uniform convergence of the finite-time flows through their spatial derivatives.

In particular
$$
 \|h_x\|\le\|U_x\|+\|U_p\|L_x,\quad
 \|h_{xx}\|\le H_{xx}(U)+\|U_p\|W_{xx},\quad
 \|h_q\|\le P,\quad\|h_{xq}\|\le L_x,\quad\|h_{qq}\|\le M.
$$
For $Z=Y+hN$ the actual first derivative defect is bounded by $|h_i|+|h|\,|N_i|$, and its second derivative defect by $|h_{ij}|+|h_i|\,|N_j|+|h_j|\,|N_i|+|h|\,|N_{ij}|$. Alternatively, the exact signed Gram change is $dY^T d(hN)+d(hN)^T dY+d(hN)^T d(hN)$. The angular component equals the chosen target.

**Evaluation on the original real rings.** In the moving Frenet frame $c=0$. Suppose $a,b,F$ are the coefficients of $h=F+ap^2+b h^2$, and let $a_i,b_i,f_i$ bound their pure derivatives of order $i=0,1,2$. Let $H=2(f_0+a_0P^2)$ and $\delta=1-2b_0 H>0$. The small branch satisfies
$$
 |U|\le H,\quad v=2a_0P/\delta,\quad
 w=(f_1+a_1P^2+b_1 H^2)/\delta .
$$
Here $v,w$ bound $|U_p|,|U_q|$. Implicit differentiation gives admissible bounds
$$
 C=(f_2+a_2P^2+b_2H^2+4b_1H w+2b_0w^2)/\delta,\quad
 A=(2a_1P+2b_1H v+2b_0wv)/\delta,\quad
 B=(2a_0+2b_0v^2)/\delta .
$$
These follow by using $1-2bU\ge\delta$ in the exact first- and second-derivative equations. For R2151's fixed shoulder, $E=|Y_q|^2-g_{0,qq}$ is a trigonometric polynomial of degree at most $114$. At fixed radius and time its first two derivatives obey $\|\partial_q^i E\|\le114^i\|E\|$ by the trigonometric Bernstein inequality. R2259 gives $\|E\|\le 7.400850\,10^{-9}\sup_q |Y_q|^2/(1-7.400850\,10^{-9})$. With $Q=Y_q,\ C_0=Q\times Q_q$, the coefficients are $a=|Q|/(2|C_0|)$, $N=(C_0/|C_0|)\times(Q/|Q|)$, $b=a|N_q|^2,\ F=aE$. A radial cutoff multiplies $F$ and leaves these pure angular estimates valid. Thus only five actual angular position derivatives are needed for the uniform circle test. The supplemental computation records the achieved margins or uncovered cells. The formulas alone do not assert a numerical pass.