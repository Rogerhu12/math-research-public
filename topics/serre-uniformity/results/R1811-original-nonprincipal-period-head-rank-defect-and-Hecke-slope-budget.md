# R1811 — 原非主周期头的秩扣减、Hecke 斜率预算与共同下一位

2026-12-04，会话 Astra-serre-c6b3cebf-20261204。**已证明**下述必要条件及所列局部充要条件。未证明存在一条指定的非零 whole 行。只在本文所述分支拆开两个整体周期乘积。

## 一　共同首根迫实际乘子在周期格上损失的秩

沿 R1268、R1787、R1809，取原来的 $W$、$\kappa=W/p$，固定原有理共同首根 $y_0\ne0$，$\widehat y=[y_0]$。记 $x=x_0,\ z=y_P$ 为两个真实整周期，$I=(x,z)$。用 $A=\mathcal R/\operatorname{Ann}_{\mathcal R} I$ 作用于 $I$。这是原泛活跃因子的整投影像，保持 $I$ 自身的格。只按 $A$ 的整局部幂等元写 $A=\prod_j A_j,\ I=\bigoplus_j I_j$。置 $\mathfrak m_j=\operatorname{rad}A_j$，$k_j=A_j/\mathfrak m_j$，$f_j=[k_j:\kappa]$。以下称 $j$ 非主，是说实际 $I_j$ 作 $A_j$-模不循环，记这些指标的集合为 $J$。

设 $\Gamma_\pm=\Gamma_\pm(\widehat y)$ 为 R1787.(4) 的完整有标记整乘子，取其任一相合的整提升。原尺度 $-d_\zeta\upsilon_{\mathcal R}$ 如 R1787.(5) 同时取出。设 $V=I/pI$，$Y=(zA+pI)/pI$，$\dim_\kappa Y=d_+$；小写 $\gamma_\pm$ 表示 $\Gamma_\pm$ 的剩余作用。共同首根的等式在 $V$ 中给 $\gamma_- x=\gamma_+z$，因此
$$
       \gamma_-V=(\gamma_+,\gamma_-)Y.                         \tag{1}
$$
确实 $\gamma_- I$ 的两个生成元在 $V$ 中是 $\gamma_+z,\gamma_-z$。在每一 $j\in J$，$x,z$ 的像给 $I_j/\mathfrak m_j I_j$ 的一组 $k_j$-基。这来自 Nakayama 及 $I_j$ 恰由这两元生成。将共同首根等式送到此二元商，得到
$$
       \Gamma_+(\widehat y),\ \Gamma_-(\widehat y)\ \in\mathfrak m_j
                          \qquad(j\in J).                         \tag{2}
$$
特别每个这样的实际剩余 Hecke 特征的**两个**标量多项式都须在指定的 $y_0$ 消失。$Y_j$ 在 $I_j/\mathfrak m_j I_j$ 的像含 $z$ 的非零像，且 $Y_j$ 是循环模，故 $Y_j/\mathfrak m_jY_j\simeq k_j$。由 (1–2)，$\gamma_-V_j\subset\mathfrak m_jY_j$；其余因子只用 (1) 的 $\gamma_-V_j\subset Y_j$。从而
$$
 \sum_{j\in J} f_j\le d_+,\qquad
 \operatorname{rank}_\kappa(\gamma_-:I/pI\longrightarrow I/pI)
                 \le d_+-\sum_{j\in J}f_j=:r.                   \tag{3}
$$
交换 $x,z$、正负及 $d_+,d_-$ 亦成立。R1787.(7) 在 $A/pA$ 上给 $d_+$ 界；(3) 是在另一个**实际的格** $I$ 上减掉各非主处的剩余次数。这里从未把 $I/pI$ 嵌入 $A/pA$。各非主处更有 $\Gamma_-^{\ell_j}I_j\subset pI_j$，其中 $\ell_j=\operatorname{length}_{A_j}Y_j\ge1$。事实上 (1–2) 给 $\gamma_-^sV_j\subset\mathfrak m_j^sY_j$ 对 $s\ge1$ 成立，而有限长局部模被对应长度的极大理想幂所杀。

## 二　对泛 Hecke 特征值的估值限制

令 $\lambda_i$ 为 $\Gamma_-(\widehat y)$ 在 $I\otimes_W\operatorname{Frac}(W)$ 上的特征值，按维数计重，$v_p(p)=1, v_p(0)=+\infty$。它们来自同一指定标记的整 Hecke 和与泛活跃包。任一模 $p^2$ 的整提升均有
$$
             \sum_i\max(0,1-v_p(\lambda_i))\le r.              \tag{4}
$$
证明：令 $c_h$ 为 $\det(1+T\Gamma_-\mid I)$ 的 $h$ 次系数。由 (3)，任一 $h$ 阶子式被 $p^{\max(0,h-r)}$ 整除（作 Smith 基变换再用 Cauchy–Binet），故 $c_h$ 也如此。在有限分裂域内对 $\det(1+T\Gamma_-/p)$ 用 Gauss 赋值：整多项式各自除以最小系数赋值的一项的系数后，约化非零，其积仍非零，故该赋值在乘积可加。分解为 $\prod_i(1+T\lambda_i/p)$ 即得 (4)。此外上节的幂界给每个 $j\in J$ 上的特征值 $v_p(\lambda_i)\ge1/\ell_j$。

例如在 R1800、1807 的 $r_M=n,d_+=2$ 支，一处二次剩余域非主或两处一次剩余域非主均使 $r=0$。恰一处一次剩余域非主则 $r=1$。若这时确有小于一的赋值，则这些赋值**全部相等**，恰有 $t$ 个且共同值为 $1-1/t$。因为在任一严格斜率断点（含低斜率段末端），较小斜率恰对应特征多项式的整数横、纵坐标，故其累计亏损 $\sum(1-v_p\lambda_i)$ 为正整数。由 (4) 至多为一；内部若有断点，余下的低斜率仍有正亏损，矛盾。亦可在断点直接选取最小赋值的特征值乘积，其指标集合唯一，故相应基本对称系数的整数赋值就是该部分赋值之和。若 $t=1$，这唯一单位特征不可能来自非主处，由 (2) 或幂界可见。此处限制的是指定 $\Gamma_-(\widehat y)$，没有用它作 $y$ 的多项式泛可逆性代入 $y_0$。

## 三　正投影维数全部来自非主剩余头时的第二位

若 $r=0$，由 (3) 记
$$
 S=\{a\in A\otimes_W\operatorname{Frac}(W): aI\subset I\}.
 \qquad \Gamma_-\in pS,\qquad \Gamma_+z\in pI .              \tag{5}
$$
第一项由 $\Gamma_-I\subset pI$；第二项用 $\Gamma_-x=\Gamma_+z$ 于 $V$。$S$ 是同一分式代数中的乘子环，一般大于 $A$。在这一分支两个**完整**周期乘积确实各自在 $pI$，所以存在
$$
 C=\frac{z\Gamma_+}{p}-\left(\frac{\Gamma_-}{p}\right)x\in I
                      \pmod {pI}.                                 \tag{6}
$$
R1787.(4) 中的 Fourier 列、两种 deck 内的各个加项并无此逐项整除结论。一般 $r$ 时只置 $C=(z\Gamma_+-x\Gamma_-)/p\pmod{pI}$；只用共同首根已保证总除法成立。改变整提升 $p^2A$ 对这两个定义均无影响。

取 R1787 §3 的完整转置 $G_\pm,D_\pm$，令 $K=\bar K_\diamond$。对 $j\in J$ 写
$$
 C_j\bmod\mathfrak m_j I_j=c_{x,j}[x]+c_{z,j}[z],\quad
 g_{\pm,j}= G_\pm\bmod\mathfrak m_j,\quad
 d_{\pm,j}= D_\pm\bmod\mathfrak m_j .
$$
因 $pI_j\subset\mathfrak m_j I_j$，这些均已定。R1787 §3 的 $zU_+(\delta)-xU_-(\delta)=0$ 在 $I/p^2I$ 成立恰当 $KC=zG_+-xG_-+\delta(zD_+-xD_-)$ 在 $V$ 成立。投至两个独立生成元得
$$
  -Kc_{x,j}-g_{-,j}=\delta\,d_{-,j},\qquad
   Kc_{z,j}-g_{+,j}=\delta\,d_{+,j}
                    \quad(j\in J).                                \tag{7}
$$
必须有一个 $\delta\in\mathbf F_p$ 同时满足每个 $k_j$ 中的这两个式。尤其
$d_{+,j}(-Kc_{x,j}-g_{-,j})-d_{-,j}(Kc_{z,j}-g_{+,j})=0$；若两条导数都零则两个左端本身都须为零。任一不匹配即为原 whole 上的真实障碍：$V$ 是饱和 whole 的整对偶之约化（R1268.(20–30)、R1787.(5)）。若 $\operatorname{rk}_W I_j=2 f_j$，$V_j\to I_j/\mathfrak m_j I_j$ 是同维满射，(7) 对该处的全部 whole 测试也充分。其它处与不同标量域的共同数字条件仍在，单处的充分性不能扩为全域充分性。

这里的 $G_\pm$ 须用 R1807.(14–15) 的两个完整整 GH 括号、临界槽和全部正则部，改用无限核时有两份同号上尾。在 R1809.(13) 的第二层迹规范，改用真实 $J_\pm^{(2)}$ 后须同步计入其 $\log G+\tau,e_{\rm tr},\mathscr R(1+\theta)$ 项，等价地用 R1787 的原 $\Gamma_\pm,G_\pm$ 计一次。式 (7) 是对这个完整元素作局部线性读数。R1809.(9a) 在对偶端给完全相同的读数：对每个对应的实际 whole 输入 $\Omega$ 选整 pure $Y'$ 满足 $\Omega=\mathsf qY'$，在靶臂以原 $\rho_N^\pm N\zeta_6^{j_0N}$ 取对臂 $a_{pN}(F^L_{Y',\mp})/p$，全和后再除 $p$，再加完整 $G_\star$。两个不同的前驱相差真正 CM 核，返回为零。这里 $Y'$ 不是上文的剩余循环模 $Y$。式 (5) 未给任意剩余前驱 fixed-$P$ 提升，故非主处仍使用上述真整前驱；原正 $p$ 补由 $x,z$ 的真实整格及其配对恢复。可提升处如选择任意 pure 前驱，必须先加 R1809 §3 规定的 $\mathcal L_2(\mathsf H_a\mathsf qY')$。

这次得到对原数值的限制包括非主处的两特征共根、(3–4) 的实际斜率预算，以及 (5–7) 中两真实分量可分别读出时的同一数字检验。尚无指定算术数据给 (7) 的某一非零差，也未证明有关 $I$ 必含非主处。$J=\varnothing$ 时 (3) 没有非主扣减。
