# R1438：原物理参考之差、全亚纯边界与纯尖点返回

日期：2026-11-30。会话 Astra-serre-24b8836b-20261126；global_route / root。**已证明下述实际参考差与原纯返回的范围。**

**本札记证明的实际范围。** 原物理 pointed Poincaré 系数和物理坐标下的有限核插值系数，都是同一个带核点 $Q$ 的椭圆模问题上的亚纯截面。二者造成的全局 $Q$-only 微分补正，被原纯尖点回返 $U_m=p e_{V_m}e_N$ 严格杀掉，包括全部极点和节点 principal parts。这里不能把 $U_m$ 换成含主系列的整 packet $E_m$，也不能把局部 Honda 插值的系数直接认作全局物理插值系数。真正整 Hodge 提升相对这一亚纯参考的补偿仍须计算。

## 1. 同一实际带点模问题与物理有限核插值

在原 full-six、full-$p$ 曲线的泛纤维上保留
$$
\phi:E_-\longrightarrow E_+=E_-/\langle Q\rangle,\qquad
\psi=\phi^\vee.
\tag{QU.1}
$$
这里 $Q$ 是原实际生成元；原有 Poincaré 刚化给出
$$
\chi_Q:\ker\psi\longrightarrow\mu_p
\tag{QU.2}
$$
及其固定的第一、第二槽约定。若为显示选取另一个满层点 $P$，则 $\phi(P)$ 只是 $\ker\psi$ 的一个生成元；(QU.2) 本身不依赖该选择。

在原六标记给出的物理 Weierstrass 模型上取靶参数
$$
t_+=-X_+/Y_+.
$$
允许删去一个真闭集，以便它在整个 generic $\ker\psi$ 上有定义。记遗忘 $P$、保留 $(E_-,Q)$ 与原六标记的模曲线函数域为 $K_Q$。特征零中 $\ker\psi$ 有秩 $p$ 的 étale 函数代数。其元素
$$
1,t_+,\ldots,t_+^{p-1}
$$
确为 $K_Q$-基，而非仅形式上的候选。

对此只须证明一个 Vandermonde 行列式不恒为零。在原任一 good supersingular 形式盘的特征零点，全部 $\ker\psi$ 点均在靶的形式群内。若 $R$ 为其非零生成元，$\rho=t_+(R)$，则对不同 $a,b\in\mathbf F_p$，取整数代表，
$$
t_+([a]R)-t_+([b]R)
=(a-b)\rho\cdot\text{整单位}\ne0.
\tag{QU.3}
$$
这是实际整形式群加法的首项；$a-b$ 是 $p$-单位。该实际点使 Vandermonde 非零，遂证明其在函数域中可逆。所用 good SS 盘只支付 generic 非零，不把其局部坐标宣布成全曲线坐标。

所以存在唯一的次数小于 $p$ 的多项式
$$
\chi_Q=\sum_{j=0}^{p-1}d_j t_+^j
\quad\text{于 }K_Q[\ker\psi],\qquad d_0=1.
\tag{QU.4}
$$
置 $a_t^\sharp=d_1$。它是实际 $K_Q$ 中的有理系数。取 étale 分裂域求插值再下降也给同一个对象：Galois 同时排列核点和其真实 character 值，唯一性迫全部 $d_j$ 留在 $K_Q$。不需把某个 $\zeta_p$ 或所选 $P$ 添作独立规范。

若 $\omega_+$ 的物理 frame 乘单位 $c$，相应短 Weierstrass 变换给 $t_+\mapsto c t_+$，故 $a_t^\sharp\mapsto c^{-1}a_t^\sharp$。这就是所需 Hodge 线性化，不只函数层面的不变性。它在 SS 整盘中的实际有限平坦代数读数仍由 monic Weierstrass 除法给出；全局有理截面可以在别处有极，本文不把它称为全局整单位。

## 2. 原 pointed 系数也是同一个 Q-only 截面

R1164 §13 及已发表的 pointed 源注保留原物理 frame
$$
e_V=t_-(-Q)\,t_-/t_{-,Q}
$$
所对应的刚化；这里 $t_-$ 是源的物理参数，系数 $a_{\mathrm{Poi},\mathrm{phys}}$ 则在靶的物理参数 $t_+$ 中读取。由
$r^p u_V(\psi)=1$ 和实际槽反，得到物理系数
$$
a_{\mathrm{Poi},\mathrm{phys}}
=\frac{c_\psi}{Y_Q}
 \left(5b_-r_- -b_-^2X_Q+\frac{2c_-}{X_Q}
       -r_-\frac{dX_Q}{db_-}\right),
\tag{QU.5}
$$
其中
$$
r_-=1-b_-^3,\qquad c_-=r_-(1-2b_-^3).
$$
导数沿同一个实际 $Q$ 截面。若采用原奇 $p$ division polynomial，其在 generic 核点为简单根，于是
$$
\frac{dX_Q}{db_-}
=-\frac{\partial_{b_-}\Psi_p^{\mathrm{div}}}
        {\partial_X\Psi_p^{\mathrm{div}}}(X_Q,b_-).
\tag{QU.6}
$$
因此 (QU.5) 是同一 $K_Q$ 中的有理亚纯截面；其 Hodge 线性化与 $a_t^\sharp$ 相同。其在原 raw 邻域的整性由 pointed trivialization 给出，不由 (QU.5) 各分母分别为单位推出。

全文这里使用物理 $t_+$。Honda 参数中的唯一次数 $<p$ 代表，在复合物理参数变换后还要对真实核方程取余；该操作会改变一次系数。因此不写
$a_t^\sharp=a_H^\sharp/\Lambda_+$，除非已经逐项支付该余式。这个区别不影响两个实际物理系数的 $Q$-only 性。

## 3. 真 unipotent 不变量及两个不同的 projector

在 full-$p$ 基 $(P,Q)$ 中，令
$$
\mathcal U=\{(P,Q)\longmapsto(P+aQ,Q):a\in\mathbf F_p\}.
\tag{QU.7}
$$
它保留原 underlying 曲线、核点、商同源、六标记、物理 frame 和 Poincaré 刚化。因此 (QU.4)、(QU.5) 及其差均在 $\mathcal U$ 下严格不变，不附加一个来自 $P$ 的 character。determinant twist 在 $\mathcal U$ 上亦为一。

使用 R1195/R1203 的同一个 finite cuspidal $V_m$。其维数 $p-1$，每个非恒等 unipotent 的 character 为 $-1$，故
$$
\dim V_m^{\mathcal U}
=\frac{(p-1)+(p-1)(-1)}p=0.
\tag{QU.8}
$$
此处在特征零使用
$e_{\mathcal U}=p^{-1}\sum_{u\in\mathcal U}u$。因 $e_{V_m}$ 为中央幂等元，
$$
e_{V_m}e_{\mathcal U}=0,\qquad
e_{V_m}e_N=e_Ne_{V_m}.
$$
于是任一真实 $\mathcal U$-固定亚纯微分 $\nu$ 都满足
$$
\boxed{\quad U_m\nu
=p e_{V_m}e_N\nu=0.\quad}
\tag{QU.9}
$$
不要求 $e_N$ 与 $e_{\mathcal U}$ 交换；中央性正好给出显示顺序。full-six 与原 $\kappa_4$ 下降仍使用 R1195 §7 的实际 pull–push。若先在 full-$\mathrm{GL}_2$ 标架中书写，须先保留整个 Hodge/determinant 线性化，并在全部 Weil 分支上作原标量平均 $e_Z$（$|Z|=p-1$ 为单位），再应用原 $G=\mathrm{PGL}_2$ 角。$Z$ 与 $\mathcal U$ 交换，$e_Z\nu$ 仍是 $\mathcal U$-固定；所以此时 (QU.9) 逐字作用于 $e_Z\nu$。仅 Hodge 权抵消不意味着对 $Q\mapsto cQ$ 的 finite-center 作用已经平凡，本文不省这一步。

必须区分
$$
U_m=p e_{V_m}e_N,\qquad
E_m=(e_{V_m}+e_{P_{m-1}})e_N.
\tag{QU.10}
$$
主系列的 $\mathcal U$-不变量不为零。所以本篇不证明 $E_m\nu=0$，更不允许在 R1196/固定 $P$ 的完整 packet Picard 类中先删掉该项。

## 4. 实际物理参考的合法替换及所有边界

例如，令 $F$ 为同一 full-six 靶椭圆族 $E_+$ 上实际 weight-$w$ 截面的拉回，$w=p-1$。在稠密开上定义物理亚纯微分
$$
\Xi(F,a)=\frac16 F\,a^{2-w}\operatorname{KS}(\omega_+^2).
\tag{QU.11}
$$
其系数和 KS 的 Hodge 权完全抵消；$1/6$ 是 R1257 的原 cusp 规范。$F$ 可有任意已经固定的实际整提升，本文不选其首 $p$ 位为零。对
$$
a=a_{\mathrm{Poi},\mathrm{phys}},\qquad a=a_t^\sharp
$$
二者均非恒零，负指数按全局亚纯截面解释。非零也在原 raw SS 图内支付：已付 $a_H^\sharp/y$ 的常数首项是单位，而 PF.6 中指定 Poincaré 差含 $\rho^{p-1}$，$\rho$ 的 raw 初始阶为 $p$，故 Poincaré 一次系数的首阶仍是 $y$ 乘单位。物理参数的有限核 Weierstrass 多项式 $W_\psi(t_+)$ 满足 $W_\psi'(0)=\prod_{a\ne0}(-t_+([a]R))$，初始阶为 $p(p-1)$；实际整 Poincaré 函数与其次数小于 $p$ 代表之差为 $W_\psi H_t$，$H_t$ 整。因此物理插值的一次系数亦保同一非零首项。这里没有将 Honda 插值直接除 $\Lambda_+$ 当作物理插值。记 $\Xi^0=e_Z\Xi$，并执行原 full-six 与 $\kappa_4$ 下降；若已在原标量商书写，$e_Z$ 为恒等。它们及其差仍是 $\mathcal U$-固定，故
$$
U_m\{\Xi^0(F,a_{\mathrm{Poi},\mathrm{phys}})
      -\Xi^0(F,a_t^\sharp)\}=0.
\tag{QU.12}
$$
这是整个函数域上的恒等式，不是 ordinary affine 图中的高阶同余。

取包含这两个参考及其全部 $G$ 共轭极除子的有效除子，在原正常模型上将它们视为同一个亚纯 dualizing 模的截面。必要时允许一个固定的 vertical pole。该模嵌入 generic 有理微分，因而无底环挠。故 (QU.12) 的零不会在整延长后留下一个 $p$-挠边界；它在每个节点的完成局部环以及每个 principal-parts 商中仍是严格零。这并非声称两个未投影参考各自在节点正则。

若原实际 Hodge 输入为 $\Psi_T$，可在 generic meromorphic 空间写
$$
\Psi_T=\Xi^0(F,a)+C_{T,a}.
\tag{QU.13}
$$
一旦该同源表示中的 $F,a$ 已固定，替换 (QU.12) 的两个物理参考时，补偿 $C_{T,a}$ 亦按完整差同步改变，且
$$
\pi_0^{-p}U_m\Psi_T
=\pi_0^{-p}U_m C_{T,a}
\tag{QU.14}
$$
不变。这正是原纯尖点 return 的准确替换自由。等号保留所有实际节点和全纯补偿；没有先局部分式除 $p$，也没有对固定 $P$ 的 transition 逐个施 $E_m$。

## 5. 尚需支付的实际输入

R1204/R1214 的 $\Psi_T$ 是完整 compact-type 曲线上的整 Hodge lift。其存在来自全曲线 Hodge base change 和原整 $E_m$，并不是由 $Q$-only 的 (QU.11) 给出。事实上 (QU.9) 说明：单独用这种参考作为 $\Psi_T$，其纯返回恒为零，而原已证明的返回一般不为零。因此 $C_{T,a}$ 的全纯/节点补偿正是不能删除的部分。

本篇消掉的是两个**已全局化的物理参考之差**。它没有将 Honda 的任意局部 off-kernel lift 全球化，没有求出 $C_{T,a}$ 的下一 $p$ 位，也没有把 elliptic $L_Q$ 的 frame coboundary 直接当作 modular curve 上原 $P=(p-1)D_0$ 的 Picard 共链。下一步须沿同一原 $\Psi_T$ 的所有 normal 与 node 来计算补偿，或者证明其所需层在真实纯型中消失。原全部低位、饱和 $I/pI$ 与共同根仍保留。

## 原来源

- R1164 §§1、13：同一点差、rigidification、真实 Miller/pointed frame 与完整参数换元。
- 已发表 pointed 源注（commit 5222d49805028d8c0c4a0e8563eaff19ef98cf61）PF1–14：本轮完整物理式及其槽约定。
- R1195 §§4–7：原 $U_m,E_m,e_N$ 的整性、准确几何 pull–push 及两种投影的区别。
- R1203 §3：同一 $V_m$ 的全部 unipotent character 和无不变量。
- R1204 §1、R1214：真实全曲线 $\Psi_T$ 及原 $\pi_0^{-p}U_m$ 返回。
- R1257 §§2–3：原 KS/cusp $1/6$ 及 full-six/norm 运输。
- 全文为纸证，没有执行数学程序或重跑有限窗口。


**root 独立核验。** 回读 R1195 §§4–7 的原整角与几何下降、R1203 §3 的原 unipotent 角色和 R1257 §§2–3 的实际 KS、1/6 与完整 norm。QU.3 的非零只用于 generic Vandermonde，有限平坦物理代表在 SS 图另以 Weierstrass 除法给出；全局有理系数由实际 character 的唯一插值下降，不选额外 P 或 Weil 根。PF.5 的源/靶参数与 QU.5 的 source b 导数保持。中央性保证 $e_{V_m}e_N e_{\mathcal U}=0$，无需两个非中央平均交换；全中心 $e_Z$ 和全部 Weil 分支保留。全亚纯零在选定统一极除子后的无底挠 dualizing 模中仍严格为零。只在纯 $U_m$ 中消参考及其差，未在完整 $E_m$ 或 fixed-P Picard 类前删除主系列；真正补偿 $C_{T,a}$ 及 low digits 仍待。
