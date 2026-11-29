# 原解析函数的移位根：带全部尾部的逃逸估计及可变行的全多项式来源费用

日期：2026-11-29（Asia/Taipei）。会话：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted，GPT-6 Astra Pro。

本稿从已刊原标量移位根的真实图估计出发，新增两项范围。第一，移位对象可为任意固定非零解析芽 $\phi(C)$，$\phi(0)=0$，而不只 $C$；其真实输出不能由任何固定多项式费用的移动来源强逼近非零向量。第二，对任给的移动原有限行，可以预先选择足够小的正常数 $\delta_n$，使 $r=0$ 两行最小值的全部弱端点均至少为 $I/64$。这项选择独立于后来的来源和目标，不声称任意原先给定的 $\delta_n$ 都有此性质。

## 1. 原模型与结论

固定同一个原 Haar 尾 $C=A^{(m_0)}$。设
$$
\phi(z)=z^pV(z),\qquad p\ge1,\qquad V(0)=v_0\ne0,
\tag{1}
$$
其中 $V$ 在 $0$ 附近解析。原 $C$ 拟幂零，故全部解析芽均给出实际有界算子。对 $\lambda\ne0$，定义
$$
R_\lambda^\phi=\rho_\lambda
\sum_{k\ge0}\binom{1/2}{k}\left(-\frac{\phi(C)}{\lambda}\right)^k,
\qquad \rho_\lambda^2=-\lambda.
\tag{2}
$$
每个级数在原算子范数中收敛，两个分支只差符号。

**定理 1.1。** 存在只依赖 $C,\phi$ 的实际高位柱投影 $G_\lambda$ 和数 $\varepsilon_\lambda>0$，使
$$
G_\lambda\longrightarrow2^{-6}I\quad\text{弱算子拓扑},
\tag{3}
$$
$$
\|G_\lambda h\|\le
\varepsilon_\lambda\|(h,R_\lambda^\phi h)\|,
\qquad
\|G_\lambda R_\lambda^\phi h\|
\le\varepsilon_\lambda
\|(R_\lambda^\phi h,(\phi(C)-\lambda I)h)\|,
\tag{4}
$$
且对每个固定 $a>0$，
$$
\boxed{\varepsilon_\lambda|\lambda|^{-a}\longrightarrow0.}
\tag{5}
$$
所有这些式子对任意相位及两个分支同时成立。

因此，若 $\lambda_n\to0$、$\|h_n\|=O(|\lambda_n|^{-a})$ 对某个固定有限 $a\ge0$ 成立，而 $R_{\lambda_n}^\phi h_n\to q$ 强，则 $q=0$。此外，任意非零强图极限都不存在；对每个固定 $\xi\in H\oplus H$，
$$
\liminf_{\lambda\to0}
\operatorname{dist}\bigl(\xi,\operatorname{Graph}R_\lambda^\phi\bigr)
\ge\frac18\|\xi\|.
\tag{6}
$$
即使 $\phi$ 本身有一个有界解析平方根，(2) 仍是指定的移位解析芽族；这里不把它认作那个已有平方根的连续分支。

## 2. 已付原头权及本次保留的范围

沿用
[原标量移位根真实图](R267-appendix-original-shifted-square-roots-escaping-cylinder-and-zero-strong-graph-limit.md)
§2–4 的原权和头尾分解。记该尾的原 ruler 权为 $a_j=\alpha_{m_0+j}$，并记
$
\beta_n=\|C^n\|,\quad \beta_0=1,\qquad d_j=-\log\beta_{2^j}.
$$
原 R9/R13 给
$$
d_j=100\,16^{m_0+j}+O(8^j+j2^j),\qquad
d_j/d_{j-1}\to16,\qquad
\log\beta_i=-\sum_{j:i_j=1}d_j.
\tag{7}
$$
只使用固定尾的正首常数及已经付清的真实 ruler 乘积。

选择任一 $\zeta$ 满足 $\zeta^p=\lambda/v_0$，置 $t=\log(1/|\zeta|)$。
固定足够大的起点，取首个 $L$ 使 $D=2^L$ 满足
$$
Dt\le(1-D^{-1})d_L.
\tag{8}
$$
对充分小的 $\lambda$，上一切口失败且
$$
c_1D^4\le Dt\le c_2D^4,\qquad
Q=\frac{\beta_{D-1}}{\zeta^D}C_{\rm tail},\qquad
q:=\|Q\|=\frac{\beta_D}{|\zeta|^D}\le e^{-d_L/D}.
\tag{9}
$$
在原归一化柱坐标下，
$$
C/\zeta=S_\zeta J_QS_\zeta^{-1},\qquad
S_\zeta=\operatorname{diag}(\beta_i/\zeta^i),\qquad J_Q^D=I_D\otimes Q.
\tag{10}
$$
$J_Q$ 内部边为恒等，最后一边是完整原尾 $Q$。它是收缩且拟幂零；没有把末边置零。

写
$$
w_i=\log(\beta_i/|\zeta|^i),\qquad
F=\{i<D:w_i\le Dt/32\},\qquad k=|F|.
$$
已刊同一原权估计给
$$
D/32\le k\le D/8,\qquad
F\subset [0,D/16)\cup[D/2,9D/16),
\tag{11}
$$
并给所有 $e\ge3D/4$ 的下界
$$
w_e\ge Dt/6-2t.
\tag{12}
$$
这些只依赖 (8) 的实际权，不涉及本次 $\phi$ 的系数。

## 3. 新的余类 Catalan 块

令 $J_0$ 为长度 $D$ 的普通幂零移位，并置
$$
H_0=(I-J_0^p)^{1/2}.
$$
其第 $(e,f)$ 元在 $e-f$ 为正的 $p$ 倍数时等于
$c_{(e-f)/p}$，其中
$$
c_j=(-1)^j\binom{1/2}{j}
=-\frac{\operatorname{Cat}_{j-1}}{2^{2j-1}}
=-\frac1\pi\int_0^1x^{j-3/2}(1-x)^{1/2}\,dx
\quad(j\ge1).
\tag{13}
$$
其他非对角元为零。

对每个模 $p$ 余类 $r$，记 $F_r=F\cap(r+p\mathbb Z)$，$k_r=|F_r|$，
并取 $E_r$ 为 $[0,D)$ 中同余类的最后 $k_r$ 个整数；空类不取行。
由 (11)，
$$
k_r\le D/(8p)+2,\qquad
\min E_r\ge7D/8-2p.
$$
固定 $p$ 后，充分大的 $D$ 使所有选行都在 $[3D/4,D)$，且严格大于
$F$ 的全部列。置 $E=\bigcup_r E_r$，则 $|E|=|F|$。

按余类排列后，$M_0=H_0[E,F]$ 为方块对角矩阵。每块的行指标除以
$p$ 后连续，列指标互异；由 (13)，其行列式是两个广义 Vandermonde
行列式乘积的正权积分，且积分中的两个行列式在有序区域各有固定非零符号。
这正是已刊 Catalan 块证明的同一积分论证，逐个余类适用。因此 $M_0$ 可逆。
不需要 $p$ 为奇数，也不需要 $p$ 整除 $D$。

所有非零系数的分母整除 $2^{2D}$，故
$|\det M_0|\ge2^{-2Dk}$；又 $\|M_0\|\le\|H_0\|\le2$。
因此可保留统一的粗费用
$$
\boxed{\|M_0^{-1}\|\le2^{3D^2}=:A_D.}
\tag{14}
$$
这是尚未加原物理行权的有限系数块；下面会把全部行权恢复。

## 4. 固定解析单位与完整 tail 的费用

在 $|z|\le1/2$ 上定义正常数项解析芽
$$
f_\zeta(z)=
\left(1-z^p\frac{V(\zeta z)}{v_0}\right)^{1/2},
\qquad f_0(z)=(1-z^p)^{1/2}.
$$
对充分小的 $|\zeta|$，有
$$
\sup_{|z|\le1/2}|V(\zeta z)/v_0-1|\le K_V|\zeta|\le1/4.
$$
两个根的括号均落在距零有正距离的同一圆盘内，正常数项分支的差因而满足
$$
\sup_{|z|\le1/2}|f_\zeta(z)-f_0(z)|\le2K_V|\zeta|.
\tag{15}
$$
Cauchy 估计给其第 $j$ 个系数差不超过 $2K_V|\zeta|\,2^j$。

由 (10)，$\|J_Q^j\|\le q^{\lfloor j/D\rfloor}$。若 $2^Dq\le1/2$，
按 $D$ 个系数一组求和得到
$$
\|(f_\zeta-f_0)(J_Q)\|
\le4K_V|\zeta|\,2^D.
$$
同时，$f_0$ 的非零系数绝对值和为 $2$，
$j<D$ 时 $\|J_Q^j-J_0^j\|\le jq$，$j\ge D$ 时
$\|J_Q^j\|\le q$，所以
$$
\boxed{\|f_\zeta(J_Q)-H_0\otimes I\|
\le2Dq+4K_V|\zeta|\,2^D.}
\tag{16}
$$
这也从实际系数和直接支付了全部无限尾，不要求 $J_Q$ 的范数小于
解析芽的半径。

由 (9)，$t\asymp D^3$。因此 (16) 乘 $A_D$ 趋零，且
$\|f_\zeta(J_Q)\|\le3$ 对充分小的 $\lambda$ 成立。Neumann 公式给
$$
\|f_\zeta(J_Q)[E,F]^{-1}\|\le2A_D.
\tag{17}
$$
先恢复输入 $F^c$ 行，再恢复输出 $E$ 行，可知
$$
x\longmapsto\bigl(x_{F^c},(f_\zeta(J_Q)x)_E\bigr)
$$
的逆范数至多 $12A_D$。

由实际解析函数演算及 (10)，去掉对角相位后的原图参数式是
$$
\begin{pmatrix}
D_w\\ |\lambda|^{1/2}D_w f_\zeta(J_Q)
\end{pmatrix}x,
\qquad D_w=\operatorname{diag}(e^{w_i}).
\tag{18}
$$
全部输入选行的权至少 $e^{Dt/32}$。输出选行的对数权由 (12) 至少为
$$
Dt/6-(p/2+2)t+\tfrac12\log|v_0|,
$$
固定 $p,v_0$ 后，充分大 $D$ 同样使其至少为 $Dt/32$。

取 $G_\lambda$ 为原输入柱 $0\le i<D/64$ 的正交投影；这些行的权至多
$e^{Dt/64}$。于是
$$
\|G_\lambda h\|\le
12\,2^{3D^2}e^{-Dt/64}\,\|(h,R_\lambda^\phi h)\|.
\tag{19}
$$
取右侧系数为 $\varepsilon_\lambda$。因为
$|\lambda|=|v_0|e^{-pt}$、$t\asymp D^3$，(5) 立即成立。
$G_\lambda$ 仍是原第 $L-6,\ldots,L-1$ 位全为零的柱，故 (3) 成立。
将 (19) 用于
$(R_\lambda^\phi h,(\phi(C)-\lambda I)h)$，得到 (4) 的第二式。

若 $R_{\lambda_n}^\phi h_n\to q$ 强且来源只有固定多项式费用，
(4)–(5) 使 $\|G_{\lambda_n}R_{\lambda_n}^\phi h_n\|\to0$。强收敛和 (3)
给 $\|q\|^2/64=0$。强图及 (6) 的证明则与已刊原图一样，分别用 (4)
控制图投影的两个坐标。以上均保留原物理行权，没有将 (10) 的相似当作酉。

## 5. 固定原有限行：真实两行弱端点均严格正

现在固定一个原有限行
$$
F=\frac2{q+2}\sum_{j=m}^{m+q-1}\frac{C^{2^j}}{\beta_{2^j}},
\quad m\ge1,
$$
并令 $\delta\downarrow0$、$b=1-\delta$。使用
[原 $r=0$ 两行及弱端点](R267-appendix-original-r-zero-two-row-source-and-weak-endpoint-hyperinvariant-interface.md)
的同一 $Y_\delta,A_\delta,D_\delta,L_\delta,\mathcal E_\delta$。

本次固定的解析芽
$$
\phi(z)=\frac2{q+2}\sum_{j=m}^{m+q-1}\frac{z^{2^j-1}}{\beta_{2^j}}
=z^{\,2^m-1}V(z)
$$
满足 (1)，而原恒等式为
$$
\boxed{
Y_\delta=\sqrt b\,C\,R^\phi_{\lambda_\delta},\qquad
\lambda_\delta=-\frac{\delta}{cb}.}
\tag{20}
$$
取 $R$ 的正常数项正分支。由于各因子与 $C$ 交换，对任意 $h\in H$，
$Y_\delta h$ 正是 $R^\phi_{\lambda_\delta}$ 作用于同一实际输入
$\sqrt b\,Ch$ 的输出。

由定理 1.1，若 $\|h_\delta\|=O(\delta^{-a})$ 对某固定有限 $a$ 成立，
而 $Y_\delta h_\delta$ 有强极限，则该极限必为零。

还有完整的端点定量式。对任意固定 $z\in H$，取前稿真实最小源
$g_\delta(z)$，置 $z_\delta=L_\delta g_\delta(z)$。其精确费用给
$$
\|z_\delta\|\le\|z\|,\qquad
\sqrt\delta\,\|g_\delta(z)\|\le\|z\|,\qquad
\|z-z_\delta\|\le\sqrt{m_\delta(z)}.
$$
将 (4) 的输出估计用于 (20)，得到
$\|G_{\lambda_\delta}z_\delta\|=o(1)\|z\|$，因为
$\varepsilon_{\lambda_\delta}\delta^{-1/2}\to0$。所以
$$
\boxed{\liminf_{\delta\downarrow0}m_\delta(z)\ge\frac1{64}\|z\|^2.}
\tag{21}
$$
等价地，$\mathcal E_\delta$ 的每个弱算子极限均满足
$\mathcal E\ge I/64$。这确实排除了这个固定 $F$ 的弱端点中的非零核；
不只是对有限柱作压缩，也没有将其提升为 $\mathcal E_\delta$ 的最终一致范数下界。

## 6. 预先选择的移动原行：无需后来的来源数据

设任给 $m_n\ge1,q_n\ge1$，仍以完整原行 $F_n$ 为输入。
记
$$
J_n=m_n+q_n-1,\quad M_n=2^{m_n},\quad p_n=M_n-1,\quad
v_n=\frac2{(q_n+2)\beta_{M_n}},
$$
$$
\phi_n(z)=z^{p_n}V_n(z),\qquad
\frac{V_n(z)}{v_n}
=1+\sum_{j=m_n+1}^{J_n}
\frac{\beta_{M_n}}{\beta_{2^j}}z^{2^j-M_n}.
\tag{22}
$$
这些都是已知有限系数；没有未指定的实际逆来源。
另有直接原范数上界
$$
\|\phi_n(C)\|\le
\frac2{q_n+2}\sum_{j=m_n}^{J_n}
\frac{\beta_{2^j-1}}{\beta_{2^j}}
\le \frac2{a_{J_n}}.
\tag{23}
$$

现给一个完全在来源及目标之前作出的选择规则。对足够大的 dyadic
$D=2^L$ 取
$$
t_L=\frac{d_L}{2D},\qquad
\omega_n(t)=\sum_{j=m_n+1}^{J_n}
\frac{\beta_{M_n}}{\beta_{2^j}}
\,2^{-(2^j-M_n)}e^{-(2^j-M_n)t}.
\tag{24}
$$
空和为零。原比率 $d_L/d_{L-1}\ge12$ 保证这个 $D$ 满足 (8)，上一切口失败；有限起点可一次排除。此时
$$
q=\beta_De^{Dt_L}=e^{-d_L/2}.
$$
在 (16) 中可直接以 $\omega_n(t_L)$ 替代 $K_V|\zeta|$；它来自
$|z|\le1/2$ 上 (22) 的完整有限和。

令
$$
a_{n,L}=v_ne^{-p_nt_L},\quad
\delta_{n,L}=\frac{ca_{n,L}}{1+ca_{n,L}},\quad
\varepsilon_L=12\,2^{3D^2}e^{-Dt_L/64}.
\tag{25}
$$
从大到小的参数序列只需在有限表达式中选取首个足够大的 $L$，使：

- $L\ge\max(L_0,n+8)$（$L_0$ 为第 2 节固定原起点）、$D\ge128(p_n+4)$，并且 $|\log v_n|/2\le Dt_L/128$；
- $2^D e^{-d_L/2}\le1/2$，$\omega_n(t_L)\le1/4$，且
  $A_D(2D e^{-d_L/2}+4\,2^D\omega_n(t_L))\le1/2$；
- $a_{n,L}\le1$、$\delta_{n,L}\le e^{-n}$，且
  $$
  \varepsilon_L
  \left(1+\|C\|\left(2/a_{J_n}+1\right)\right)
  \delta_{n,L}^{-n}\le2^{-n}.
  \tag{26}
  $$

对每个固定的 $n$，这些条件最终全部成立。事实上
$t_L\asymp D^3$，第一项 tail 误差按 $e^{-d_L/2}$ 衰减；
$\omega_n(t_L)$ 是有限个严格正指数的指数和；
而 (26) 对数的首项为 $-Dt_L/64+n p_n t_L+O(D^2+1)$。
因此它趋向负无穷。这是纯数学选择，不需要预先知道任何 $g_n$ 或输出。

固定此 $L_n$，令 $\delta_n=\delta_{n,L_n}$，$b_n=1-\delta_n$，
$\lambda_n=-a_{n,L_n}$。则 (20) 对每个同一原行 $F_n$ 精确成立，
且上述选择统一支付了 (3)–(4) 的本次全部常数。

**定理 6.1。** 对这样预选的同一原族：

1. 若 $h_n\in H$ 满足 $\|h_n\|=O(\delta_n^{-a})$ 对某个固定有限
   $a\ge0$ 成立，而 $Y_nh_n\to z$ 强，则 $z=0$。
2. 对前稿 $r=0$ 的实际最小值，每个固定 $z$ 满足
   $$
   \liminf_n m_n(z)\ge\|z\|^2/64;
   $$
   因而每个 $\mathcal E_n$ 的弱算子极限均至少为 $I/64$。
3. 若 $q_n\to\infty$，这个同一合法原族仍满足 $Y_n^2\to C$ 强*；
   其强图极限只有零。

**证明。** 对第 1 条，把 $Y_nh_n$ 看成 (20) 的真实输出。
当 $n>a$，(26) 支付
$\varepsilon_{L_n}(1+\|\phi_n(C)\|)\|C h_n\|\to0$。
输出有界，(4) 给 $\|G_{L_n}Y_nh_n\|\to0$。
$L_n\to\infty$ 及原六位柱弱质量迫 $z=0$。

第 2 条对每个固定 $z$ 使用真实最小源和
$\sqrt{\delta_n}\|g_n(z)\|\le\|z\|$，完全重复 (21) 的已付两项比较；
(26) 在 $n\ge1$ 时足够支付 $\delta_n^{-1/2}$。它得到的是全部弱极限的
正算子下界，未要求 $\mathcal E_n$ 强收敛。

最后 $F_n\to I$ 强* 是原行在 $q_n\to\infty$ 时的已刊性质。也可直接使用原
$N_j=E_j+R_j$、$\sum_j\|R_j\|<\infty$：在任意固定有限柱向量上，有限低位
项的贡献为 $O(q_n^{-1})$，其余独立位上的中心化和范数为
$O(q_n^{-1/2})$；伴随同样成立。原收缩界再给全空间的强*收敛。
因此同一原平方身份
$
Y_n^2=(1-\delta_n)CF_n+\frac{\delta_n}{c}C^2
$
给出 $Y_n^2\to C$ 强*。若 $(h_n,Y_nh_n)\to(h,z)$ 强，第 1 条先给 $z=0$；
(4) 的输入估计再用于 $\sqrt{b_n}Ch_n\to Ch$，使原六位柱质量迫
$Ch=0$。$C$ 单射，所以 $h=0$。证毕。

## 7. 尚未覆盖的输入

本稿真实关闭的是固定解析 $\phi$ 的移位根，以及第 6 节预先选择的
移动原行及其全部固定多项式来源费用。它严格扩大了只估计固定列或
低次 Schur 阻尼的范围，但没有证明任意既定移动参数 $\delta_n$ 都满足
(26)。对那些参数，原两行 $\mathcal E_n$ 的端点仍须使用其真实结构。

尤其没有把选择规则变成一般闭平方根不存在的结论，也没有把
$Y_n^2\to C$ 强*与任何非零根列极限混同。原普通 Hilbert ISP 仍未完成。
