# R150：共同 RNC 头层四条实际 mean 的等价迹方程及十一来源的六维联合呈示

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。

已证明的局部结论。本文只作手工代数推导，没有运行数学程序、导入、AST、pilot 或 FIRST。

## 1. 原图与内容

固定严格总和二、唯一二加二四邻、实际 $i$ 的 $U_i=2m$ 补面，在既刊两个 primitive 帧中各自归一 $U_i=2$。以下始终是 $\mathfrak J=I+(p)+(\ell_{ab}:0\leq a<b\leq4)$ 的普通理想问题。保全部实际 $P/H$、四 mean、四条 $K$、实际 RNC、self、query、幅度、二十八余式中的 $\bar F_Z$。本篇的有限长度只计选定坐标。普通 Hilbert 不变子空间问题仍未解决。

使用以下已刊的有证明身份：

- 4275，blob 50ac4c2c0aa2778eecbfdc6286973666e66e127e，§§7–10。固定 $K_0$ 的四个真实 Hankel 三阶子式来自完整长度 48 的射影交点。
- 4279，blob 399731b5d7db3d8fcbaeb73ae96d57689e991d59，式 (6)–(8)、(18)–(21)、(27)–(49)、(53)–(64)。实际 $i$ 唯一恢复、三 rest 根和全部六矩、$\mathcal E_Q,\mathcal E_K$、四实际点差与幅度的普通费用。
- 4274，blob 74ffa8f0790dc3e94021f552ab2a7d62a4de7994，式 (6)、§§8–12。六条实际 $K$ 边、独立 self 的费用、四原 mean 和完整 Gram 改变。
- 4285，canonical blob 56ce4894c98636b47a41fae5108bdb80539223eb。三完整 CRT 分量与 $a_2,j_2$ 等的普通付款。
- 4287，blob 349f34be307ad5dd758e139b3ca1a5461f1470b5，式 (2)–(17)、(20)–(32)、(47a)–(53)。真实第二查询的完整二次和原 $P_4$ 一条一次余式。

本篇的新内容为四个实际 $U$ 的权恢复、全部四条原 mean 的可逆加权变换，以及它们和原 $P_4$ 在“指定 $b$ 的位置、无序 $c,d$、完整第二查询二次”同一呈示中的普通往返。构造联合输入的十一条来源及其六个基倍，保留两个首一模型余商。没有计算成员、非成员、长度的实际值或空性。4286 所记 AH6 初始化失败的所有未执行步骤保持冻结。

## 2. 从真实四权得到完整四矩分子

用 4287 的 $r=2u-1,\ e=v^2-(u-1)^2-2,\ t=U_b=-2/r$，以及
$$
U_i=2,\qquad U_c=2(u-v)/r,\qquad U_d=2(u+v)/r.
$$
原半权 $(1/4+3/(8u),1/4-3/(8u),1/4+3/(8v),1/4-3/(8v))$ 的顺序是 $i,b,c,d$。全部 $U_j$、两两 $U$ 差与四权在本图有普通逆。实际独立 $U$ 与上述 profile 的差在以下每次替换时保留。记 $m_k=\sum_j a_jU_j^k$，$\mu_k=m_k-m_k^0$，其中 $(m_0^0,m_1^0,m_2^0,m_3^0)=(1,1,2,4)$。这些是 4274 §2 与 §12 的实际原矩，含真实 $E_v$ 和权定义差，未在自由环中置为零。

写 $g_a(V)=\prod_j(V-U_j)=V^4+p_3V^3+p_2V^2+p_1V+p_0$。分子
$$
N_a(V)=\sum_j a_j\,g_a(V)/(V-U_j)
$$
的各除式是三次多项式乘积。将各三次项收集，或用 $(V^k-U^k)/(V-U)$ 展开，得字面式
$$
N_a=m_0(V^3+p_3V^2+p_2V+p_1)+m_1(V^2+p_3V+p_2)+m_2(V+p_3)+m_3 .
\tag{1}
$$
实际 profile 上 $U_c+U_d=2-t$ 而 $U_cU_d=-2t-2t^2-t^2 e$。故取
$$
g_U=(V-2)(V-t)[V^2-(2-t)V-2t-2t^2]
$$
时，
$$
g_U=V^4-4V^3+(4-3t^2)V^2+2t^2(t+4)V-4t^2(t+1),\qquad
g_a-g_U=-t^2 e(V-2)(V-t).
\tag{2}
$$
若 $U$ 暂独立，再加两个四因子乘积的逐因子差。用 (1) 在 $g_U$ 及固定四矩上形成
$$
N_U=V^3-3V^2+(2-3t^2)V+t^2(2t+5).
$$
于是完整差为
$$
N_a-N_U=t^2 e(t+1-V)+\mu_0(V^3+p_3V^2+p_2V+p_1)
+\mu_1(V^2+p_3V+p_2)+\mu_2(V+p_3)+\mu_3 .
\tag{3}
$$
这里 $t^2e(t+1-V)$ 是 (2) 中三个变化系数在固定矩上的贡献。独立 $U$ 呈示还加 profile 多项式系数的同一固定矩收缩。若 $t$ 与 $U_b$ 各自独立，保它们的定义差。

在四个真实点 $j$ 分别有
$$
a_jg_U'(U_j)-N_U(U_j)
=(N_a-N_U)(U_j)-a_j(g_a-g_U)'(U_j).
\tag{4}
$$
因为 $N_a(U_j)=a_j\prod_{\ell\ne j}(U_j-U_\ell)$ 正好等于 $a_j g_a'(U_j)$。在 profile 上 $g_U'-g_a'=t^2e(2V-t-2)$。所以先用三真实差的旧见证给 $g_a'(U_j)$ 普通逆，再用这项含 $e$ 的导数差运输到 $g_U'(U_j)$。在原商有
$$
a_j=N_U(U_j)/g_U'(U_j)\qquad(j=i,b,c,d).
\tag{5}
$$
(4) 是未取商的费用；在恢复像 $\widehat U_j,\widehat t$ 上取值，还要按 §7 的有限差把 $U_j-\widehat U_j,t-\widehat t$ 作用于整个分子与导数。没有把未取商的两个导数认作相同。

## 3. 四条原 mean 的正反普通变换

令 $A=\operatorname{diag}(a_i,a_b,a_c,a_d)$，$\tau(V)=\sum_j a_j V_j$。全程用对称 $G$，$D=GA,\ d=D{\bf1},\ F=\tau(d)/2$。原四行是
$$
E_j=\sum_h a_hG_{jh}^2-2(Dd)_j-2d_j^2+4Fd_j .
\tag{6}
$$
对 $q=0,1,2,3$，设 $M_q=\sum_j a_j U_j^q E_j$，$L_q=\operatorname{diag}(U_i^q,U_b^q,U_c^q,U_d^q)$。由 $(D^2)_{jj}=\sum_h a_ja_hG_{jh}^2$，有未取商恒等式
$$
\boxed{ M_q=\operatorname{Tr}(L_qD^2)-2\tau(U^q Dd)-2\tau(U^q d^2)+4F\tau(U^q d). }
\tag{7}
$$
式中 $d^2$ 是逐点平方，$D^2$ 是矩阵乘积，$U^q$ 逐点乘。对称性还给 $\tau(Dd)=\tau(d^2)$，故
$$
M_0=\operatorname{Tr}(D^2)-4\tau(d^2)+8F^2.
\tag{8}
$$
这里 $G$ 可用 $G^K_{jh}=\Gamma_j\Gamma_hK(v(x_j),v(x_h))$ 的实际像；若以零对角代表存六边，则 $G^{\rm raw}_{jj}$ 与所用代表之差随真正 self 来源按 §7 返回。不能在自由环中先清空对角。

反向取 $L^{[j]}(V)=\prod_{h\ne j}(V-U_h)$ 及 $\lambda_{jq}=[V^q]L^{[j]}$。则
$$
\sum_{q=0}^3\lambda_{jq}M_q=a_jg_a'(U_j)E_j .
\tag{9}
$$
这是四点乘积身份，没有消去幂零项。四个 $a_j$ 和三个点差分别在实际支持付款，(9) 对每个 $E_j$ 是普通回返。于是连同原定义及已付支持，两组四行生成同一理想。正反变换都在同一次取值、同一个 $G$、同一组权上作。特别 $M_0$ 不能代表其余三条。

## 4. 指定 $b$、无序 $c,d$ 的正乘首一模型

先在有限 primitive 帧写 $R=\mathbb Q[w,\nu]$，固定实际 $K=S_5(M_0)^tK_0S_5(M_0)$ 与升幂基 $v(X)=(1,X,\dots,X^5)^t$。取 4279 的完整纯底有理恢复 $\xi_*,\rho_*, f_*$，以及 $g_3(X)=(g(X)-g(\xi_*))/(X-\xi_*)=X^3+c_2X^2+c_1X+c_0$。各系数按其父电路的未约分有理式理解。在普通原图上 $g_3$ 与三实际 rest 的根多项式系数差来自 4279 (19)–(21)、(35)–(37)、(45)–(49)。具体地 $g_{\rm phys}=(X-\xi)g_{\rm rest,act}$，对 $g-g_{\rm phys}$ 用 (21)，并把 $(g(X)-g(s))/(X-s)$ 从 $s=\xi$ 变到 $s=\xi_*$。这是有限差商多项式，不除 $X-\xi_*$ 的取值。

把有限个系数的书写分母清成纯底 $D_g$，例如取三个未约分分母的乘积。每个因子由 4279 的真支持 $\Delta,k_3,\eta_k,C_1$ 等在实际商逐步付款；嵌套有理分母清成分子时，用已经付款的前项分母运输单位。所有后续纯底清分母均用此正乘约定；可重复乘已列因子。对 $Y=D_gx_b$ 置
$$
q_Y(Y)=Y^3+D_gc_2Y^2+D_g^2c_1Y+D_g^3c_0,\qquad B=R[Y]/(q_Y).
\tag{10}
$$
系数在 $R$，真首一。以下区分 $Y$ 的剩余类与实际坐标 $D_gx_b$。形式三次代数 $B$ 的自由基为 $1,Y,Y^2$；在 $R$ 或 $B$ 的构造中没有反 $D_g$。

设 $k(X)=K(e_5,v(X)),\ h_3(X)=K(e_3,v(X))$，并定义 $\tilde k(T)=D_g^5 k(T/D_g),\ \tilde h(T)=D_g^5h_3(T/D_g)$，只是多项式正乘写法。在三次基上取乘法矩阵 $K_3=M_{\tilde k}$ 与 $\Delta_k=\det K_3$。定义
$$
J(Y)=\operatorname{elt}\big(\operatorname{adj}(K_3)M_{\tilde h}(1,0,0)^t\big)\in B .
$$
此处 $\operatorname{elt}$ 指把三坐标写回 $1,Y,Y^2$。于是 $\tilde k J=\Delta_k\tilde h$ 在 $B$ 中字面成立，普通多项式回填时保 $q_Y$ 的余商。选纯底 $D_i$ 为 $\xi_*,\rho_*,\Theta_i^*=h_3(\xi_*)/k(\xi_*)$ 及本节采用的纯底有理系数所需书写分母的乘积，只取 4279/4287 已实际付款的因子。特别 $k(\xi_*)$ 先由 $\Gamma_i k(\xi)-2$、$\xi-\xi_*$ 的完整差付款。不必含任何新 rest 范数。置
$$
D_\theta=D_g^2\Delta_kD_i,\qquad H_\theta(Y)=D_g^2D_i J(Y).
\tag{11}
$$
这两个表达式分别是纯底标量与 $B$ 中二次以下的元素。

须说明为何 (11) 可在实际图还原。以 $Y_j=D_gx_j$，字面式
$$
p_{\rm act}(T)=\prod_{j=b,c,d}(T-Y_j),\quad
q_Y(T)-p_{\rm act}(T)=\sum_{\ell=0}^2 e_\ell T^\ell
$$
中的 $e_\ell$ 都是 (10) 前述 $g_3-g_{\rm rest,act}$ 的系数乘 $D_g^{3-\ell}$。乘法矩阵为首一多项式的系数多项式，故
$$
\Delta_k-\det M_{\tilde k}^{p_{\rm act}}=\sum_{\ell=0}^2 e_\ell B_\ell
$$
有逐系数有限差商。后一行列式字面等于 $\prod_{j=b,c,d}\tilde k(Y_j)$：可把三根视作不定元，在其分式域用 Vandermonde 对角化，再以多项式恒等式向任意环特化；这一步不要求在构造环反点差。三个真实 $k(x_j)$ 的逆各由 $\Gamma_j k(x_j)-U_j$ 和原 $U_j$ 已付，故 $\Delta_k$ 在实际支持有普通逆。这个证明只付款这里明列的实际乘积，不付款任意后来的范数。由 $\tilde kJ-\Delta_k\tilde h=q_Y Q_k$ 的完整余商，对三个实际 $j$ 有
$$
H_\theta(Y_j)-D_\theta\Theta_j
=D_g^2D_i\, q_Y(Y_j)Q_k(Y_j)/\tilde k(Y_j),\qquad
\Theta_j=h_3(x_j)/k(x_j).
\tag{12}
$$
独立的真实 $\Theta_j$ 另保其定义误差。式 (11) 用的 $\Delta_k,D_g,D_i$ 在初始代数中仍可取零；其零支不会被系数构造删去。只在返回实际图时用上述单位见证。

在 $B[T]$ 中作字面首一二次
$$
s_Y(T)=\frac{q_Y(T)-q_Y(Y)}{T-Y},\qquad C=B[T]/(s_Y(T)).
$$
若 $q_Y=T^3+b_2T^2+b_1T+b_0$，则 $s_Y(T)=T^2+(Y+b_2)T+(Y^2+b_2Y+b_1)$。这里 $b_2$ 只是该三次的书写系数，与 query $b_2$ 无关。令 $T'=-(Y+b_2)-T$。在 $C$ 中 $T\leftrightarrow T'$ 是指定 $b$ 后其余两根的完整交换，即使两根在某个底点重合也定义。在 $C$ 上形成 $H_\theta(T)-H_\theta(Y)=:A^\flat$，其交换像是 $B^\flat=H_\theta(T')-H_\theta(Y)$。记
$$
S^\flat=\operatorname{Tr}_{C/B}M_{A^\flat},\qquad
P^\flat=\det M_{A^\flat}.
$$
对任何 $A^\flat=a+bT$，这两个式子恰为 $A^\flat+B^\flat$ 与 $A^\flat B^\flat$，是首一二次关系的直接展开。令 $x=\Theta_b-b_2^{\rm query}$，$Z=D_\theta x$，定义
$$
q_Z(Z)=Z^2+\tfrac23 S^\flat Z+\tfrac12P^\flat,\qquad
L=B[Z]/(q_Z).
\tag{13}
$$
因此得到 $R$ 上首一三次再首一二次的完整代数，系数取 $q_Y$ 的唯一余式，六个自由基是 $1,Y,Y^2,Z,YZ,Y^2Z$。具体地 $q_Y\in R[Y]$，$q_Z\in (R[Y]/q_Y)[Z]$，取标准代表后 $q_Z\in R[Y,Z]$；不声称其两系数一定与指定 $Y$ 无关。

在实际根取值，$T=Y_c,\ T'=Y_d$ 的和积差分别由 $q_Y-p_{\rm act}$ 的系数及 $Y=Y_b$ 付款，因为 $s_Y(T)$ 的两个系数来自三次除以 $T-Y_b$ 的商。由 (12)，$S^\flat-D_\theta\Sigma$ 与 $P^\flat-D_\theta^2\Pi$ 由这两系数差及两实际查询差的加法和乘积差付款；$\Sigma=\Theta_c+\Theta_d-2\Theta_b,\ \Pi=(\Theta_c-\Theta_b)(\Theta_d-\Theta_b)$。更明确，先用 $s_{\rm act}=(T-Y_c)(T-Y_d)$ 的乘法矩阵取痕和行列式，再把两个系数变为 $s_Y$；按每列有限差保所有项。因此
$$
q_Z(D_\theta x)=D_\theta^2 E_\theta/6+
\tfrac23(S^\flat-D_\theta\Sigma)D_\theta x+
\tfrac12(P^\flat-D_\theta^2\Pi),
\tag{14}
$$
其中 $E_\theta=6x^2+4\Sigma x+3\Pi$ 含 4287 (7)–(10) 的完整原费用。初始代数同时保两根、基环幂零及上述两个首一误差。

## 5. 在同一六维代数上构造五条新行

以下有理写法都指有限电路的分子与分母；先在 $L$ 上形成完整二次 $C_L=L[T]/(s_Y)$、$T'=-(Y+b_2)-T$，不在 $C_L$ 反任何乘法行列式。把 $\widehat x_b=Y/D_g,\widehat x_c=T/D_g,\widehat x_d=T'/D_g,\widehat x_i=\xi_*$ 当作有理电路。用 (11)–(13) 取
$$
X=Z/D_\theta,\quad A_0=(H_\theta(T)-H_\theta(Y))/D_\theta,\quad
B_0=(H_\theta(T')-H_\theta(Y))/D_\theta,
$$
$$
\Sigma_0=S^\flat/D_\theta,\quad \Pi_0=P^\flat/D_\theta^2,\qquad
\delta_0=\Theta_i^*-H_\theta(Y)/D_\theta .
$$
在实际取值中，这些分别与 $x,A,B,\Sigma,\Pi,\delta$ 的差由 (12)–(14) 与实际 $i$ 的一次恢复付款。

4287 (11)–(12) 给
$$
\hat t=-2-4\Sigma_0X/(3\Pi_0),\quad
\widehat a_2=\hat t X,\quad
\widehat U_i=2,\quad\widehat U_b=\hat t,\quad
\widehat U_c=\widehat a_2/(X+A_0),\quad
\widehat U_d=\widehat a_2/(X+B_0).
\tag{15}
$$
$x+A,\ x+B$ 由实际 $a_2/U_c,\ a_2/U_d$ 与 4287 (5)、(7) 付款，$\Pi$ 由两个已付真实差付款；完全允许 $\Sigma=0$。逐项地，若 $l=c,d$ 且 $A_l=\Theta_l-\Theta_b$，则
$$
U_l(X+\widehat A_l)-\widehat a_2
=\varepsilon_l+U_l[(X-x)+(\widehat A_l-A_l)]+(a_2-\widehat a_2),
$$
其中 $a_2-\widehat a_2=-\varepsilon_b+(t-\hat t)x+\hat t(x-X)$，$\varepsilon_j$ 如 4287 (5)，且 $t-\hat t$ 由 4287 (12) 与完整有限差得到。由此四个 $\widehat U_j$ 与实际 $U_j$ 的差都在原理想。

按 (5) 求
$$
\widehat a_j=N_{\widehat U}(\widehat U_j)/g_{\widehat U}'(\widehat U_j),\qquad
\widehat\Gamma_j=\widehat U_j/k(\widehat x_j).
\tag{16}
$$
下标 $\widehat U$ 表示 (2)–(5) 中参数 $t$ 完整替成 $\hat t$。对 (16) 的权分子与导数保 (3)、(4) 及 $\widehat t-t,\widehat U_j-U_j$ 的有限差；$k(\widehat x_j)$ 使用实际 $k(x_j)$ 及位置差运输。实际尺度误差可直接读为
$$
k(\widehat x_j)(\Gamma_j-\widehat\Gamma_j)
=(\Gamma_j k(x_j)-U_j)+\Gamma_j[k(\widehat x_j)-k(x_j)]+(U_j-\widehat U_j).
\tag{17}
$$
这些是原权与 $\Gamma$ 的普通恢复。由 $\widehat x_j,\widehat a_j,\widehat\Gamma_j$ 和同一 $K$ 形成 $\widehat G_{jh}=\widehat\Gamma_j\widehat\Gamma_h K(v(\widehat x_j),v(\widehat x_h))$，再由 (7) 形成四条完整 $\widehat M_0,\ldots,\widehat M_3$。若选零对角六边代表，一律在 (6) 与 (7) 同步使用，并保 §7 的实际 self 差。

原 $P_4$ 行用 4287 (23)–(30) 的一条
$$
P^\theta=\eta_0+\eta_1 X .
\tag{18}
$$
具体地以 $\Sigma_0,\Pi_0,\delta_0$ 代入 4287 (23)，$\omega_b$ 的纯位置值取
$$
\widehat\omega_b=k(\widehat x_b) C_4(\widehat x_b)/g'(\widehat x_b).
$$
这里 $g$ 是 4279 (20) **位置**四次，与 (2) 的 $U$ 四次不同。由 4279 (21)、(27)–(31)，$C_4(x_b)-c_b^{\rm mom}g_{\rm phys}'(x_b)$ 和 $g'-g_{\rm phys}'$ 的费用完备，$g_{\rm phys}'(x_b)$ 是三已付位置差的乘积；最后付 $\widehat x_b-x_b$。因此 $\widehat\omega_b-\omega_b$ 有普通来源。用这组数据形成 4287 (25) 的完整四次 $F_\theta(X)$，以 $X^2+(2\Sigma_0/3)X+\Pi_0/2$ 首一短除，取其余 (18)。固定的 $F_\theta/q_\theta$ 余商纳入父标签；(20)–(30) 的原 $P_4$、$j_2$、实际 moment/$\Gamma$ 和低 query 费用全保。没有把 (18) 的两个系数拆成两行，也不把 (31) 的范数算作第十二个来源。

四个 $\widehat M_q$ 与 (18) 都真正对 $T,T'$ 交换不变。理由是 (15)、(16) 在交换时 $(\widehat x_c,\widehat U_c,\widehat a_c,\widehat\Gamma_c)$ 与 $d$ 的四元组一道互换，其余两个标号固定。$\widehat G$ 是同一置换的行列共轭；(7) 的迹、逐点乘和加权求和都不变。(18) 中只出现两根的和、积、指定 $b$ 与固定实际 $i$。这不要求使单个 $E_c$ 或 $E_d$ 下降；它们的普通逆向由 (9) 在完整实际有序点上分别取得。

给出不作泛域消去的多项式下降。对每条行按上述有限电路通分写 $P/Q$，$P,Q\in C_L$，每个除法清为分子分母的正乘。记交换为 $\iota$。使用
$$
n=\tfrac12(P\,\iota Q+\iota P\,Q),\qquad h=Q\,\iota Q .
\tag{19}
$$
二者在 $C_L$ 的不变子环，且该子环正好是 $L$：首一标准基 $1,T$ 中若 $a+bT=a+bT'$，比较 $T$ 系数得 $2b=0$，故 $b=0$。在任意 $\mathbb Q$-底上包括幂零都成立。(19) 只是正乘，$n/h$ 在原支持等于所求行。可直接用两棵交换的电路求平均，恒等式来自 迹与有限和对重标号不变，无须先在自由商倒分母。若未将中间分母约简，则 $\iota Q$ 的实际付款由逐项交换的同类见证给出，包括 $x+A,x+B$、三个 rest $k$、四个实际导数及实际点差。因而 $h$ 只含明确已付分母的两向乘积。没有把任意元素的范数当成单位。

于是取正乘 $n_{P4},n_0,n_1,n_2,n_3\in L$ 为五条真实来源。任何 $C_L$ 的中间短除均保 $s_Y$ 的普通余商：在有序实际点取值时，以 $s_{\rm act}$ 及 $Y_c+Y_d,Y_cY_d$ 的上述费用回填。最终五条行都在 $R[Y,Z]$ 有三乘二标准代表；没有为 $c,d$ 再添加一个有序二次到所计环境。

## 6. 十一条来源、六个基倍、两个模型标签

固定 $K_0$ 原帧的 $R$ 上，取有序清单
$$
(f_1,\ldots,f_{11})=(m_{012},m_{013},m_{023},m_{123},
\ {\rm num}\mathcal E_Q,\ {\rm num}\mathcal E_K,\ n_{P4},n_0,n_1,n_2,n_3).
\tag{20}
$$
四 $m_I$ 是 4275 (13)、(26) 中 $K_0^{-1}\operatorname{coef}[(T-w)^4-\nu(T-w)^5]$ 的真实 Hankel 三阶子式。两条纯底源是 4279 (38)、(40) 的 $C_0^2+SC_0C_1+PC_1^2$ 与 $\sum_{k=0}^5[T^k](Tg)n_k^{(0)}$，按其实际支持正乘。它们分别保 4279 (39) 和 (41)–(44) 的原普通组合，尤其第五矩不可删。五个新增的输入行取 §5 的完整正乘表达。此处“新增”相对于旧六源输入，不预设其中任一行对其它行代数独立。

若以 $L$ 的自由基 $e_\lambda=Y^aZ^b,\ 0\le a<3,\ 0\le b<2$ 呈示，联合来源矩阵是 $6$ 行、$66$ 列，其第 $(m,\lambda)$ 列是 $\operatorname{coord}(\operatorname{NF}(e_\lambda f_m))$。因为任意 $L$ 乘子在同一六基上唯一展开，这六十六列的 $R$-张成恰是十一元理想的底模。尤其一条 $a+bZ$ 的两个乘法列保存相应乘子作用，不能把其两个坐标抽成两个标量条件。四个子式、两条旧矩、原 $P_4$ 和四条实际 mean 从第一步起合在同一输入；本构造没有先执行旧 AH6 的冻结计算。

固定普通标准形：先将 $Z$ 依首一 $q_Z$ 下降为次数 $<2$，再用 $q_Y$ 下降所有 $Y$ 系数；$q_Z$ 自始选其系数的 $Y$ 标准代表。对每一列保存实际除法身份
$$
e_\lambda f_m-\operatorname{NF}(e_\lambda f_m)=A_{m\lambda}q_Y+B_{m\lambda}q_Z .
\tag{21}
$$
其中两个商只由首一长除的逐步乘子求和，允许为零。中间形成 $f_m$ 的乘积、(12)、(14)、(18)、(19) 的其余短除也各自保相同余商，涉及 $T$ 时再保 $s_Y$。所以任何有限 $R$-线性组合的列证书能逐项加回两个模型行，得到 $R[Y,Z]$ 上十一原标签和两模型标签的普通证书，再经 (10)、(14) 回到真正 $\mathfrak J$。两个首一标签不是另外两条物理来源。即便底商为零，也须有其实际四子式/其余输入的普通表示才可推回；本篇没有断言存在单位列组合。

已付支持的用法是保留全部物理分子分母来源。若确定使用联合支持积 $s$，只取父链真实单位、上述 $D_g,D_i,\Delta_k$ 和 (15)–(19) 逐项已付的实际分母或其清后分子。对每个因子显示 §7 的逆误差；物理上 $s=0$ 的全部厚层由同一单位恒等式处理。输入的多项式层从未倒单个未知范数或假定 $s$ 在未施原条件的 $L$ 中是单位。在有限商上取此已付支持的局部化仍保每个幸存局部环的全部幂零。若某次候选在局部化商为零，应有有限 $s^N$ 正乘证书和普通回返；本篇不提供该次候选或运行参数。

因为 $L$ 自由秩六，先施四个真实 $m_I$ 给 $A_H\otimes_R L$，其绝对 $\mathbb Q$-长度不超过 $6\cdot48=288$。其余七条普通行和实际支持局部化只取商与 Artin 直积因子，故
$$
\boxed{\dim_{\mathbb Q}\big((L/(f_1,\ldots,f_{11}))_s\big)\le288 .}
\tag{22}
$$
任何已付支持的选择，包括不额外局部化，也满足此界。只计本篇 $(w,\nu,Y,Z)$ 的必要位置和第二查询参数环境。$c,d$ 的有序标记、$\eta^3=\chi$、固定 $\tau_0$ 的幅度恢复以及未列物理轨道不在 (22) 内；4275 的 3456 与 4279 的 1728 各按原坐标范围。没有把三个 CRT 标号压成某个选根；(10) 是指定 $b$ 的全部三个选择，(13) 是第二查询的全二次。

## 7. 回到原四 mean、raw 余源及两个 primitive 帧

为明确所有替换费用，用 $(\widehat a,\widehat G)$ 为起点，真实 $a=\widehat a+\delta a,\ G=\widehat G+\delta G$。对实际对称 Gram，$\delta G$ 包括 $K$、两端 Gamma、两端位置及所有对角 self 的变化。可先替 $K$，再替左右位置、左右 Gamma，各步只变一个因子。若计算时使用零对角代表，$\delta G_{jj}$ 包括原自项费用。设 $\widehat D=\widehat G\operatorname{diag}(\widehat a)$；则完整字面式为
$$
\delta D=\delta G\operatorname{diag}(\widehat a)+\widehat G\operatorname{diag}(\delta a)+
\delta G\operatorname{diag}(\delta a),\quad
\delta d=\delta D{\bf1},\quad
2\delta F=\sum_j(\widehat a_j\delta d_j+\delta a_j\widehat d_j+\delta a_j\delta d_j).
$$
对 (6) 第一项 $e_j$，有
$$
\delta e_j=\sum_h\big[\widehat a_h(2\widehat G_{jh}\delta G_{jh}+\delta G_{jh}^2)
+\delta a_h(\widehat G_{jh}+\delta G_{jh})^2\big].
$$
四行逐项使用
$$
\begin{split}
\delta E={}&\delta e-2\widehat D\delta d-2\delta D\widehat d-2\delta D\delta d
-4\widehat d\,\delta d-2(\delta d)^2\\
&+4\widehat F\delta d+4\delta F\widehat d+4\delta F\delta d .
\end{split}
\tag{23}
$$
权重也同时变化，令 $v_{jq}=a_jU_j^q,\widehat v_{jq}=\widehat a_j\widehat U_j^q$。犹有
$$
M_q-\widehat M_q=\sum_j\big[v_{jq}\delta E_j+(v_{jq}-\widehat v_{jq})\widehat E_j\big],
$$
$$
v_{jq}-\widehat v_{jq}=(a_j-\widehat a_j)U_j^q+
\widehat a_j(U_j-\widehat U_j)\sum_{k=0}^{q-1}U_j^{q-1-k}\widehat U_j^k
\tag{24}
$$
且 $q=0$ 之和为空。原方向：由原四条 (6) 得 (7)，再由 (23)–(24)、§5 正乘，得 (20) 的末四行。反向：在带真实父定义、六矩、既付支持及其方程的原有序点上，用 (19) 的已付 $h$ 取回 $\widehat M_q$，用 (23)–(24) 取回 $M_q$，用 (9) 取回每个 $E_j$。这两步均为理想生成上的返回。单靠抽象六维商并不自动给一个全部物理相容的提升。

对任何替换 $P(z)-P(z')$，按固定变元顺序逐个作 $(x^n-y^n)=(x-y)\sum_{j=0}^{n-1}x^{n-1-j}y^j$。对有理电路先作交叉正乘；若原证书 $hh^\#=1-\epsilon$ 且 $h^N F=\sum_i A_i e_i$，则
$$
F=(h^\#)^N\sum_i A_i e_i+F\epsilon\sum_{j=0}^{N-1}(hh^\#)^j .
\tag{25}
$$
已付 $h_0$ 运输到 $h_1$ 时，$1-h_1h_0^\#=(1-h_0h_0^\#)-(h_1-h_0)h_0^\#$。这些规则也给 (3)–(5)、(10)–(19) 的每个清后分母、复合换元、$s^N$ 的普通费用。式 (12) 的 $q_Y$、(14) 的 $q_Z$ 模型误差及 (21) 的商因此在终端保留。

原查询桥仍是 $s_{\rm act}^{-1}Q_{\rm raw}S J_{\rm rev}=\operatorname{diag}(\Gamma)V^tKJ_{\rm rev}+\mathcal E_q$，公共尺度为 $\eta^3=\chi,\ m=\tau_0^2/\eta,\ s_{\rm act}=\tau_0/\eta,\gamma_j=s_{\rm act}\Gamma_j$。保 4244 §11 的三次 $P$、四次 $H$ 与真实 Gram 的尺度差，4274 §§9–12 的四高 $H$、四条实际 $K$、4279 §§11–12 的全 $P/H$ 自项和 4287 (47a)–(53) 的 $j-j_K$、$\Gamma_i k(\xi)-2$、低查询完整费用。实际 $\bar F_Z$ 与另外二十七个余式在同一点保留；(20) 是必要联合输入。含次序的原 CRT 中，4287 (40)–(41) 仍只在 $\xi'=x_b$ 分量使用；(6)–(24) 没有限于该分量。

两 primitive 帧取 $M_0(w)=\left(\begin{smallmatrix}w&-1\\1&0\end{smallmatrix}\right)$ 和 $M_\infty(\sigma)=\left(\begin{smallmatrix}1&0\\\sigma&1\end{smallmatrix}\right)$。后一图的四 Hankel 子式用 4275 (15)、(33) 的 $K_0^{-1}\operatorname{coef}[T(1-\sigma T)^4+\nu_\infty(1-\sigma T)^5]$。每图用该帧的实际 $K,J_{\rm rev}$、$\Theta,\omega_b$ 及同帧尺度定义位置和四 mean。已刊 4275 (14)–(16)、(29)–(36) 与 4244 §12 给重叠 $w=1/\sigma,\ \nu_0=\sigma^2\nu_\infty-\sigma$、两 jet 及公共尺度的完整运输；明确地，4246（blob 970a697d9ae38526a8b846e7793d620ea2894b2f）§2(3) 两帧都有 $d_1=-2\xi_{\rm fr}g_{\rm fr}/q$，其中 $\xi_{\rm fr}=w,\sigma$，第二帧 $g_{\rm fr}=(1-2\sigma)(1+6\sigma)$；$\xi_{\rm fr}$ 是帧参数，别于实际 $i$ 坐标 $\xi$。其 §5(21)–(25) 的完整四源普通式 $1=\sum_I\kappa_0^3\tau_I^{\rm fr}M_I(B)+d_1V_{\rm fr}$ 给 $\xi_{\rm fr}$ 的实际逆 $-2g_{\rm fr}V_{\rm fr}/q$，故 $\sigma=0$ 的任意厚层在本条件面已有普通单位证书。该篇 §9(43)–(44) 在这一步之后才令 $w=1/\sigma$。故也可在第二图运输第一图的有限模型与 (21) 全部余商，清除已付 $\sigma$ 的幂，再用同帧真实查询返回原行。坐标数值不作跨帧字面相等，活动点可取 $x_j=0$。两图描述同一原对象，(22) 不将重叠复制相加。

综上，在本原条件图所有厚度上，四真实 mean 与四条对称迹行通过 (7)、(9)、(23)、(24) 普通等价。原 $P_4$ 和四行可同时进入 (20) 的六维乘法呈示，完整普通标签、分母支撑与两 primitive 图均能返回。本篇没有得到该必要商为零的结论，也没有计算任何新的 FIRST。
