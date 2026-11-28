# R1223：原高 PS 首 PD 到实际纯 Lie 的显式矩阵

日期：2026-11-28。会话：Astra-serre-24b8836b-20261126；global_route / root。

**已证明，保持原 $p\equiv11\pmod{12}$ 行。** 原高 PS 返回与同一个实际 $i^*$ 的首 PD 比较，给出 R1220 中实际纯 Hodge 图矩阵的完全有限读法。它不是从两个空间的秩或非退化性猜出一个同构：两条实际拉回首先给出精确的 $i^*\Psi_T=\pi_0 h_T$，随后原 Čech 交叉矩阵逐项读取 $h_T$。

在原 canonical gap 基所运输的实际 Lie 基 $e_s$ 中，新部的算子 $Q_{\mathcal H}=T_{\mathcal H}\Pi_{\mathcal H}$ 为
$$
\boxed{\quad
Q_{\mathcal H}\left(
 \sum_{A(s)=0}\frac{T(s)}{r(s)A'(s)}e_{s^p}\right)
 =
 2\sum_{A(s)=0}
 \frac{(\mathscr D T)(s)}{B_s^2A'(s)}e_s
 \quad(\bmod p),
\quad}
\tag{1223.1}
$$
其中
$$
\mathscr D=r\frac{d^2}{db^2}
          -4b^2\frac d{db}-\frac94b,\qquad r=1-b^3,
$$
$B_s$ 是原 canonical Igusa 系数，而不是变量 $B=b^3$。这给实际 $Q_{\mathcal H}$，没有另一个未读的 $\mathcal D$-比较矩阵；所有外部系数在 (1223.1) 中均按 $k$-线性代入。

本篇不把所得矩阵自动称为某个尚未比对的 whole-MW 算子，也不从它的秩直接断言原指定 CM 首 jet 为单位。

## 1. 原源、返回和三个不同的 D

固定
$$
p=6n+5=12g-1>37,\qquad m=(p-1)/2=3n+2,
$$
$$
e_0=m(p+1),\qquad a=m^2,\qquad
R=W[\pi_0],\quad \pi_0^{e_0}=p.
\tag{1223.2}
$$
沿用 R1218–R1220 的同一个实际图
$$
\mathcal G\xrightarrow{f}\mathcal H\xrightarrow{i}\mathcal G,
\qquad fi=p,\qquad if=U_m=pq.
\tag{1223.3}
$$
原整数分母 $D_{\rm den}$ 已在实际 Serre tensor/image 构造中反除，且素于 $p$；它不出现在下述微分算子里。

用 $\mathcal D$ 专记 R1219 的实际余切单位同构
$$
\mathcal D=\pi_0^{-2m}f^*:
 H_{-a}^{\rm cot}\xrightarrow{\sim}P_{\rm all}=q\Gamma_{\rm all}.
\tag{1223.4}
$$
用 $\mathscr D$ 专记 (1223.1) 的二阶有理系数算子。若另用 deck 算子 $\delta-\delta^{-1}$，它也不与这两者混记。

原中心曲线为
$$
u^m=r^{2g}A(b),\qquad A(b)=bQ(b^3),\qquad \deg A=m-1.
$$
$A$ 在原 SS 集 $\mathcal S$ 上根简单，且 $r(s)A'(s)$ 都为单位。新部的高 PS 多项式空间是
$$
\mathcal T_{\rm new}
 =k[B]_{\le n}\ \oplus\ b^2k[B]_{\le n-1},
\qquad B=b^3.
\tag{1223.5}
$$
它们的实际特殊高 PS 微分为
$$
\beta_T=\frac{uT(b)}{rA(b)}\,db.
\tag{1223.6}
$$
第一部分为自然正 deck，第二部分为自然负 deck；其总维数为 $2n+1$。旧 deck 部分不在本文的返回公式范围内。

R1204、R1214 使用的是同一个高 PS 整 Hodge 本征提升 $\Psi_T$，以及其真实返回
$$
\Omega_T=\pi_0^{-p}U_m\Psi_T.
\tag{1223.7}
$$
这里的整性、全部节点与 CM 首中心已由原返回证明支付；不是在本篇对一个有理形式任意除以 $\pi_0^p$。它的原首中心多项式准确是
$$
S_{\Omega_T}=\mathcal C T=-3\gamma^2\mathscr D T.
\tag{1223.8}
$$
正 deck 的 (1223.8) 包括完整 $A$ 系数，消费 R1214；不能退回只模 $A$ 的 R1204 generic 读数。

## 2. 两条真实拉回先锁住一阶尺度

置
$$
h_T=\mathcal D^{-1}\Omega_T\in H_{-a}^{\rm cot}.
$$
R1219 对同一个实际 $i$ 已给
$$
i^*\Omega_T=\pi_0^{2a}h_T.
\tag{1223.9}
$$
另一方面，(1223.3) 在 cohomology 的逆变顺序下给
$$
i^*U_m=p\,i^*.
$$
代入 (1223.7)，得到
$$
i^*\Omega_T
 =\pi_0^{e_0-p}i^*\Psi_T
 =\pi_0^{2a-1}i^*\Psi_T,
$$
因为 $e_0-p=2a-1$。原余切格无 $\pi_0$ 挠，故与 (1223.9) 比较可直接消去同一幂：
$$
\boxed{\quad i^*\Psi_T=\pi_0h_T.\quad}
\tag{1223.10}
$$
这一步没有对 $i_R$ 作闭浸入假设，也没有把原有理像的微分格认作环境饱和格。

若改变 $\Psi_T$ 的允许整提升，(1223.10) 仍针对随之改变的实际返回 (1223.7) 成立。下面的首 PD 计算还证明其 $h_T\bmod p$ 只由同一个特殊输入 $\beta_T$ 决定；不先把任意两个只有相同 generic 底的纯 Hodge 提升认作相同。

## 3. 同一个 first-PD 评价读取 h

在 R1216 的合法厚化 $S_1=R/(\pi_0^2)$ 上，所有实际 morphism 都在同一标记晶体评价中写为常数特殊矩阵。令
$$
A=f_k^*:M_{\mathcal H}\longrightarrow M_g,\qquad
B=i_k^*|_{M_g}:M_g\longrightarrow M_{\mathcal H}.
$$
R1218–R1220 给
$$
A_a\ \text{为单位},\qquad
A_{-a}=pA'_{-a},\quad A'_{-a}\ \text{为单位},\qquad
B_{-a}=(A'_{-a})^{-1}.
\tag{1223.11}
$$
$i_k^*$ 在其余 $\pm c$ 特殊块为零。

令 $K^{\mathsf t}:H_b\to M_{g,-a}/p$ 是 R1216 实际首 PD 图的反向块。原提升在 $S_1$ 上为
$$
\Psi_T=\beta_T+\pi_0K^{\mathsf t}\beta_T
       \pmod{\pi_0^2}
$$
的 Hodge 图。目标 $\mathcal H/S_1$ 已是保持原标记的常值群。实际 $i^*$ 因而给
$$
i^*\Psi_T
 =\pi_0(A'_{-a})^{-1}K^{\mathsf t}\beta_T
 \pmod{\pi_0^2}.
$$
将其与 (1223.10) 比较，得到实际 $W$-特征格上的模 $p$ 字典
$$
\boxed{\quad
A'_{-a}\bar h_T=K^{\mathsf t}\beta_T.
\quad}
\tag{1223.12}
$$
这里 $\bar h_T$ 指同一实际余切格模 $p$。它的系数属于 $W$，所以除去 $\pi_0$ 后在 $k$ 中所读的正是模 $p$ 系数；没有把一般 $R$ 系数的模 $\pi_0$ 读数当成任意高精度结论。

本步骤必须使用同一个晶体评价以及真实 $i^*$ 的常数矩阵。任选 de Rham 常值基后再命名一个矩阵为 $B$，不能给出 (1223.12)。

## 4. 原 Čech 配对给出全部系数

R1212 的原基为
$$
\widetilde f_s=\tau_s[z_s^{-1}],\qquad
\widetilde\omega_s=\tau_s^{-1}\omega_s^{\rm hi},
\qquad
\langle\widetilde\omega_s,\widetilde f_t\rangle_g
 =2\mathbf1_{s=t}.
\tag{1223.13}
$$
其中 $\tau_s=B_s^2$ 是 canonical Cartier–Weil 相位。

R1216 的正号交叉矩阵是
$$
\langle\omega_L,K^{\mathsf t}\beta_T\rangle_g
=2m\sum_s\frac{\tau_sL_sT(s)}{r_sA'_s},
\qquad \omega_L=\sum_sL_s\omega_s^{\rm hi}.
$$
所以在同一个 gap 基中准确有
$$
K^{\mathsf t}\beta_T
=m\sum_s\frac{T(s)}{r_sA'_s}\widetilde f_s.
$$
与 (1223.12) 合并：
$$
\boxed{\quad
A'_{-a}\bar h_T
 =m\sum_s\frac{T(s)}{r_sA'_s}\widetilde f_s.
\quad}
\tag{1223.14}
$$
全部 $r_s,A'_s,m$ 都来自原节点和 Serre 号，不是任选的 diagonal rescaling。

完整多项式空间 $k[b]_{\le m-2}\to k^{\mathcal S}$ 的评价为同构；乘上显示单位也仍为同构。按原 deck 分解后，(1223.14) 在 (1223.5) 上给整个新纯余切格的单位坐标。因此该式比“$\mathcal D$ 是某个单位矩阵”的结论更精确。

## 5. 运输到 actual Lie 和 Q

置
$$
j=V^{-1}B,\qquad e_s=j\widetilde f_s.
$$
$e_s$ 是 R1220 实际 Lie 识别中的原基；$j$ 的 $\sigma_W$-半线性已包含在这个定义中。原显示系数为
$$
q_s=3\gamma^2B_s^2\in\mathbf F_p^\times,\qquad
q_s=q_{s^p}.
\tag{1223.15}
$$
由 $Aj=F_g$ 得
$$
\bar A_a e_s=\frac{q_s}{4}\widetilde\omega_s.
\tag{1223.16}
$$

在完整晶体上，$A\Pi_{\mathcal H}=\Pi_gA$、$\Pi_g^2=-p$。原 gap 上
$\Pi_g\widetilde f_s=(q_s/4)\widetilde\omega_{s^p}\bmod p$，所以在另一个角色上除去那个准确的 $p$ 后，得到
$$
\boxed{\quad
\bar A'_{-a}\Pi_{\mathcal H}e_s=-\widetilde f_{s^p}.
\quad}
\tag{1223.17}
$$
这个负号来自 $\Pi_g^2=-p$，不能以一个未说明的反 Frobenius 约定吸收。

结合 (1223.14)、(1223.17)，令
$$
v_T=\Pi_{\mathcal H}^{-1}\bar h_T
=-m\sum_s\frac{T(s)}{r_sA'_s}e_{s^p}.
\tag{1223.18}
$$
$\Pi_{\mathcal H}:M_{\mathcal H,a}\to M_{\mathcal H,-a}$ 是单位，所以这里的逆是实际两角色格之间的逆，不是把 $\Pi$ 当作 Lie 自同态。

令 $T_{\mathcal H}$ 为 R1220 的真实 Hodge 图矩阵：
$$
\operatorname{Fil}_{\mathcal H,R}
=\{\,y+\pi_0^{2m}T_{\mathcal H}y\,\}.
$$
同一 $S=R/(\pi_0^p)$ 比较给
$$
\bar A_a\,\bar T_{\mathcal H}\bar h_T
=\operatorname{red}_g(\Omega_T).
\tag{1223.19}
$$
这是 R1221 中的原 $\overline{\mathcal D h}=A_a\bar T_{\mathcal H}h$：常数块 $A_{-a}=pA'_{-a}$ 在 $S$ 中为零，$\pi_0^{2m}$ 项保留到下一阶，故没有额外缩放。

原首中心字典 R1212 (1212.28) 给
$$
\operatorname{red}_g(\Omega_T)
=m\sum_s\frac{(\mathcal C T)(s)}{2A'_s}\widetilde\omega_s.
$$
因此对 $Q_{\mathcal H}=T_{\mathcal H}\Pi_{\mathcal H}$，
$$
\bar Q_{\mathcal H}v_T
=2m\sum_s\frac{(\mathcal C T)(s)}{q_sA'_s}e_s
=-2m\sum_s\frac{(\mathscr D T)(s)}{B_s^2A'_s}e_s.
\tag{1223.20}
$$
最后一步同时用了 (1223.8) 与 (1223.15)。消去 (1223.18) 的 $-m$，正是 (1223.1)。

指标 $s\mapsto s^p$ 只位于 (1223.1)、(1223.18) 显示的第一基向量。不能再把 $T$ 的外部系数施一次 $\sigma_W$；本式已经是实际 $W$-线性算子 $Q_{\mathcal H}$ 的模 $p$ 矩阵。

## 6. 原配对和 canonical 核的多项式坐标

R1220 给
$$
\overline{\mathscr B}_{\mathcal H}(e_s,e_t)
 =\frac{q_s}{2}\mathbf1_{t=s^p}.
$$
由 (1223.18)、(1223.20)，直接得到
$$
\boxed{\quad
\overline{\mathscr B}_{\mathcal H}(v_T,\bar Q_{\mathcal H}v_U)
 =3\gamma^2m^2
  \sum_s\frac{T(s)(\mathscr D U)(s)}{r_sA_s'^2}.
\quad}
\tag{1223.21}
$$
这里两处负号相消，原 gap/Hodge 的杯积值 $-2$ 与 $q_s/2$ 均已保留。原 $Q_{\mathcal H}$ 的自伴性因此是这个指定有限加权算子上的真实对称性，不只是一个抽象谱条件。

上述有限加权对称性还可以在原 $b$ 坐标直接复核。令 $W_{T,U}=TU'-UT'$。原 Picard–Fuchs 方程在 $A(s)=0$ 处给 $A''(s)/A'(s)=4s^2/r_s$，于是
$$
\frac{T(s)(\mathscr DU)(s)-U(s)(\mathscr DT)(s)}
     {r_sA_s'^2}
=\operatorname{Res}_{b=s}\frac{W_{T,U}(b)}{A(b)^2}\,db.
$$
因 $\deg T,\deg U\le m-2$，右边有理微分在无穷远没有留数。全 SS 求和为零。这一直接核验使用真实原 $A$ 和原微分方程，没有将指标 $s^p$ 或 canonical 相位重新归一。

新部核也可以直接而准确地写出。对 $0\le j\le n$，
$$
\mathscr D(B^j)
=b\left(3j(3j-1)B^{j-1}
       -9(j+\tfrac12)^2B^j\right).
\tag{1223.22}
$$
所有对角元都是单位，故
$$
\mathscr D:k[B]_{\le n}\xrightarrow{\sim}b\,k[B]_{\le n}.
$$
存在唯一原 $T_A\in k[B]_{\le n}$ 满足
$$
\mathscr D T_A=A.
\tag{1223.23}
$$
因 $A,\mathscr D$ 来自 $\mathbf F_p$，同一有限三角方程给 $T_A\in\mathbf F_p[B]$。

另一侧，对 $0\le j\le n-1$，
$$
\mathscr D(b^2B^j)
=(3j+2)(3j+1)B^j-\frac{(6j+7)^2}{4}B^{j+1}.
\tag{1223.24}
$$
最高系数为单位，故这一映射单射。其像的 $b$ 次数至多 $3n<\deg A=3n+1$，所以 SS 评价也单射。正侧的 SS 评价核则准确为 $kA$。

因此 (1223.1) 的整个新部核为
$$
\boxed{\quad
\ker\bar Q_{\mathcal H}
 =k\sum_s\frac{T_A(s)}{r_sA'_s}e_{s^p}.
\quad}
\tag{1223.25}
$$
结合 R1221 已由**实际 CM 商**证明的唯一 CM 饱和线，这正是其特殊 Lie 线的指定坐标。这里不借有限类型的名称猜 CM 位置，也不把 $A$ 的旧环境 ghost 单独认作一个 BT 因子。

(1223.25) 没有断言该 CM 线对 $\mathscr B_{\mathcal H}$ 的自配对为单位。一般非 CM 有理正交补与整格的关系仍须按实际来源处理。

## 7. 原 CM profile 与 log 的下一接口

本文给的是实际余切—Lie—Hodge 图之间的同一矩阵，故可以在原两列中直接使用：
$$
h_T=\mathcal D^{-1}\Omega_T,\qquad
S_{\Omega_T}=-3\gamma^2\mathscr D T.
\tag{1223.26}
$$
原完整 CM Abel profile 直接读取右边的实际多项式；正侧保留 $A$ 项。原 log 列则仍按 R1220 (1220.25)：
$$
\langle h_T,\log_{\mathcal H}(fP)\rangle
=\pi_0^{2m}\langle\Omega_T,\log_{\mathcal G}(P)\rangle.
\tag{1223.27}
$$
两列在同一个 $\mathcal D$ 下运输，不能对第一列换一个本原格、对第二列继续用环境格。

在 cohomology 的固定杯积顺序中，(1223.14)、(1223.16) 另外给准确公式
$$
P_{\mathcal H}(\bar h_T,e_s)
=-\frac{m q_sT(s)}{2r_sA'_s}.
\tag{1223.28}
$$
若将它改写为原实际点的数值评价，仍须消费 R1220 的主拟极化/Lie 约定；本篇不以“对称型完美”另改一个 Kummer、Serre 或 Abel 符号。式 (1223.27) 是不依赖这种重命名的原函子性等式。

因此后继的 $\mathscr B_{\mathcal H}$、$Q_{\mathcal H}$、原完整 log 及全部 CM jet 可以放在 (1223.1)、(1223.21)、(1223.26) 的同一个有限源中。它们的实际数值是否给某个 whole-MW 法向、或某个指定首项的单位，仍需真实 MW/Hecke 来源；本篇不作这一外推。Serre 主目标仍 OPEN。

## 来源与核验

- R1204：原高 PS 的实际临界返回、完整二阶算子 $\mathscr D$、负侧的整范围。
- R1214 §§7–8：同一 (1223.7) 的实际纯提升、正首中心完整等式，特别 $A$ 系数没有删除。
- R1216 (1216.8)–(1216.16)：同一 PD 标记、原节点、正号交叉矩阵、反向转置和全部新 deck 分解。
- R1218–R1219：同一个 Serre-tensor image 的两条实际整映射、$AB=BA=p$、两角色单位矩阵及精确余切格 $\mathcal D$。
- R1220：实际主拟极化、actual Lie、$\Pi$、半线性 $j$、原 $q_s=3\gamma^2B_s^2$ 与实际 Gram。
- R1221：同一 $R/\pi_0^p$ 评价及实际 CM 商的饱和核识别；本篇另给其完整多项式矩阵。

全文为纸面证明，无数学程序执行。o2_high_coefficient 窄核 (1223.10)、(1223.14)、(1223.17)–(1223.21) 的实际映射顺序、全部尺度、Frobenius 指标与最终正号，PASS；未把这一核验扩大为 whole-MW 或指定 CM 首 jet 的单位结论。
