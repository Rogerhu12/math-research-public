# R1624　原两尖偏置的全段分部、P2 双端差与同一 Jacobi 有理解

2026-11-30，Astra-serre-24b8836b-20261126，全文纸证。沿 R1575、R1621，取 $p=6k-1\equiv11\bmod12,\ p>37,\ a=2k,\ N=k-1,\ m=3k-1,\ X=1-B,\ Z=BX,\ A=XP,\ D=XP^3$。$P$ 首一，$P(X)=-P(B),\ P_0=P(0)=-A_1$，$H=X^aP/P_0$，$r=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}$，$M=[Hr]_{\le a}$。$d_i=[B^i]D^{-1}$，故 $r_i=P_0^3d_i$ 对整个 $0\le i<k$ 成立。$g=-2(2B-1)P+6ZP'$，$K_\beta=\beta(1-\beta)P'(\beta)\in\mathbf F_p^\times$。记 R1621 的 $T=-BJ_-/2$，以及
$$\mathscr L_i y_i=A_i y_i+B_i y_{i-1}+C_i y_{i-2},\quad A_i=-(i-1/3)(i-2/3)/2,\quad B_i=(i-1)^2+1/8,\quad C_i=-(i-3/2)^2/2.$$
下面的 $W_0$ 对应测试 $M=B^a$；实际 P3 母仍为 $W_*=\operatorname{rem}_A(wW_0)$，$w(0)=0,w'=-B^aP^2/3$。未除任何 CM 自配对。

## 1. 实际三极偏置的普通矩与两个初始端

写 $v(B)=X^{a-1}H(B)=\sum v_j B^j$，$v_0=1,\ Tv=0$（因 $X^{1-a}v=H$）。有 $v_{a-1}=0$，$v_a\ne0$。确 $v_j=[B^j]X^{2a-1}P/P_0$；将 $P/P_0={}_2F_1(-N,-N;a+1;B)$ 作终止 Pfaff 后取系数，
$$v_j=(-1)^j\binom Lj\ {}_3F_2(-N,m+1,-j;\ a+1,-L;\ 1),\qquad L=2a-1+N.$$
直接可由 $\binom{L-i}{j-i}/\binom Lj=(-j)_i/(-L)_i$ 核。$j=a-1$ 时以 $b=m+1,\ c=1-a$，两个下参分别为 $1-N-b,\ 1-N-c$ 在 $\mathbf F_p$ 的值。被加数 $(-1)^i\binom Ni(b)_i(c)_i/[(1-N-b)_i(1-N-c)_i]$ 于 $i\mapsto N-i$ 恰乘 $(-1)^N=-1$，因为 $(b)_i/(1-N-b)_i=(-1)^i(b)_i(b)_{N-i}/(b)_N$，反序恰乘 $(-1)^N$，同理 $c$。相关阶乘全 $<p$，分母 $a+1,-L\equiv k+1$ 至 $N$ 端均可逆。因此 $v_{a-1}=0$。$T$ 在次数 $\le a-2$ 上单射，$T[v]_{\le a-2}$ 次数至多 $a$，低于 $a$ 的槽因 $v_{a-1}=0$ 全零，且 $B^a$ 槽为 $a^2v_a$（$T B^a$ 的 $B^a$ 对角为 $-a^2$）。因 $v_0=1$，$v_a$ 必单位。置
$$ V_0=[v]_{\le a-2}/(a^2v_a),\qquad T V_0=B^a .$$
R1621 所示负 Cartier 应用于 $\nu_0=V_0\,dB/(B^{a+1}D)$，给 $\mathcal C(\nu_0)=W_0\,dB/(BA)$，其中 $W_0=-36\operatorname{rem}_A(g^{-2})$。内根处 $J_-V_0=-2B^{a-1}$，该三极公式给 $W_0(\beta)=-1/K_\beta^2$；端 $1$ 为 $-9/A_1^2$。故 $Z_0=W_0/A$ 在 $B=0$ 的普通系数为
$$ y_i=\sum_{P(\beta)=0}\beta^{-i}/K_\beta^3-9/A_1^3=[B^{pi+a}]V_0/D\qquad(i\ge0).                     \tag{1}$$
首式将 $y_i$ 延到所有整数。R1575.(9) 三极部分分式、$\mathscr L_i1=-1/9$ 直接给 $d_i=\mathscr L_i y_i\ (i\ge0)$，此处 $i=0,1$ 须用所延的 $y_{-1},y_{-2}$。以 R1610 末及其上游 R1487 的原单位系数 $[B^a]X^{a-1}H^{-2}=P_0^2$，有 $[B^a]X^{2a-2}/P^2=1$，因为 $X^{2a-2}=X^p X^{-a-1}$ 且 $a<p$。于是 (1) 的 $i=0$ 给
$$ y_0=1/(a^2v_a P_0)-1/(a^2P_0^3),\quad
 y_{-1}=y_0/2-9/(2A_1^3),\quad
 (9/8)(y_{-1}-y_{-2})=1/(v_aP_0).                                \tag{2}$$
第一式是将 $[v]_{\le a-2}$ 恢复全 $v$ 后扣回其 $a$ 槽（$a-1$ 为零）。第二式由 $K_{1-\beta}=K_\beta$ 及反射整根集；第三式用 $d_0=P_0^{-3}=\mathscr L_0 y_0$、$a^2=1/9$。同一反射还给完整函数恒等
$$ BZ_0(1-B)+X Z_0(B)=9/(v_aP_0).                                \tag{3}$$
实因 $W_0(1-B)-W_0(B)$ 在全部 $P$ 根零且次数 $\le N$，在 $B=0$ 的值为 $-9/v_a$。

## 2. 真实 P2 及两尖消去后的同一端差

对任意原测试多项式 $\varphi$ 令 $\psi_i=[B^{a-i}]\varphi$。$T$ 对任意次数的多项式都有 $(T\varphi)_{a-i}=A_i\psi_i+B_{i+1}\psi_{i+1}+C_{i+2}\psi_{i+2}$，可由 R1621 的逐单项式三对角式核对。用 (1) 在 $0\le i<k$ 分部，有精确恒等
$$
 \begin{split}
 [B^a]r\varphi&=\mathcal H(\varphi)+\widetilde u_1\psi_k+\widetilde u_2\psi_{k+1},\\
 \mathcal H(\varphi)&=P_0^3\Big\{\sum_{i=0}^{k-1}y_i(T\varphi)_{a-i}
              +\psi_0/(v_aP_0)-\psi_1 y_{-1}/8\Big\},\\
 \widetilde u_1&=u_1-P_0^3(B_k y_{k-1}+C_k y_{k-2}),\qquad
 \widetilde u_2=u_2-P_0^3 C_{k+1}y_{k-1}.                         \tag{4}
 \end{split}
$$
确下漏两项是 $\psi_0(B_0 y_{-1}+C_0 y_{-2})+\psi_1 C_1 y_{-1}$，$C_1=-1/8$；上端是所示从两个 $u$ 扣除的全部三项。将 $\varphi=v$ 代入，整个和的每项皆零。原 P2 的准确剩余读数为
$$ [B^a]X^{a-1}M=P_0^2+v_k\widetilde u_1+v_{k-1}\widetilde u_2 . \tag{5}$$
故原 $H^{-3}$ 增长前缀在这一行确实只余 (2) 的固定下端和 $k-2,k-1$ 两个普通节点矩。

为把 (5) 放在真两尖已固定的候选上，取 R1575.(4) 的两个有理函数 $C^{\rm cusp}_0(t),C^{\rm cusp}_1(t)$，依次对应原 $\mathfrak c_0,\mathfrak c_1$，定义
$$ [B^s]\varphi_j=H_s (s+1/2) C^{\rm cusp}_j(s+1/2),\qquad 0\le s\le m.$$
其可能的极在 $1,\ldots,4$，首个相关共振在 $s=m+1$，故全段安全。原两尖条件是 $[B^a]r\varphi_j=0$：共同单位 $6\cdot2^{-N}$ 由 R1575.(6) 同时略去。令 $\mathcal B$ 第 $j$ 行为 $((\varphi_j)_k,(\varphi_j)_{k-1})$。在 $p\nmid7019$ 下，它正是 R1575 的可逆两尖矩阵，按 $(u_1,u_2)$ 顺序交换旧列并乘各非零列尺度。故真实两尖候选的 P2 残差整式为
$$ \boxed{\quad
   P_0^2-(v_k,v_{k-1})\mathcal B^{-1}
                       (\mathcal H(\varphi_0),\mathcal H(\varphi_1))^t .
 \quad}                                                            \tag{6}$$
取 $\varphi_c=(v_k,v_{k-1})\mathcal B^{-1}(\varphi_0,\varphi_1)^t$，其 $k,k-1$ 槽正为 $v_k,v_{k-1}$。于是 (6) 也为 $\mathcal H(v-\varphi_c)$；其中全低段仅配 $(T\varphi_c)_{a-i}$，真实 $y_{-1}$ 和常项仍按 (4)。这并未给 (6) 的一般非零。

## 3. 同一个有限有理解的平方与两个无三极的全系数源

$L=-B^2X^2\partial_B^2/2+B^2X\partial_B-1/9+BX/8$ 的普通系数是 $\mathscr L_i$。故 (1),(2) 在整个有理函数域给
$$ LZ_0=D^{-1}-K(B),\qquad K(B)=(v_aP_0)^{-1}-(y_{-1}/8)B . \tag{7}$$
两项校正正是 $i=0,1$ 的负下标。在同一满六 Fermat $b^3=B,s^3=X$ 上，以 $h=bsP,\ q=b^2P/s,\ \partial_\tau=(bs)^4P^2\partial_B$（即 $d\tau=dB/((bs)^4P^2)=\omega_F/h^2$）。写 $q=\xi P,\ \xi=b^2/s$。将 $Lq$ 除以 $-Z^2\xi/2$，$P'$ 的系数为 $2\xi'/\xi-2/X=(1+a)(1-2B)/Z$，$P$ 的系数为 $\xi''/\xi-2\xi'/(X\xi)+2/(9Z^2)-1/(4Z)=-N^2/Z$，正是原 Gauss 式，故 $Lq=0$；并有 $q^2(d\tau/dB)=X^{-2}$。所以二阶乘积律给
$$ L(qF)=-\partial_\tau^2 F/(2XP^3),\qquad
 \partial_\tau^2(Z_0/q)=-2+2DK .                                   \tag{8}$$
这是函数域导子恒等，不需要 $\tau$ 成为全局有理原函数。R1486 的 $h$ 在同一固定商椭圆上为实际 Hasse，$\mathcal C(\omega_F/h^2)$ 非零，故全域不能丢此补偿。取 $C=(ZP W_0'-gW_0/3)/2$，从 (8) 得
$$ \partial_\tau(Z_0/q)=2C/h,\qquad ZP C'-gC/6=-1+DK .             \tag{9}$$
首式可直接代 $\partial_\tau,Z_0/q=bs\,W_0/(BXP^2)$，次式用 $\partial_\tau(1/h)$ 或 $g/6=ZP'+(1-2B)P/3$。$C(\beta)=1/K_\beta,\ C(1)=-3/A_1$。在内根用 $g'=P/6$ 得 $C'(\beta)=-K_\beta W_0'(\beta)/2$。于是
$$ W_0+C^2=XP^2 J,\quad \deg C,\deg J\le 2N+1,\quad
 ZJ'+(B-2)J/3=2 C K.                                                \tag{10}$$
前式的内二重零由 $W_0'+2CC'=0$，端 $1$ 的简单零由上述值。次数来自 $\deg W_0\le N$、$\deg g,\deg ZP'=N+1$ 的上界。将 (9) 的两式分别用于 $W_0$ 和 $C^2$，得
$(ZP\partial_B-g/3)(W_0+C^2)=2C D K$；除去 $XP^3$ 即得所列 $J$ 方程。

R1512 §3 原 $R_c$ 在内部为 $-1/K_\beta$，其 Wronskian 精确给
$(ZP\partial_B-g/6)R_c=1-a I_0P^2$，含同篇的原 $I_0$。R1495 §3 的原差商定义 $R_c(B)=\mu_{s,t}((P(B)-P(t))/(t-B))$ 给 $\deg R_c\le N-1$，而 $C+R_c$ 在全部 $P$ 根消失。因此 $C=-R_c+P R_c^\circ$，$\deg R_c^\circ\le N+1$，且
$$ Z (R_c^\circ)'-a(1-2B)R_c^\circ=XP K-a I_0 .                   \tag{11}$$
从 $0$ 的两个全系数递推，(11) 对角 $j-a$、(10) 对角 $j-2/3$ 在 $0\le j\le k-1$ 均为单位。(9) 另直接给 $C(0)=3(1-P_0^3K(0))/P_0$；(10) 给 $J(0)=-3C(0)K(0)$。不须以一般 $p$ 阶微分唯一性代这些真实初值。由这些全局有界多项式，
$$ y_i=[B^i]\left\{PJ+
       \frac{2R_cR_c^\circ-P(R_c^\circ)^2}{X}
                    -\frac{R_c^2}{XP}\right\}                      \tag{12}$$
对 (4),(6) 的整个 $0,\ldots,k-1$ 窗成立，尤其包括 (5) 的两个末端。实际三个 SS 极在此降为同一个 $R_c^2/(XP)$ 的简单极，(9–11) 保留两个初始补项。它不是可删去的全纯项。真实加权母 $W_*$ 对应 $wW_0$ 的全余式，因而 (5),(6) 的裸 $y_i$ 不替代 R1621.(9) 中的原 $z_h^*$。目前未证 (6) 与该完整母约束不相容。

**来源。** R1502、R1512、R1575、R1587、R1610、R1621；同一实际 $r,M$、两尖整矩阵和全标记。未运行数学程序。

**root 独立核验。** 逐项核终止 Pfaff 后的奇 $N$ 反序及全部单位分母，$T$ 的次数与 $V_0$ 首端由此固定；三极部分分式的普通系数、负指标两个补项及反射常数均从同一 $W_0$ 重新推得。对 (4) 直接作完整有限和换序，保下端 $\psi_0/(v_aP_0),-\psi_1y_{-1}/8$ 及两个自由槽的全部三个上漏项；回读 R1575 的真实 $c_s/t$ 和两尖矩阵，核 $t=s+1/2$ 与列顺序。直接微分确认 $Lq=0$、$L(qF)$、$\partial_\tau(Z_0/q)$、$g'=P/6$、内部二重消零及 (10–12) 的符号和次数；回读 R1495 §3 的差商次数和 R1512 §3 的完整 Wronskian，未丢 $I_0$ 或附加端点。这里仅将指定两尖候选的 P2 残差写成 (6)，未证明它非零；裸 $W_0$ 不替代实际加权母。全文纸证，未运行数学程序。
