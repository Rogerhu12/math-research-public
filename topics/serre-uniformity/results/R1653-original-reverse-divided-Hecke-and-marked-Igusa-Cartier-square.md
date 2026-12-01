# R1653　原权 \(p+3\) 反向除 \(p\) 的整提升、标记 Cartier 平方与 Hecke 斜率

2026-12-01。设 \(p=6k-1\equiv11\bmod12,\ p>37,\ n=k-1,\ a=2k,\ m=3k-1\)。在同一满六未分歧标记整环 \(\mathcal O\) 的两个尖形式格上，记 \(T=T_p\)。本文证明 \(I=pT^{-1}\) 保整个两格，其平方约化在反向格上与**原 Igusa 正块的 \(4Q_{\mathcal H}^2\)** 共轭。给出反向 Bockstein 的所有有限极、无穷端、全部标记和归一。原 CM 自配对为零的分支一并保留。

## 一、同级的两个方向及整微分提升

沿 R1650.(1)，\(e=\eta^2,\ R=q^{1/6},\ B=b^3,\ X=1-B=s^3,\ Z=BX,\ h=bsP,\ P_0=P(0)=-A_1,\ g=-2(2B-1)P+6ZP'\)。\(\deg P=n,\ K_\beta=Z_\beta P'(\beta)\in\mathbf F_p^\times,\ g_\beta=6K_\beta\) 于每个内部根，且 \(\beta,\ X_\beta\) 的 \(a\) 次幂属于 \(\mathbf F_p^\times\)。三个尖沿原选择固定；在指定尖 \(b\sim r/R,\ s\sim-r/R,\ r^3=c^{-1},\ c^2=-6912,\ d^2=-1/(12r),\ \kappa=-3/r=36d^2\)。令 \(\Phi_E=e^{p+3}b^2E,\ j_b=e^4 b\)。R1650 的两个饱和自由秩 \(k\) 空间为
\[
 {\sf X}_D=d^{p-1}e^{p+3} b^2sD(B),\qquad
 {\sf Y}_E=e^{p+3}(b^{[\sigma]})^2 E(B^{[\sigma]}),\quad \deg D,E\le n.       \tag{1}
\]
上标是 Tate 系数未分歧 Frobenius，\(b^{[\sigma]}=\xi s,\ B^{[\sigma]}=X,\ \xi=-r^\sigma/r\)；定义第二格时作用到基，不作用到外部 \(E\) 的系数。两个三阶 deck 和 R1650 的逐尖整性给同一 \(T\) 在特征零交换两格；尖级数为 \(U_p+p^{p+2}V_p\)，保留回程。记前向同构 \(A=T|_{\sf X}/p:{\sf X}\to{\sf Y}\)，后向 \(D_0=T|_{\sf Y}:{\sf Y}\to{\sf X}\)。R1650.(3),(6) 逐格给
\[
 \bar A^{-1}{\sf Y}_E=A_p^{-1}{\sf X}_{-9{\cal L}U_E},\qquad
 {\cal L}=BX\partial_B^2+(4/3-2B)\partial_B-1/4,\quad
 A_p=d^{p^2+3p-4}/2,\quad U_E(\beta)^p=-2\beta^{1-a}E(\beta)/g_\beta^2.
                                                                         \tag{2}
\]
末式含 \(XP\) 的所有根，包括 \(1\)。先在素域上作多项式公式，再线性扩张。

取负块的 \(G_V=(de)^{p-1}bs^2V,\ \deg V<n\)，及其同式整提升。R1610.(2–3) 给 \(S(E)=[t^{a-1}](1-t)^aP(1-t)E(1-t)\)，\(S(1)\) 是单位，且
\[
 \Theta_R^2G_V={9d^{p-1}\over r^2}\Phi_{J_-V},\qquad
 J_-V=BX^2V''+\tfrac23X(2-5B)V'+(49B-41)V/36 .                      \tag{3}
\]
\(J_-X^i=(i+1/3)(i+2/3)X^i-(i+7/6)^2X^{i+1}\)，其升次系数在 \(0\le i<n\) 全为单位。模 \(p\)，全部 \(p\) 倍槽杀 \(\Theta_R^2\)，故 \(\ker S=J_-\,\mathbf F_p[B]_{<n}\)。R1610 的完整 Cartier 像给 \(\operatorname{im}\bar D_0=\langle{\sf X}_P\rangle=\langle j_b\rangle,\ \ker\bar D_0=\{{\sf Y}_{J_-V}\}\)。这里 \(\bar H_1=(de)^{p-1}h=1\) 是所选尖的 Hasse 展开，\(j_b\) 在高权格内总用 \({\sf X}_P\) 表示。于是反向一阶映射的规范定义为
\[
 b_1:\ker\bar D_0\longrightarrow \bar{\sf X}/\langle{\sf X}_P\rangle,\qquad
 y\longmapsto [D_0\widehat y/p].
\]
任意两整提升之差 \(pz\) 恰改变 \(\bar D_0z\)。

对权 \(l\) 的尖形式写 \(\nabla_l=q\partial_q-lE_2/12\)。取全域整提升算子
\[
 {\cal B}_2G=36\nabla_{p+1}\nabla_{p-1}G-(p-1)E_4G/4
   =\Theta_R^2G-pE_2\Theta_RG+p(p-1)E_2^2G/4 .                     \tag{4}
\]
右式由 \(\Theta_R=6q\partial_q,\ \Theta_RE_2=(E_2^2-E_4)/2\) 逐项展开。\(E_2\) 的变换律抵消导数的非齐次项，故 \(\nabla_l\) 与斜杠变换交换，并保尖与所有原标记角色。整性可在各尖用该斜杠等式及 \(p\nmid12\) 核；饱和性沿 (1)。\({\cal B}_2\) 也是如此，模 \(p\) 为 (3) 的同一 \(\Theta_R^2\)。用于该证的经典恒等式见 D. Zagier, *Elliptic Modular Forms and Their Applications*, §5.1, (52–53), Prop. 15，[原文](https://people.mpim-bonn.mpg.de/zagier/files/doi/10.1007/978-3-540-74119-0_1/fulltext.pdf)。

因 \(U_p\Theta_R^2=p^2\Theta_R^2U_p\)，在完整同级 \(T\) 施 (4) 再除 \(p\) 后，回程只余 \(p^{p+1}V_p\)，故模 \(p\) 消失。用 \(U_p\Theta_R(E_2G)=p\Theta_RU_p(E_2G)\) 得
\[
 \overline{p^{-1}T{\cal B}_2G}=\tfrac14 U_p((E_2^2-2E_4)G).        \tag{5}
\]
此式的右边先是尖展开；左边给其整模形式来源。对应 \(\Phi_{J_-V}\) 的真实提升须再乘 \(r^2/(9d^{p-1})\)。

## 二、完整留数与反向格的单位因子

置 \(\partial=(bs)^2\partial_B,\ \omega_F=dB/(bs)^2\)。在 Fermat 函数上 \(\Theta_R=\kappa e^2\partial\)。由 \(\Theta_R\log e=E_2/2,\ \Theta_R\log h=\Theta_R\log e,\ \partial\log h=g/(6h),\ E_4=-e^4bs/r^2\)，(5) 对此归一的 \(G_V\) 是 \(U_p\Phi_{\mathcal A(V)}/36\)，其中
\[
 \mathcal A(V)={(g^2+2ZP^2)V\over BP^2}.
\]
这里 \(\Theta_R\log h\) 始终按在函数上的导数解释；\(E_4\) 的标度由物理短框 R1486 及指定尖首项定。R1610.(1) 是函数域微分恒等式，故允许此有理输入；提出原 \(v^{-p}(s/b)^p/(36d^{p+3})\) 后恰留下
\[
 \nu=B^{a-1}X^{-a}(g^2+2ZP^2)V\,dB/P .
\]
\(0\) 正则。内点只有简单极，留数 \(e_\beta=\beta^{a-1}X_\beta^{-a}g_\beta^2 V(\beta)/P'(\beta)\)。在 \(1\) 极阶 \(\le a<p\)，除简单项外均可逐项积分。无穷的多项式部分次数 \(\le2n<p-1\)，亦全可积，无穷留数是负的全有限留数和。因此
\[
 C_{\rm abs}\nu={Q_V\,dB\over XP},\quad \deg Q_V\le n,\qquad
 Q_V(\beta)^p=(X_\beta P'(\beta))^p e_\beta,\quad
 -Q_V(1)/P(1)=(\operatorname{Res}_1\nu)^{1/p}.                      \tag{6}
\]
特别没有删去 \(1,\infty\) 的简单项。在素域输入下 \(Q_V\) 属素域，内点公式即
\[
 Q_V(\beta^p)=36K_\beta^2\,\beta^{a-p}X_\beta^{1-a}V(\beta).
                                                                         \tag{7}
\]
这利用 \(X_\beta P'_\beta=K_\beta/\beta\) 与 \(g_\beta=6K_\beta\)。乘回 R1610.(1) 中的 \(p\) 次因子再除 \(dR/R\)，(6) 给
\[
 (U_p\Phi_{\mathcal A(V)})^{[\sigma^{-1}]}
    =(d^{-p-3})^{1/p}\,d^4 e^4 b Q_V/P
    =(d^{-p-3})^{1/p}d^4\bar{\sf X}_{Q_V}.                          \tag{8}
\]
因 \((s/b)(bs)^2/(XP)=b/P\)，此式保正负端。先还原 (8) 的 \(\sigma\)，再对整个归一提升施 \(\sigma\) 才是 (1) 中的真实 \({\sf Y}_{J_-V}\) 的提升。\(b,s,r,d^2\) 由此标记定义在 \(\mathbf F_{p^2}\)，\(\sigma^2\) 固定 \(\bar{\sf X}\) 的基。由 (5),(8) 得
\[
 b_1({\sf Y}_{J_-V})=c_B[{\sf X}_{Q_V}],\qquad c_B=d^{3p(p-1)}/36.  \tag{9}
\]
商中 \(Q_V\) 可加 \(P\)，在 (6) 是 \(dB/X\) 的 \(1,\infty\) 两端；(6) 保留了本提升两端真实值，(9) 才取商。所有内点的乘子均为单位，且 \(\beta\mapsto\beta^p\) 在全部内点置换；\(\deg V<n\) 由这些值唯一确定，\(\deg Q_V\le n\) 在这些点的核恰 \(\langle P\rangle\)。故 (9) 是整个两端商的同构。几何系数时，对已经确认的素域矩阵作标量扩张；不可对外部测试系数再取 \(p\) 次。

在未分歧 DVR 上将 \(D_0\) 作 Smith 变换。约化秩一只容一个单位因子；其它每个指数 \(\ge2\) 或零列都会使对应一阶映射 (9) 有核。故真实反向不变量为 \((1,p,\ldots,p)\)，单位略。结合前向 \(T=pA\)，得到两格上的整算子 \(I=pT^{-1}\)，其反向 \({\sf Y}\to{\sf X}\) 为 \(A^{-1}\)。前向 \(\bar I:\bar{\sf X}\to\bar{\sf Y}\) 杀 \({\sf X}_P\) 且经商等于 \(b_1^{-1}\)，因为 \(I(D_0\widehat y/p)=\widehat y\)；没有先取形式分数再假设其整性。

## 三、与原 Igusa 平方的双向箭头

低正块 \(F_U=(de)^{p-1}bU\)。R1609.(2–3) 的原三阶极 Cartier 将它送 \(G_{V_U}\)，且在各内点
\[
 V_U(\beta)=\beta^{p-a}X_\beta^{a-1}({\cal L}U)(\beta^p)/(2K_\beta^2).
\]
这等于其绝对留数公式在 \(\beta^p\) 取根，使用 \(\beta^{p^2}=\beta,\ \beta^a,X_\beta^a\in\mathbf F_p\)。代 (7) 恰给 \(Q_{V_U}\equiv18{\cal L}U\bmod P\)，并未在端点一要求这两个多项式的值相同。再用 R1610.(3) 后的完整反向低 Cartier，记 \(G_V\mapsto F_{W^-_V}\)。其内点满足 \((W^-_V(\beta))^p=\beta^{1-a}(J_-V)(\beta)/(2K_\beta^2)\)，端点一 \((W^-_V(1))^p=V(1)/A_1^2,\ (J_-V)(1)=2V(1)/9\)。故 \(U_{J_-V}=-W^-_V/9\) 在全部 \(n+1\) 个标记成立。综合 (2),(9) 即
\[
 \bar I^2{\sf Y}_E=-{1\over 2c_BA_p}{\sf Y}_{J_-V_{U_E}},\qquad
 \boxed{\ \iota\bar I^2=4 Q_{\mathcal H}^2\iota,\quad
      \iota({\sf Y}_E)=U_E(1-b_{\rm old}^3)\ }.                     \tag{10}
\]
这里 \(18c_BA_p=d^{4(p^2-1)}/4=1/4\)，因为 \(d^2\in\mathbf F_{p^2}^\times\)。\(\iota\) 是逐点单位、置换、插值之积的同构。

具体的对象辨认来自 R1609 的满六共盖 \(b_{\rm old}=s,\ u_{\rm old}=-bv,\ v^m=h\)。在此 \(F_U\,dR/R=-\beta_{U(1-s^3)}/12\)，负格是在两边同乘 \(s^2\)。故原 \(Q_{\mathcal H}=C_{\rm abs}\sigma_{\rm coeff}\) 对上述素域多项式作用两次，恰为两次低 Cartier（外部系数线性）。原尖坐标若改用 \(q_6\)，一次是 \(a_j(Q_{\mathcal H}T)=\epsilon^j a_{pj}(T)\)，\(\epsilon=c_\infty^{1-p}\in\mu_6\)，再作用一次有 \(\epsilon^{p+1}=1\)，故回到 \(a_{p^2j}(T)\)。此为原 *cusp-Frobenius and finite-Hecke readout* (CF.4–5) 的真实两次回程。单次系数 Frobenius 对应 (1) 的 \(b^{[\sigma]}=\xi s\)；R1607 的尖半平移 \(R\mapsto -R\) 在原相应图的良奇 Hecke 返回须另保，不能当作单次 \(\sigma\)。式 (10) 只复合这个同级 \(p\) 算子两次，无额外良素数回程。

## 四、原两行及斜率的精确范围

取 \(H=X^aP/P_0,\ r_{\rm in}=[H^{-3}]_{<k}+u_1B^k+u_2B^{k+1}\) 及原实际 \(E=D(r_{\rm in})\)。R1607 给 \(U_E=N_r\)；R1609、R1610 的负 Cartier 单射、正 Cartier 核 \(\langle N_w\rangle,\ N_w=T_A(1-B)\)，因此原 P3 当且仅当 \(\bar I^2{\sf Y}_{D(r_{\rm in})}=0,\ D(r_{\rm in})\ne0\)，比例属于素域。原 \(\ell_r(d_2)=\delta_2\ne0\) 和 R1589 的节点对偶在指定前缀下已保证后者。P2 仍要求同一 \(r_{\rm in}\) 的 \(\ell_r(H)=0\)，其中 \(\ell_r(T)=[B^a]r_{\rm in}X^{a-1}T\)。如将次数 \(>n\) 的 \(H\) 换成 R1648 的真低测试，要保 \(d_{\rm P2}=\delta_2\Pi+C_Hd_2\) 与全部实际前缀；若已用 R1575 锁两自由槽，要代其唯一原解。式 (10) 没有从一次 \(p\) 系数单位、或任意 \(\bar I^2\) 核元素推出该实际失配。

斜率可在原整格内决定形状。\(M=T^2/p\) 在任一格上是 \(D_0,A\) 两个积之一，均整、模 \(p\) 秩一，\(v_p(\det M)=k-1\)，且 \(pM^{-1}=I^2\) 整。所以 \(M\) 的 Newton 斜率全在 \([0,1]\)。设其中严格小于一的有 \(d_0\) 个，则 \(1\le d_0\le k\)，其和 \(d_0-1\)。任意 \(i\) 阶子式都被 \(p^{i-1}\) 整除（Smith 形），故特征系数 \(c_i\) 亦然。若小斜率区间有内部顶点 \(0<i<d_0\)，其纵坐标是整数 \(v_p(c_i)\ge i-1\)，又因前 \(i\) 斜率均小于一，必为 \(i-1\)。剩下 \(d_0-i\) 个小斜率的和就会是 \(d_0-i\)，矛盾。故这一段只有一个斜率 \(1-1/d_0\)。由 \(pM^{-1}=I^2\)，\(d_0\) 恰是 \(\bar I^2|_{\sf Y}\) 在零处特征根重数，且其几何核由 (9),(2) 是一维。因此由 (10)，\(d_0\) 正是原 \(Q_{\mathcal H}^2\) 正块在零处的唯一 Jordan 链长。由于 \(T\) 交换两格，\(\det(t-T)=\det(t^2-T^2|_{\sf Y})\)，整个原 \(2k\) 维块的 \(p\)-斜率为
\[
   1-\frac1{2d_0}\quad(2d_0\text{ 重}),\qquad
   1\quad(2k-2d_0\text{ 重}).                                      \tag{11}
\]
在 \({\sf X}\) 上 \(\operatorname{im}\bar M=\langle{\sf X}_P\rangle\)，其在母线的作用由 R1650.(3) 后接 R1610.(2) 给单位倍 \(S(D_*)\)。R1610.(5) 明给 \(S(D_*)=-I_{\rm Jac}G(T_A,T_A)/(6m^2)\)，\(I_{\rm Jac}\) 是其 Rodrigues–Saalschütz 单位。秩一算子有非零特征值恰当其在像线上非零，故 \(d_0=1\) 当且仅当此原 CM 自配对非零。没有先假 \(d_0=1\)；该 \(d_0\) 是本篇 Igusa 正块在零处的长度，不能直接认作另一 Picard 多项式在其原点的缺陷。

来源：R1259、R1562、R1589、R1604、R1607、R1609、R1610、R1646、R1648、R1650；notes/2026-11-29-original-cusp-Frobenius-and-finite-Hecke-readout.md。全文纸证。


## 独立复核与常数域

主会话逐式复核全文，并亲读 Zagier §5.1 的 (52–54) 与 Proposition 15，重读 R1609.(1–6)、R1610.(1–5)、R1607.(1)、R1650 全块逆和原 CF.1–5。O2 独立复核全文的整提升、所有极点、两个 σ、Smith、常数 4 与 Newton 论证。

常数域一项可再直接核：因 p+1 可被 6 整除、c²=−6912 属于素域，c^{(p²−1)/3}=(c²)^{(p²−1)/6}=1，故原 r³=c⁻¹ 的全部根都在 F_{p²}；从而 d²=−1/(12r) 也在同一二次域。有关基底和指数只含 d 的偶次幂，因此两次系数 Frobenius 确实固定它们。式 (9) 的标量先为 d^{4−p²−3p}/36，再以 d^{4(p²−1)}=1 化成显示的 c_B；这项与 A_p 合给 18c_BA_p=1/4。

整 Bol 展开中 E₄ 项先在特征零取消，随后才用完整 U_pΘ_R=pΘ_RU_p；未遗漏任何 p 倍尖槽或返回项。式 (6) 的端点只在经过完整留数计算后取 P 的商，不能先丢端点。最后 Newton 形状同时使用整 M、整 pM⁻¹、全部子式的 p 深度和行列式 k−1；零 Jordan 链长不偷换成另一 Picard 对象的缺陷。全文纸证；新增的是原两个实际算子的整来源和精确共轭，未证明原 P2/P3 失配，O0–O6 全 OPEN。
