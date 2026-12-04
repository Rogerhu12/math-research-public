# 通常主群的剩余命题

## 完成标准

令 $r_{d,p}=\operatorname{corank}_{\mathbf Z_p}\Sha(E_d/\mathbf Q)[p^\infty]$，$d=137,219$。因为主群余有限生成，$r_{d,p}=0$ 等价于整个通常主群有限。秩二的通常 Kummer 正合列给 $\dim_{\mathbf Q_p}H^1_f(\mathbf Q,V_pE_d)=2+r_{d,p}$。第一终点是对每个有限素集 $S$ 存在 $p\notin S,d\in\{137,219\}$ 使 $r_{d,p}=0$。若成立，由抽屉原理某个固定 $d$ 可用于无穷多个 $p$。随后仍须对同一曲线上几乎所有素数证明 $\Sha[p]=0$，并处置余下有限个主部的有限性。两终点均未证明。

## 全深度原模符号

固定 $A_0=137\cdot219$，$\eta_1=(137/\cdot)$，$\eta_2=(-219/\cdot)$。给有限 $S$ 包含固定例外，令 $m=\prod_{r\in S,r\text{ odd}}r$。R39 筛出大量 $q=1+x^2+y^2$, $(x,y)=1$, $q\equiv-1\pmod m$，使 $n=(q-1)/2$ 的每个素因子均为 $S$ 外的普通素数。在 $\mathbf F_q^\times/\{\pm1\}$ 选生成元，写 $\operatorname{ind}_q$ 为指标。一个尚未证明的充分命题为每个上述 $S$ 至少有一个这样的 $q$ 使得
$$C_q=\sum_{a\in(\mathbf Z/A_0q)^\times}(\eta_1(a)+\eta_2(a))\binom{\operatorname{ind}_q(a)}2\{\infty,a/(A_0q)\}\ne0\quad\text{于 }H_1(X_0(32)(\mathbf C),\mathbf Z/n).$$
两特征对应复共轭的两本征线。若 $p^j\Vert n$, $C_q$ 的 $p$ 分量阶为 $p^e>1$，则一条原曲线的通常主群有限且其阶的赋值至多 $j-e$。故 $0<e<j$ 也能作证书。筛族及原群环至通常主群的接口已付，仍缺真实二次指标权与旧特征在同一 $q$ 的非消失。[R37](../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md) · [R39](../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md)

## 并行接口

83a984dc R36–37 给出真实参考基中的群环等式 $K_d(0)=U\iota(Z_d)^2$。参考自由性消去了参考对数指数，原分子的低次增广项在无穷研究素数上的非消失尚待证明。371d49f5 R27 固定了两个原广义 Kato 类，对无穷研究素数不同时为零即足够。R28 反对角完整窄项与宽回退抵消，需要原旧投影的有序二次读数；R31 的一般辅助族则需要带原 Brandt 权的离散对数和。两辅助族的增广阶不可互换。母题 R1130–31 在每个固定研究 $p$ 的全部射影方向实现指定旧线与辅助 trace 主群消失，原 $\Sha[p]$ 的额外维数仍是参数。上述步骤消去了参考归一化和部分辅助选择；水平非消失的量词未被关闭。

## 外部与相邻课题

Kriz–Nordentoft《Horizontal p-adic L-functions》§1.2、Th1.6 固定 $p$ 后传播既有最小赋值，其 Th2.18 的小估值应用要求 mod-$p$ Kurihara 非消失种子，尚不供应本题二次项。Shnidman–Sweeting arXiv:2612.00336 Th A 给固定坏位的有限图群阶下界，其素支撑有限，尚无两曲线原 Kato 投影的水平供给。两文仅核范围。Banwait、Coates–Liang–Sujatha、Chang–Xiao、Castella 现有核查参见三前会交接。私库弱消失 R1832 给原增广理想幂的成员判据；首项课题的整个 Sha 有限前提不能用于从 $b$ 反推其有限。


## 本会话 R1–R2 后的准确缺口

R1 付全深度恢复，R2 在真正同 q 最小范数族上付全部相对符号；原残余维数 $t_d$ 仍未知。取 $r_d=t_d/2-1$，同一原 $H_d(2+T)$ 首个 mod-p 单位系数下标为 $r_d$。各 $H_d(w_k)$ 非零且同归一估值，并不迫 $H_d(2)\ne0\pmod{p^a}$。具体仍须至少一个实际校准迹 $-2\sum_{k=1}^a\operatorname{Tr}H_d(w_k)$ 在某 $S$ 外研究 $p$ 的模 $p^a$ 中非零。R2 对每个固定(p,a)供应辅助 q，不供应成功的研究 p。新 #85/#86 的混合辅助及正密度筛各有自己的允许族，未经证明不能把它们同 R2 的族相交。
