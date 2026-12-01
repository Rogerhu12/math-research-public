# R150：整个严格 p=0 图的等行和 Gram 普通排除与真实 k₃ 全图单位

AI-assisted GPT-6 Astra Pro，作者会话 Astra-ISP-8542378f-20261127。2026-12-01 UTC。纯手工普通证明，无数学运行、导入、AST、pilot 或新登记。下证不使用十个 RNC 线性头共同零面的排除或任何 FIRST。一般 Hilbert 不变子空间问题仍开。

## 1. 范围及两个原单位理想

固定严格总和二、唯一二加二四邻、指定活动点 $U_i=2m$ 的互补块，取准确 $J_0=I+(p)$。在统一归一记号中 $U_i=2$，$i,b$ 为一块，$c,d$ 为另一块。$I$ 保全 $P/H$、四 true mean、实际四 $K$、节点与自项、全部真实 RNC、$\bar F_Z$、点差及原 $\Gamma,\eta,m,\tau_0$ 尺度。用 4244 a02e6861c63883f962f72029da60f17d1b73de73 §§2–6、10–12；4245 34b024c86cb373e0cbcdb7ea25cc081ae8c879b3 §§2–3、7–8；较大图第一查询与真实十一 $H$ 的完整推导 45113692fc7ca137c9c7f78bb2a308bba785ef94 (1)–(10)。仅用这些来自 $J_0$ 自身的真实母式。

写 $A=A_{\rm raw}/J_0$ 为规范实际环，$D=G\operatorname{diag}(a_l)$、$d_{\rm vec}=D\mathbf1$、$F=\tau d_{\rm vec}/2$、$\mu=2F$，$G$ 为真实对称零对角矩阵。设
$$
 J_l=C_N(\mathbf1,e_l)=a_l((d_{\rm vec})_l/2-F),\qquad
 j=C_N(\mathbf1,U)=\sum_l U_l J_l .
\tag{1}
$$
$C_N$ 始终为未除二的极化。本篇证明整个原图有
$$
\boxed{(J_i,J_b,J_c,J_d)A=A,\qquad (k_3)A=A .}
\tag{2}
$$
前一式排除四个实际加权行和同时等于 $\mu$ 的整层；后一式在两 primitive 帧各自成立，排除整个 $k_3=0$ 及其联合自身幂零厚层。未断言 $1\in J_0$。

## 2. 真实权、Gram 和 P 节点准备

为避免标号与数混淆本节把四权写作 $a,b,c,d$，依次对应 $i,b,c,d$。其 4244 (2) 恢复式为
$$
 a=\frac{2u+3}{8u},\quad b=\frac{2u-3}{8u},\quad
 c=\frac{2v+3}{8v},\quad d=\frac{2v-3}{8v},\quad
 r=2u-1,\quad E_v=v^2-(u-1)^2-2 .
$$
$a+b=c+d=1/2$，所有四权及 $u,v,r$ 均是实际单位；$2u-3=8ub$ 给其真逆。原完整权定义误差按 4244 §11 的有限差保。两项在下证中需要的真单位为
$$
\begin{aligned}
 ab-cd&=\frac{9(u^2-v^2)}{64u^2v^2}
       =\frac{9(2u-3-E_v)}{64u^2v^2},\\
 S:=cU_c+dU_d&=\tau U-aU_i-bU_b
       =1-2a+\frac{2b}{r}=\frac{2u-3}{2r}.
\end{aligned}
\tag{3}
$$
第二式用真实 $\tau U=1$、$U_b=-2/r$；若坐标独立，保该线性差与原 $U$ 定义。第一式的候选逆 $64u^2v^2/[9(2u-3)]$ 只有已付支撑，记此候选为 $v_\#$，则 $(ab-cd)v_\#-1=-E_v/(2u-3)$，等价地 $1-(ab-cd)v_\#=+E_v/(2u-3)$。第二式可取 $2r/(2u-3)$。因此也能付 $1/(ab)-1/(cd)$，因其为 $-(ab-cd)/(abcd)$。不由一般位置或非零实数断言这些逆。

暂在 $A/(J_i,J_b,J_c,J_d)$。由 (1) 有全部 $(d_{\rm vec})_l=\mu$、$j=0$。原四 mean 给
$$
 e_l:=\sum_m a_mG_{lm}^2=2\mu^2,\qquad l=i,b,c,d,
\tag{4}
$$
因为 $D d_{\rm vec}=\mu^2\mathbf1$，$4F(d_{\rm vec})_l=2\mu^2$。原 $H_0=n=N_G(U)=0$；按真实 $V_1=a_1\mathbf1+b_1U,\ V_2=a_2\mathbf1+b_2U+j_2e_i,\ N_G(\mathbf1)=0$，有
$$
H_2=(2b_2+b_1^2)n+(a_2+a_1b_1)j+j_2 C_N(U,e_i).
$$
原 $j_2=q/\beta_{\rm wt}$ 已付，故 $C_N(U,e_i)=0$，没有在这一步用 $a_1^{-1}$。由 $d_{\rm vec}=\mu\mathbf1$，原 $N$ 变成
$$
 N_G(V)=\tfrac F2\tau V^2-F(\tau V)^2+\tfrac14\tau(VDV).
$$
所以 $C_N(U,e_i)=a\{F(U_i-2\tau U)+(DU)_i/2\}$。$U_i=2,\tau U=1$ 给
$$
 (DU)_i=0 .
\tag{5}
$$

## 3. 两个对边差与原 i 行的三次幂零理想

定义两个对称零对角数组
$$
 T_{lm}=a_l a_m G_{lm},\qquad
 V_{lm}=a_l a_m(G_{lm}^2-2\mu G_{lm}).
$$
由真实行和及 (4) 有 $\sum_mT_{lm}=\mu a_l,\ \sum_mV_{lm}=0$。对于任一对称零对角数组 $X$，四个真实行和的第 $i,b,c,d$ 行分别取系数 $+1,+1,-1,-1$，字面等于 $2(X_{ib}-X_{cd})$。四条跨块边各正负出现一次而抵消，两个块内边各出现两次。由 $a+b=c+d$ 得
$$
 T_{ib}=T_{cd}=:t_0,\qquad V_{ib}=V_{cd}.
\tag{6}
$$
第二差与第一差相配给
$$
 0=V_{ib}-V_{cd}=
 t_0^2\left(\frac1{ab}-\frac1{cd}\right).
$$
若未先取 (6)，还需 $-2\mu(T_{ib}-T_{cd})$ 和 $T_{ib}^2-T_{cd}^2$ 的完整差积，都是四原行和的上述组合。由 (3)，$t_0^2=0$。于是
$$
 B:=G_{ib},\qquad B^2=0 .
\tag{7}
$$
此处没有把 $B$ 本身置零。

令 $C=G_{ic},\ E=G_{id},\ X=C-E$。行 $i$ 的一次与平方和及 $G_{ii}=0$ 给
$$
 cC+dE=\mu-bB,\qquad cC^2+dE^2=2\mu^2-bB^2.
$$
用 $(c+d)(cC^2+dE^2)-(cC+dE)^2=cd(C-E)^2$ 得
$$
 cdX^2=2\mu bB-(b^2+b/2)B^2=2\mu bB .
\tag{8}
$$
再用 $c+d=1/2$ 线性还原
$$
 C=2(\mu-bB)+2dX,\qquad E=2(\mu-bB)-2cX.
$$
把两式代入真正 (5) 的 $bU_bB+cU_c C+dU_d E=0$，得到
$$
 2S\mu=-b(U_b-2S)B-2cd(U_c-U_d)X .
\tag{9}
$$
由已付 $S$，有 $\mu=p_BB+p_XX$，其中 $p_B=-b(U_b-2S)/(2S),\ p_X=-cd(U_c-U_d)/S$。由 (7)–(8)
$$
 X^2=\frac{2bp_X}{cd} BX .
\tag{10}
$$
从而在准确商中 $B^3=B^2X=0$，$BX^2=(2bp_X/cd)B^2X=0$，$X^3=(2bp_X/cd)BX^2=0$。即
$$
\boxed{(B,X)^3=0,\qquad G_{ii},G_{ib},G_{ic},G_{id}\in(B,X).}
\tag{11}
$$
每一次平方、立方都保原乘子；未从共同约化零点推出普通成员。

## 4. 真正原 P 节点给 1

设 $g_i=(G_{ii},G_{ib},G_{ic},G_{id})^t$。原加权 $P(V)=\tfrac12\tau(V^3)-\tfrac32(\tau V)(\tau V^2)+(\tau V)^3$ 为齐次三次，(11) 直接给 $P(g_i)=0$ 的普通证书：将四个输入写入 $(B,X)$，每项落在 (11) 的四个显式三次单项式。

在实际 $i$ 点处 $q_l(X)=K(W_l,v(X))$ 满足 $\Gamma_i q_l(x_i)=G_{il}$，保 $i$ 的真实 self 和 RNC 原定义。又 $\Gamma_i k(x_i)=U_i=2$。因此对同一点完整原 $P(q)+\chi k^3$ 取 $x_i$ 的节点，并乘 $\Gamma_i^3$，得
$$
 F_{P,i}=P(g_i)+8\chi+\epsilon_{P,i}.
\tag{12}
$$
此节点是全部原系数的多项式求值；用反向五次时先以原齐次坐标运输，未反 $x_i$。令 $\Delta_g=\Gamma_i q(x_i)-g_i,\ \Delta_u=\Gamma_i k(x_i)-2$，则 $\epsilon_{P,i}$ 的显式归一部分是
$$
 3\mathcal T(g_i,g_i,\Delta_g)+3\mathcal T(g_i,\Delta_g,\Delta_g)+P(\Delta_g)
 +\chi(12\Delta_u+6\Delta_u^2+\Delta_u^3),
$$
其中 $\mathcal T(V,V,V)=P(V)$。若 raw 的 $K,\Gamma,q,\chi$ 与归一列独立，依 4244 §11.4–11.5 (56)、(56a) 再补 $\chi_{\rm phys}-\chi$、$s_{\rm act}^3$、权与对角 self 的全有限差。节点身份亦见 4270 a56fa8f4bc463491185bfe721d441c932c3670dd (39)；这里单独用原节点本身，不使用那篇在较小条件图中的 $j$ 逆或 Gram 恢复。

真实 $\chi=\eta^3=\gamma_w^6/m^3$ 为原幅度单位。由
$$
 1=(F_{P,i}-P(g_i)-\epsilon_{P,i})/(8\chi)
$$
和 (3)–(11)，得到
$$
 1\in J_0+(J_i,J_b,J_c,J_d).
\tag{13}
$$
这证明 (2) 的第一项。原未取商时 $\sum_mT_{lm}-\mu a_l$ 来自 (1)；$\sum_mV_{lm}$ 来自相同 (1) 和四实际 mean。将 $d_{\rm vec}=\mu\mathbf1+\Delta$ 带入 $Dd_{\rm vec},d_{\rm vec}^2,4F d_{\rm vec}$ 时，保 $D\Delta$、$2\mu\Delta_l$ 与 $\Delta_l^2$ 的原乘子。$G_{ll}$ 暂独立时，上述对边行差再带四个对角项；这些都是原 self 标签。因而 (13) 是普通原单位，而非集合论的空性。

## 5. 真实 k₃、两帧及 D(a₁) 的更强支持

45113692fc7ca137c9c7f78bb2a308bba785ef94 (1)–(2) 在 $J_0$ 上由实际四点第一 jet 普通给 $1=a_1 u_0+k_3v_0$。在准确 $k_3=0$ 商，$a_1$ 可用此 $u_0$ 作真逆。原 $H_0,\ldots,H_3$ 与 $j_2$ 真单位于是逐次给 $n=j=L_i=J_i=0$。原 $H_4,H_5$ 及真实 $P_4,P_5$ 再给
$$
 a_1 f_4J_b=\chi k_3[(\rho+b_1)k_3-2k_2],
\tag{14}
$$
故 $J_b=0$。用 $\sum_lJ_l=0,\sum_lU_lJ_l=j=0$、$U_c-U_d$ 真单位，给 $J_c=J_d=0$。这些来源完整见该篇 (5)–(10)，$k_2$ 可任意。把四个 $J_l$ 的这些原证书代入 (13)，一切只在 $k_3=0$ 取得的逆先以其原候选有限正乘还原，即得到
$$
\boxed{1=E+k_3V,\qquad E\in J_0.}
\tag{15}
$$
所以全 $J_0$ 的实际 $k_3$ 有普通逆 $V$。对任意 $N\ge1$，$1=(k_3V)^N+(1-k_3V)\sum_{j=0}^{N-1}(k_3V)^j$，故 $J_0+(k_3^N)$ 也是单位理想，非零幂零厚层全保。类似地在整个 $D(a_1)$，(14) 前的四个 $J_l$ 全为 $J_b$ 的倍数，因此 (13) 使 $J_b$ 在此真开上为单位；(14) 遂使 $[(\rho+b_1)k_3-2k_2]$ 在此开上也有实际普通逆。此附加分母未迁到任意 $a_1=0$ 图。

实际两帧 4245 (5) 给
$$
 k_3=w^2(w-2)(w+6)\quad\hbox{或}\quad
 k_3=\sigma^2(1-2\sigma)(1+6\sigma).
$$
每个列出的因子都由 (15) 乘其余因素得到本帧自身的真逆，故整个 $p=0$ 图现在落在实际 $w\sigma=1$ 重叠。两帧在端点各自证明 (15) 后才运输原 $S_5,K,\Gamma$、反转查询与低 jet 误差，不以双有理重叠预删端点。写 $t=w$ 或 $\sigma$，$k_2=t a_{\rm fr},\ k_3=t b_{\rm fr}=t^2g_{\rm fr}$。于是 $c_{\rm fr}=t^5g_{\rm fr}^2=t k_3^2$、原 $z=c_{\rm fr}\chi$ 和方向的 $d_1=-2b_{\rm fr}/q$ 均在全 $J_0$ 为真正单位。完整方向现在可全图普通写为
$$
 B=d_1 K^{-1}(e_1+\nu e_0),\qquad
 \nu=\frac{d_0}{d_1}=\frac{3k_2}{k_3}-\frac{\rho+3b_1}{2},
$$
最后一步用 4244 (13) 的 $2t_{\rm jet}/q=\rho+3b_1$。这些是全图正乘新恢复；没有从方向的可归一性推出共同头零面才有的四个 Hankel 子式。整个 $p=0$ 剩余 $a_1=0$ 与 $D(a_1)$ 上的原 $P/H$/四 mean/四 $K$、$\bar F_Z$、位置和幅度仍须在同一点共同判定。
