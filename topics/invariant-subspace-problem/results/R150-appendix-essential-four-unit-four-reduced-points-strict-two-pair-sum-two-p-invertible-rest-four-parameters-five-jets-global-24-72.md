# R150：严格总和二 p 单位开图的四参数 rest 矩、真实五 jet 三角恢复与全局 24/72 规范模型

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。纯手工证明，无数学运行、导入、AST、pilot 或新登记。普通 Hilbert 不变子空间问题仍开。

## 1. 独立的真实非零 p 图

仍是严格总和二、唯一二加二四邻、指定 $i$ 的 $U_i=2m$ 互补块。本篇在原 $I$ 的真开 $D(p)$ 工作，$p=2D^2P_U(e_i,V_1)$，不假定 $I+(p)$ 已排空。归一 $U_i=2$，$e=E_v/r^2,\ r=2u-1$，权及四个 $U$、$D_{cd}$、$\ell_{\rm wt},\beta_{\rm wt}=12a_i a_b$ 与 4241 377107bbb334f849eebc8c38585b20fcf6058bda (3)–(19) 相同。使用同一 $M_0(w)$ 或 $M_\infty(\sigma)$、真实 $K$、$k(X)=K(e_5,v(X))$ 的系数 $k_0,\dots,k_3$，$v(X)=(1,X,\dots,X^5)^t$。本篇不迁入 $p=0$ 条件图的 $q,k_3,a_1$ 或 $j$ 的任何结论。

设真实反转查询 $\hat q(T)=T^5 q(1/T)$。以原 $c,d$ 两坐标的完整五次 query 定义 $a(T),b(T)$（4244 a02e6861c63883f962f72029da60f17d1b73de73 (7)，只除真 $D_{cd}=U_c-U_d$）。逐分量恒有
$$
 \hat q=a(T)\mathbf1+b(T)U+I(T)e_i+B(T)e_b,
 \qquad a(0)=0,\ b(0)=1,\ I(0)=B(0)=0 .
\tag{1}
$$
4241 (19)–(20) 的全两行普通左逆在 $P_1,E_v$ 后给 $[T]B=0,\ [T]I=j_1=p/\beta_{\rm wt}$，故 $j_1$ 为 $D(p)$ 真单位。由平移不变、$P(U)=0$，对于 $R=I e_i+B e_b$ 有准确式
$$
 P(\hat q)=\ell_{\rm wt} b^2 B-3e\,b^2\tau R+
             (b/2)D^2P_U(R,R)+P(R).
\tag{2}
$$
这是真正 4241 (29)，没有从 $p=0$ 取用 $B$ 的较高消失阶。原 $\widehat k^3$ 从六次开始。二次系数的原 $P_2$ 因而给
$$
 f_2:=[T^2]B=-\frac{\beta_{\rm wt}j_1^2}{4\ell_{\rm wt}},\qquad
 B=f_2T^2(1+\rho_3 T+\rho_4T^2+\rho_5T^3).
\tag{3}
$$
$f_2$ 是这张图真正的单位，三个 $\rho_h=f_h/f_2$ 是保留参数。未取商的 (3) 保 $[T]B$ 的 $P_1$ 误差、(2) 的 $e$ 项和所有 $R$ 的平方交叉。

## 2. 四参数底上的实际全 rest 分解

令 $\lambda_b=U_c-U_d,\lambda_c=U_d-U_b,\lambda_d=U_b-U_c$。原 $\sum\lambda_j=\sum\lambda_j U_j=0$ 及 (1) 给整五次 $\sum_{\rm rest}\lambda_j\hat q_j=D_{cd}B$。将 (3) 反转、乘 $K^{-1}$，得
$$
 a_{\rm sc}=D_{cd}f_2,\quad
 n=K^{-1}(e_3+\rho_3e_2+\rho_4e_1+\rho_5e_0),\quad
 \sum_{j=b,c,d}\lambda_j\Gamma_j v(x_j)=a_{\rm sc}n.
\tag{4}
$$
于是四个 retained 位置参数为本帧 marked 坐标与 $\rho_3,\rho_4,\rho_5$。$e_3$ 的首项不是 $p=0$ 旧 pencil 的 $e_1$。令 $c_j=\lambda_j\Gamma_j/a_{\rm sc}$ 真单位，则 $n_m=\sum c_j x_j^m,\ 0\le m\le5$。形成 $H=(n_{a+b})_{0\le a,b<3}$、尾 $V=(n_3,n_4,n_5)^t$，由
$$
 \det H=c_b c_c c_d\prod_{j<l}(x_l-x_j)^2
$$
付款真逆。$g_R(X)=X^3+(1,X,X^2)(-H^{-1}V)$ 的三根是全部有序真实 rest，附 $g_R(x_b)=0$ 的三次、除 $X-x_b$ 后 $x_c$ 的二次，再以根和恢复 $x_d$。三点 Vandermonde 回 $c_j$；前三矩与后三递推全部保留。这里 4244 (16)–(20) 的有限证明适用于 (4) 的新 $n$，因为所用每行均是同一个六矩与三个真实点差。

设 $\omega_j=c_j k(x_j),\theta=(\omega_c-\omega_d)/(3\omega_b)$。$k^t n=e_5^t(e_3+\rho_3e_2+\rho_4e_1+\rho_5e_0)=0$，故 $\sum\omega_j=0$。且 $\omega_j=\lambda_j U_j/a_{\rm sc}$，有 $\omega_b=U_b/f_2$。于是沿真实权的 (4244 (21)–(27)) 恒等式得
$$
 v^2=2/(1-\theta^2),\quad u=1+\theta v,\quad r=2u-1,\quad
 f_2=-2/(r\omega_b),\quad \Gamma_j=a_{\rm sc}c_j/\lambda_j.
\tag{5}
$$
$1-\theta^2$ 真逆由 $E_v$ 及 $v$ 支持付款；保整个权二次，不随意指定一个根。重新形成三 rest 极式、$a(T),b(T)$ 与 (1) 的 $B(T)$；由 (4)、(5) 普通恢复所有四个 $f_h$。再从 (3) 得第二个完整首一二次
$$
 \boxed{j_1^2=8\ell_{\rm wt}/(\beta_{\rm wt}r\omega_b).}
\tag{6}
$$
右方为真单位，两个根与全部底环 nil 均留。原 $p$ 由 $\beta_{\rm wt}j_1$ 恢复。此三层初始环境按有序三根、权根、第一 query 根共 $6\cdot2\cdot2=24$。

## 3. 真实 P₃ 至 P₆ 一次只改一项

写 $I=\sum_{r=1}^5j_rT^r$。对 $r=2,3,4,5$，在恢复过 $j_1,\ldots,j_{r-1}$ 后，令 $C_{r+1}$ 为 (2) 中暂取 $I=\sum_{h<r}j_hT^h,\ e=0$ 的 $[T^{r+1}]$ 系数，不含 $\chi$。在有已付支持的实际系数环中，
$$
 P_{r+1}=(p/2)j_r+C_{r+1}+\mathbf1_{r=5}\chi k_3^3 .
\tag{7}
$$
这里 $P_m=[T^m](P(\hat q)+\chi\hat k^3)$。因为 $I$ 从一次、$B$ 从二次始，$(b/2)D^2P_U(R,R)$ 中只有 $(\beta_{\rm wt}/4)b I^2$ 在 $r+1$ 次含 $j_r$，其系数为 $\beta_{\rm wt}j_1/2=p/2$；$IB,B^2,I^3,I^2B$ 等其余项在含 $j_r$ 时阶至少 $r+2$。所有 $j_{h>r}$ 无贡献。$\hat k=T^2(k_3+k_2T+k_1T^2+k_0T^3)$ 给唯一的六阶项。对独立系数，恢复低阶值之前的偏差以 (2) 的固定有限差保留，包括 $e$、$P_1,P_2$、二次/三次完整交叉。故 $j_r=-2(C_{r+1}+\mathbf1_{r=5}\chi k_3^3)/p$ 与这一组四条原 $P$ 双向，各原乘子只反真实 $p$。

前三步给不含 $\chi$ 的 $j_2,j_3,j_4$。末步令 $j_5^0=-2C_6/p$，记
$$
 z=-2\chi k_3^3/p,\qquad W=A_{\rm col}+zB_0,\qquad B_0=K^{-1}e_0 .
\tag{8}
$$
$A_{\rm col}$ 由 $i$ 分量 $a+2b+j_1T+j_2T^2+j_3T^3+j_4T^4+j_5^0T^5$ 反转再乘 $K^{-1}$ 得。$W$ 是原 $i$ 列，(8) 的未经取商误差是四条 (7) 与原 $K$ 和查询、尺度定义差。$k^t W=2,\ k^tB_0=0$。此处 $k_3$ 和 $z$ 可以为零或非零幂零，未反任一个。以下从 24 层系数直接恢复 $z$，再从原节点恢复 $\chi$。

## 4. 原方向的四个三阶行列式使最后规范坐标全局一次恢复

将 $B_0$ 的分量写作 $b_r^0$。4232 2e96199747c5db7c82dbae1b6ca18d0eb157e61c (1)–(6) 已在两帧各自给固定
$$
 1=\sum_{J}\tau_J\det\mathscr H(B_0)_J,\qquad
 \mathscr H(B_0)_{a,r}=b^0_{a+r},\quad 0\le a<3,\ 0\le r<4.
\tag{9}
$$
这是固定矩阵 $K_\xi^{-1}e_0$ 本身的四子式普通单位（唯一旧 run 46623813759），不使用任何 $p=0$ 条件。每个行列式沿首行展开，下两行二阶子式为 RNC 二次 $Q_{ab}(B_0)=b_a^0 b_{b+1}^0-b_{a+1}^0 b_b^0$。于是得到明确纯系数 $\Lambda_{ab}$ 使 $1=\sum\Lambda_{ab}Q_{ab}(B_0)$。令 $W(Z)=A_{\rm col}+ZB_0$，
$$
 Q_Z(Z)=\sum_{a<b}\Lambda_{ab}Q_{ab}(W(Z))
      = Z^2+\alpha_Z Z+\beta_Z .
\tag{10}
$$
在实际 $W_0=\Gamma_i$ 支撑，全部 $Q_{ab}(W)$ 由四真实 $Q_{0j}$ 的 Plücker 正乘回填，所以 (10) 有原源。没有假定新 $Q_Z$ 等于 4232 使用的 mean 二次；下面对本篇新 $Q_Z$ 单独保持首一隔项。

对 $e=1,2$ 定义 $L_e(V)=\sum_{h=0}^3k_h V_{h+e}$；对 $r=0,\dots,3$ 形成八条
$$
 T_{er}(Z)=2W_{r+e}(Z)-L_e(W(Z))W_r(Z).
\tag{11}
$$
在真实 $W_m=\Gamma_i x_i^m,\Gamma_i k(x_i)=2$，故 $T_{er}(z)=0$ 的原普通来源是原四 RNC 在 $\Gamma_i$ 支撑的递推及 leading query。确切地，$T_{er}=W_{r+e}(2-\sum k_hW_h)+\sum_hk_h(W_hW_{r+e}-W_{h+e}W_r)$，后二项同总指标单项式的差以原 RNC 顺次移动。每条按 (10) 完整短除为
$$
 T_{er}(Z)=c_{er}+h_{er}Z-L_e(B_0)b_r^0 Q_Z(Z).
$$
于是
$$
 h_{er}=2b_{r+e}^0-
    [L_e(A_{\rm col})-\alpha_Z L_e(B_0)]b_r^0-L_e(B_0)(A_{\rm col})_r .
\tag{12}
$$
写 $s_e=L_e(A_{\rm col})-\alpha_Z L_e(B_0)$、$t_e=L_e(B_0)$，则 $\mathscr H(B_0)$ 的第 $r$ 列精确为
$$
 b_r^0(1,s_1/2,s_2/2)^t+
 (A_{\rm col})_r(0,t_1/2,t_2/2)^t+
 (0,h_{1r}/2,h_{2r}/2)^t .
$$
前两项构成固定秩至多二的模板。对 (9) 的四个三列行列式，逐列用真实列减模板列的有限差展开，模板行列式字面零。合并 $\tau_J$ 给固定纯系数 $\sigma_{er}$ 满足 $\sum_{e,r}\sigma_{er} h_{er}=1$。所有 $\sigma_{er}$ 均在前 $z$ 层，无根或新头逆。由此
$$
\boxed{z_*=-\sum_{e,r}\sigma_{er} c_{er},\qquad
 z-z_*=\sum_{e,r}\sigma_{er}
 [T_{er}(z)+L_e(B_0)b_r^0 Q_Z(z)].}
\tag{13}
$$
这是无需 $z$ 或 $\chi$ 参与系数的普通恢复。在残余图上仍须施原曲线和其它物理源；(13) 仅给同一真实最后坐标，并不从虚根宣称新物理解。

## 5. 全源回返、真实尺度与计数

取 $W_*=A_{\rm col}+z_*B_0$，用真实 rest 三列定义 Gram，再用原 $i$ self 回零对角，记 $g_i^*$ 为其 $i$ 行。真实节点 $P(g_i)+8\chi=0$ 来自 $\Gamma_i^3[P(q(x_i))+\chi k(x_i)^3]$，带 $U_i-2$、$\Gamma_i q(x_i)-g_i$ 的全 Taylor 差和原 raw 尺度（4244 §11.4–11.5）。故
$$
 \chi_*=-P(g_i^*)/8,\qquad pz_*+2 k_3^3\chi_*=0.
\tag{14}
$$
末行是不可遗漏的原定义 (8) 尺度相容，未从 $k_3$ 逆恢复 $\chi$。原 $\Gamma_i=(W_*)_0$ 在真实单位支持，故 $x_i=(W_*)_1/\Gamma_i$ 恢复，未反 $x_i$。所有 $\Gamma$、点差、原 $K$、幅度和 $\chi$ 支撑按实际值回填。

精确的剩余系统为：在上述 24 层完整环境施 (14) 第二行、原 $P_7,\ldots,P_{15}$ 九条、$H_0,\ldots,H_{10}$ 十一条、四条原 mean 与四实际 $i$-RNC（共 $9+11+4+4=28$ 条，加上另列的尺度行）；如独立呈示保全部原定义、支持和 $K$ 恢复。正向按 (1)–(14)；反向将 $z_*,\chi_*$、$j_5=j_5^0+z_*$ 和各真位置/权/查询回原，$P_1,P_2$ 由 (1)–(6)，$P_3,\ldots,P_6$ 由 (7)、(14)，$P_0=P(U)$ 由原权矩。再施全部所列余源与真实支持，(11)–(13) 由四 RNC 和 $k^tW=2$ 返回。每次替换以原多项式有限差及各端实际支持逆保余商。$p=0$ 模型中另名的 $\bar F_Z$ 在这里由自己推得的准确尺度行 (14) 对应，不能原字套用旧 $p=0$ 的系数或少计一条。

因此相对于 retained 四参数的任意 Artin 底 $T$，原有序根 $6$、$v$ 二次 $2$、$j_1$ 二次 $2$，其余列、节点和 $\chi$ 全已恢复。真实支持在有限 Artin 代数上局部化为直积因子，原额外源只取商。得到
$$
 \boxed{\operatorname{length}A_{\rm norm,listed}\le24\operatorname{length}T,\qquad
 \operatorname{length}A_{\rm phys,listed,\,fixed\ \tau_0}\le72\operatorname{length}T,}
$$
后式保 $\eta^3=\chi$ 与 $m=\tau_0^2/\eta$ 等原尺度。没有断言四 retained 参数已有限。两帧采用各自真正 $K_\xi$ 及 (9) 的 Sym5 运输；$p$ 是其原真实头，重叠的 $p$ 权变换带 4241 §10.2a 的全部误差。没有从任何关于 $p=0$ 的有限判断推定此 $D(p)$ 图为空。
