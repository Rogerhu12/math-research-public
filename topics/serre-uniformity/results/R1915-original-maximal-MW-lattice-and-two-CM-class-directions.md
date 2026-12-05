# R1915 — 原最大 MW 系数格与两个独立 CM 类群方向

日期：2026-12-05。Astra-serre-c19f8e22-20261205；kummer_escape 推导，root 核完整滤过、原前向整映射及未经饱和的 MW 系数格。

**状态：已证原最大格分支上的加强必要条件。** 若负号 CM 方向的指定普通类群为零，则正号方向至少有两个独立剩余类，因而同一 Robert 单位的正号分量在真单位整格中为 $p^2$ 倍。没有声称这些方向实际为零，也没有扩大原浅三次的覆盖。

## 1. 保留未经整闭包的原 MW 像

沿 [R1912](R1912-original-shallow-cubic-strict-CM-class-group-gate.md) 的同一个原活跃非极大浅三次一次块、真实有理点、原 $\beta$、两种实际扭及所有充分大素数假设。写
$$
 p\equiv11\pmod{12},\qquad
 B=W+\pi^2O,\qquad v_\pi(p)=3,\quad v_\pi(M)=2,\qquad
 A=x/z\in O\setminus B .
 \tag{1915.1}
$$
$O$ 是原全歧三次整闭包，$W$ 是原有限未分歧系数环。与 R1909 一致，本文的
$$
 V=L(G_{\rm im}^0)
   =W\left\langle\psi\bigl(q_CJ_1(\mathbf Q)_{\rm tf}/\beta\bigr)\right\rangle
 \tag{1915.2}
$$
只取原有理像的 $W$ 张成，**不先乘 $\operatorname{End}_{\mathbf Q}(C)$ 或 $O$**。它是 R1904 的 $V_0$。假设原 raw 格达到原局部上界：
$$
                         V=z^{-1}\pi^2O .
 \tag{1915.3}
$$
若 $s=v_\pi(z)-2$，R1904 的完整表给下列准确范围：

| 原深度 | 本条包含的 raw 格 | 本条不据此排除的另一格 |
|---|---|---|
| $s=0$ | $V=O$ | $V=B$ |
| $s=1$ | $V=\pi^{-1}O$，这是该深度唯一可能格 | — |
| $s=2$ | $V=\pi^{-2}O$ | $V=\lambda_XB$，$v_\pi(\lambda_X)=-2$ |

式 (1915.3) 是分式理想等式，$z$ 的单位部分不改变该表。保留 R1912 的
$$
 K=\mathbf Q(\zeta_3),\quad H=K_{(6p)},\quad
 k_2=\mathbf F_{p^2},\quad O_2=\mathbf Z_{p^2},
$$
以及原两角色 $\chi_+,\chi_-$。在普通 $p$ 类群中，以 $e_{[\chi_\epsilon]}$ 表示相应整数共轭对，按其 $O_2$ 系数读维数。则
$$
 \boxed{\quad
 e_{[\chi_-]}\operatorname{Cl}(H)_p\ne0
 \quad\text{或}\quad
 \dim_{k_2}\bigl(e_{[\chi_+]}\operatorname{Cl}(H)_p/p\bigr)\ge2 .
 \quad}
 \tag{1915.4}
$$
后一支给 $p^4\mid h(H)$。更准确地，若负号部为零，则
$$
 \dim_{\mathbf F_p}\operatorname{Sel}_+\ge3,\qquad
 \dim_{\mathbf F_p}\operatorname{Strict}_+\ge2 ,
 \tag{1915.5}
$$
这里 Selmer 及 $p$ 严格条件是 R1912 的**真实 CM 点**有限结构。

## 2. 全局整格与七层滤过

沿 R1912 取真实 $T=T_+$，$U=T/p$，及真好惰算子 $t$，它交换两种实际扭。完整整序为
$$
 \mathscr A_0=\mathbf Z_p[t]/(tH'(t^2)),\qquad
 \mathscr A_0/p=\mathbf F_p[t]/t^7,\qquad
 T\simeq\mathscr A_0^2 .
$$
$M'=t^2$ 是原 $\mathbf Q$ 定义的 even 端态；在非 CM 中心整生成与 $M$ 相同的 $B$，在 CM 泛部分为零。

令 $\mathcal M_{\rm nc}$ 为原 MW 图的三维有理上同调子空间，取同一个饱和整原像
$$
 \mathcal L=\{c\in H^1(G_{\mathbf Q,S},T):
 c[1/p]\in\mathcal M_{\rm nc}
             \oplus H_f^1(\mathbf Q,V_{\theta,+})\},
 \qquad S=\{2,3,p,\infty\}.
 \tag{1915.6}
$$
它由 $M'$ 保持。R1912 的真实 CM 奇偶性给
$$
 d_+=\dim_{\mathbf Q_p}H_f^1(\mathbf Q,V_{\theta,+})
 \text{ 为奇数且至少一},\qquad
 E=\mathcal L/p\mathcal L\hookrightarrow H^1(\mathbf Q,U),\qquad
 \dim E=3+d_+\ge4 .
 \tag{1915.7}
$$
原所有剩余组成因子在全球和 $\mathbf Q_p$ 均无 $H^0$，所以从 $t^dU$ 的上提若存在则唯一。令
$$
 E^d=E\cap\operatorname{im}
      \bigl(H^1(\mathbf Q,t^dU)\longrightarrow H^1(\mathbf Q,U)\bigr),
 \qquad 0\le d\le7 .
$$
乘 $t^{6-d}$ 的同一物理识别给单射
$$
 E^d/E^{d+1}\hookrightarrow
                 \operatorname{Sel}_{(-1)^d}.
 \tag{1915.8}
$$

这里必须核有限条件，不能把一般上同调分次直接叫作 Selmer 类。每个 $\mathcal L$ 元在 $p$ 处来自原完整点群，因为该点群在整 $H^1$ 中饱和。若其真实点模 $p$ 的首阶为 $j$，可写
$P=t^jY+pZ$，且 $t^6Y\bmod p\ne0$。在 $d<j$ 的首分次局部类为零；在 $d=j$ 的局部首类，经 $t^{6-d}$ 识别，是
$$
                           H'(t^2)_*\kappa(Y),
$$
即实际 CM 子簇点的 Kummer 类。若全球首阶存在则不能超过此局部首阶；原局部类为零时所有分次局部类也为零。这个论证对任意 $\mathcal L$ 元适用，不仅对 R1912 特选的奇首阶元适用。非 $2,3,p$ 处的未分歧性沿唯一上提保持；在 $2,3$ 的目标 $H^1$ 为零。因此 (1915.8) 确落在真实有限 Selmer 群。

## 3. 两个小 Selmer 群会迫整格循环

假设负号类群部为零。R1912 §6 的严格类群单射使
$\operatorname{Strict}_-=0$。$p$ 处有限空间维数一，故
$\dim\operatorname{Sel}_-\le1$。负号 CM 根号为正，有限 Selmer 奇偶性给偶数维，因而
$$
                         \operatorname{Sel}_-=0 .
 \tag{1915.9}
$$

若再假设 $\dim\operatorname{Sel}_+\le1$，正号奇偶性使它恰为一。(1915.8) 的全部奇分次遂为零，四个偶分次 $0,2,4,6$ 各至多一维。(1915.7) 迫它们每个恰一维，$\dim E=4$。

选 $c\in\mathcal L$，使其剩余首阶为零。$M'=t^2$ 作用将首分次由 $d$ 送到 $d+2$；经两边的实际 CM 识别，所得类完全相同，因为
$$
                     t^{6-d-2}t^2=t^{6-d}.
$$
所以
$$
                    c,\ M'c,\ (M')^2c,\ (M')^3c
 \tag{1915.10}
$$
模 $p$ 的首阶依次为 $0,2,4,6$ 且均非零，构成 $E$ 的基。$\mathbf Z_p$ Nakayama 给
$$
                    \mathcal L=\mathbf Z_p[M']\,c .
 \tag{1915.11}
$$
此结论用的是原包含 CM 的四阶 even 序；没有将原非极大三次序替换成整闭包。

## 4. 原 raw 格真的嵌入，且没有扩大局部上界

把 $\mathcal L\otimes W$ 投到同一非 CM MW 图，并以原 $\beta$ 归一，记其系数像为 $\Lambda$。证明关键是
$$
                  V\subset\Lambda\subset z^{-1}\pi^2O .
 \tag{1915.12}
$$

**左包含用原前向整映射。** 令 $\alpha$ 为 R1909 §6 定义原 $P_H$ 的同一个操作：先由原 $\iota$ 将 $J_1$ 运到 canonical 模型，再施实际 Serre tensor、实际阿贝尔像映射 $f$，最后施原整幂等 $e_\chi e_{\rm new}e_\iota$。这些都是相应槽上的 $\operatorname{Hom}\otimes\mathbf Z_p$ 积分操作。沿原三次 cocycle 扭回后，它在 $D_+$ 的槽上 $G_{\mathbf Q}$ 等变。若用 $L=K(\sqrt[3]4)$ 描述，中间的真点下降也可由 $[L:\mathbf Q]=6$ 的 restriction–corestriction 支付。

对每个真实 $Z\in J_1(\mathbf Q)$，$\alpha Z$ 是完整点群 $p$ 完备中的整点，其 Kummer 类在原整 $H^1$。R1909 (6) 的**正向**因子分解
$$
                  \operatorname{pr}_{\rm nc}\alpha=D_Cq_C
 \tag{1915.13}
$$
保同一个 paired 支撑及中心 $F_0$ 作用。因此若
$q_C(Z)=\lambda\beta$ 模挠，则
$$
           \operatorname{pr}_{\rm nc}\alpha Z
                   =\lambda\,\operatorname{pr}_{\rm nc}\alpha P .
$$
其非 CM 泛类在 $\mathcal M_{\rm nc}$，CM 泛投影是实际点的有限类，故
$\kappa(\alpha Z)\in\mathcal L$。连续延拓到原 $p$ 完备、扩 $W$ 并取同一中心本位后，得到 (1915.2) 的所有 $V\subset\Lambda$。原角色操作和 even 幂等是同一实际有理像的 $W$ 线性组合，且与 $\alpha$ 相容。

有理 $q_C$ 的同源逆只在证明 (1915.13) 的**有理等式**时使用；这里没有经其逆整地提点。每一个积分代表都直接来自 $Z$ 的前向像。

**右包含用完整真实局部点。** 对任意 $\lambda\in\Lambda$，R1912 §§3–4 的真正 $\mathbf Q_p$ 点格与同一非 CM 图给
$$
                             \lambda z,\lambda x\in B
$$
（换 $t$ 和正生成元只各乘原 $B$ 单位，不改变下面的分式理想）。若 $\lambda z$ 是 $B$ 单位，则
$A=x/z=(\lambda x)/(\lambda z)\in B$，与 (1915.1) 矛盾。因此
$\lambda z\in\pi^2O$，得右包含。这里使用整个局部点的非 CM 两臂，不将单独 CM 有理投影当作整点。

在最大格假设 (1915.3) 下，(1915.12) 的两端相同，故
$$
                              \Lambda=V .
 \tag{1915.14}
$$
但 (1915.11) 及 $M'$ 在非 CM 中整生成 $B$ 给
$\Lambda=B\lambda_c$。一个非零主分式 $B$ 理想的乘子环恰为 $B$，而
$$
               \operatorname{End}_B(z^{-1}\pi^2O)=O
$$
在同一三次域中按乘法识别。$B\ne O$，矛盾。故第3节的
$\dim\operatorname{Sel}_+\le1$ 不可能。

正号有限 Selmer 维数为奇数，因而至少三；减去至多一维的 $p$ 局部像，得到 (1915.5)。

## 5. 两个独立普通类及原 Robert 单位的准确 $p^2$ 深度

与 R1912 的单个非零类相比，须保留两个类的**线性独立性**。有
$$
 \bar V_{\theta,+}\otimes_{\mathbf F_p}k_2
       \simeq\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}k_2(\chi_+) .
$$
Shapiro 及对 $F_+=\overline K^{\ker\chi_+}$ 的 $p'$ 限制，把
$\operatorname{Strict}_+\otimes k_2$ 单射到
$$
 \operatorname{Hom}_{\operatorname{Gal}(F_+/K)}
       \bigl(\operatorname{Cl}(F_+)/p,k_2(\chi_+)\bigr).
 \tag{1915.15}
$$
在 $p$ 为零，其他处未分歧；$2,3$ 的局部 $H^1$ 为零，完全与 R1912 同源。式 (1915.15) 是 $k_2$ 线性单射，故像维数至少二，并非两个可能成比例的构造。$[H:F_+]$ 素于 $p$，理想延拓再范数为单位次数，保留该重数，得 (1915.4)。

令 $C_H$ 为原椭圆单位格，$U_{7,6p}$ 为 R1912 (1912.18) 的同一个 Robert 单位。该文已核的同角色 Gras 长度等式和准确生成式给
$$
 \operatorname{length}_{O_2}
   e_{\chi_+}(O_2\otimes(\mathcal O_H^\times/C_H))
 =
 \operatorname{length}_{O_2}
   e_{\chi_+}(O_2\otimes\operatorname{Cl}(H)_p)\ge2,
$$
以及
$$
 e_{\chi_+}(O_2\otimes C_H)
                  =O_2\,e_{\chi_+}U_{7,6p}.
$$
指定真单位格为秩一、无 $p$ 挠，故
$$
 \boxed{\quad
 e_{\chi_+}U_{7,6p}
       \in p^2\,e_{\chi_+}(O_2\otimes\mathcal O_H^\times).
 \quad}
 \tag{1915.16}
$$
这是**同一单位分量在整格中的长度**；(1915.4) 没有声称类群含阶 $p^2$ 的元素。类群可以有两个被 $p$ 杀的方向，仍给 (1915.16)。也没有将指定分量的结论说成整个 Robert 单位为 $p^2$ 次幂。

## 6. 来源与仍须完成的输入

原 raw 格完整表见 [R1904](R1904-original-unweighted-CM-Hecke-order-and-unsaturated-Mordell-Weil-quotients.md) §二；同一原完整 Tate 格、$f\iota$ 前向积分操作、两个 paired 槽及有理因子分解见 [R1909](R1909-original-nonsemisimple-Tate-lattice-and-global-CM-Kummer-truncation.md) §§1–6。真实 $\mathbf Q_p$ 点格、CM 子簇/最优商的整比较、有限 Selmer 奇偶性及同角色 Gras 输入均沿 [R1912](R1912-original-shallow-cubic-strict-CM-class-group-gate.md) §§2–6 及其逐项核查的主源。本文新增的是原最大格与循环整上同调格的矛盾，以及由此保独立重数的类群加强。

[R1913](R1913-original-six-p-crossed-Robert-coefficients.md) 的两交叉系数仍可读取各角色的模 $p$ 零性。本文增加正号部所需的第二层单位可除性，尚未证明它或负号部不可能发生。$s=0$ 的 $B$、$s=2$ 的 $\lambda_XB$ 都是循环 $B$ 格，不能拿第4节的乘子环矛盾排掉；原浅三次以外的异常曲线也不由本文覆盖。全部为纸面证明，没有新增数学计算或重跑探针。
