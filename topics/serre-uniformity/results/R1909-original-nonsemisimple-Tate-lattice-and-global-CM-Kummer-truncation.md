# R1909：原非半单 Tate 格与真实 CM 点的全局 Kummer 截断

2026-12-05，Astra-serre-c19f8e22-20261205。**已证明。**

保持 R1857、R1897、R1904–1905 的同一个真实 $X\in X_1(\mathbf Q)$、原点
$P=(p-1)D_0$、非 CM 简单商 $q_C$、$\beta=q_C(P)$ 和浅三次本位。原始
$\beta$、原 MW 像及实际 CM 商均不另选。记 $K_0=\mathbf Q(\zeta_3)$、
$L=K_0(\sqrt[3]4)$，$[L:\mathbf Q]=6$；在原 $p\equiv11\pmod {12}$ 处
$\sqrt[3]4\in\mathbf Q_p$，故 $L$ 在 $K_0$ 的 $p$ 位分裂。$W$ 是原未分歧系数环，
$k=W/p$。以下全局点的可除性首先指 $L$ 上的指定 $p$ 系数槽，并非在任意局部域中除点。

## 1. 保留完整 canonical 包的实际代数

先用原 $\iota:X_1\to X_4$ 将点运到 canonical 模型。R1257 §3.2–3.3 保留
全部 Weil 配对分支，在 $L$ 上逐个输运 canonical 好 Hecke 对应。惰性算子在
canonical $X_4/\mathbf Q$ 上定义；本文没有将其冒称为 $X_1/\mathbf Q$ 的对应。
原 $\mathcal H$ 是 R1218 同一个 Serre tensor 的实际阿贝尔像 $B_{\rm im}$ 的
所选系数 BT 槽。

取原 $p$ 整系数幂等 $e_\iota$、new 幂等及完整 canonical 好 Hecke 的 CM
剩余幂等 $e_\chi$。在这些实际直因子上令
$$
T_{\mathbf Z_p}=e_\chi e_{\rm new}e_\iota T_pB_{\rm im},\qquad
T=W\otimes_{\mathbf Z_p}T_{\mathbf Z_p}.
$$
原完整 Hecke 整像是
$$
\mathcal A=W[q]/(qH(q^2)),\qquad
H(M)=M^3+puM^2+p^2vM+p^2c,\quad c\in W^\times,
\quad M=q^2,
\tag{1}
$$
因而 $\mathcal A/p=k[q]/q^7$。这里 $q$ 可以是实际好算子的 $W$ 线性组合，不须
它本身在 $X_1/\mathbf Q$ 上定义。

为核 (1) 不是只在 Lie 上的关系，令 $\mathbb T$ 为实际 canonical 好算子在
$T_{\mathbf Z_p}$ 上的有限 $\mathbf Z_p$ 整像。特征零中每个标准 canonical
二维 eigenpacket 的两个 Hodge–Tate 权各一次；故全部 Tate 泛特征在实际 Lie
中出现，反向实际 Lie 泛特征也来自同一个 Tate 包。必须保留固定 $e_\iota$
中的全部共轭及 CM 线；R1905 排除了原剩余角中的其它 $p$ 型。一份
$W[T_N]$ 多项式在 Tate 与 Lie 上的泛核遂完全相同。两个整矩阵像无挠，关系核
在整层也相同。因此 R1268–1269、R1850、R1857 的真实 monogenic Lie 序确为
$W\otimes\mathbb T_\chi$，得到 (1)，没有凭某一个 eigenvalue 换整格。

## 2. 原 Tate 模在完整非半单序上自由

在 $\mathbb T_\chi$ 取一个实际 $p$ 进算子 $t$，其模 $p$ 在 (1) 中为
$q$ 乘单位。它存在，因为剩余域为 $\mathbf F_p$，相对 cotangent 一维，未分歧扩标量后
由 $q$ 生成。$t$ 是真 BT 端态：在每个有限 $p$ 层可由实际好 Hecke 整多项式逼近；
所用完成代数及幂等均为这些实际端态的极限。

R1268 给同一个 $+a$ 特殊晶体槽上的 $\mathcal A$ 正则秩一模。
R1220、R1274 的 $\Pi=F\alpha^{-1}$ 是 $+a\to-a$ 的整单位，与 canonical
好算子相容，故另一个槽也为正则秩一。于是特殊 $[p]$ 的 Dieudonné 模上
$t^6$ 的像维数为二，核阶为 $p^{12}$。

泛纤维 $\ker(t^6)$ 的平坦闭包是有限平坦子群，并在特殊纤维包含于真实
$\ker(t^6)$；因此泛核阶不超过 $p^{12}$。所以在十四维的 $T/p$ 上
$\operatorname {rank}t^6\ge2$。另一方面 $t^7=0\bmod p$，每条 Jordan 块长度至多七。
至少两条长七块已用尽十四维，故恰有两条长七块：
$$
T/p\simeq(\mathcal A/p)^2.
$$
提升两个生成元用 Nakayama 得 $\mathcal A^2\twoheadrightarrow T$，
两边 $W$ 秩同为十四且无挠，故
$$
\boxed{\quad T\simeq\mathcal A^2\quad\hbox{作为实际 Hecke 模}.\quad}
\tag{2}
$$
Galois 作用仍保留在这个模上；(2) 不宣称 Galois 表示是两个平凡拷贝。

## 3. one-p 映射在泛 Tate 格上的准确尺度

R1218 给实际阿贝尔闭子簇 $i_0:B_{\rm im}\hookrightarrow A$ 和
$v_0:A\to B_{\rm im}$；在所选槽令 $f=D^{-1}v_0$，$p\nmid D$，则
$$
if=pq_{V_m},\qquad fi=p.
$$
$i_0$ 只在泛纤维使用闭浸入性：阿贝尔商的 Tate 正合列使 $T_pi$ 本原单射。
没有要求其良模型的特殊延伸仍为闭浸入。

R1220 的同一实际主拟极化准确为
$$
\lambda_H=(i^\vee\lambda_Gi)/p .
$$
$q_{V_m}$ 自伴且 $q_{V_m}i=i$，故在有理 BT 上，随后用 Hom 无挠性，
$$
\lambda_H f
=(i^\vee\lambda_Gi)f/p
=i^\vee\lambda_Gq_{V_m}
=i^\vee\lambda_G .
\tag{3}
$$
$i^\vee$ 在泛 Tate 格上满，两个极化均为整主同构。因此
$$
\boxed{\quad f:T_p\mathcal G\longrightarrow T_p\mathcal H
       \text{ 是本原满射。}\quad}
\tag{4}
$$
Serre tensor 的 $Z\mapsto Z\otimes1$ 在 $e_\iota$ 槽是恒等。(4) 只清除
实际泛 Tate 尺度；不改变 R1219 原余切格的真实 Smith 因子。

## 4. 两个最优阿贝尔商的整 Tate 格

在 $B_{\rm im}$ 上分别除以全部 CM 等型的连通子簇和全部 non-CM 等型的
连通子簇，得到实际最优商 $B_{\rm nc},B_{\rm CM}$。这些连通核由不相交的有理
等型定义，并由 Hecke 保持。取相同系数幂等后，(2) 给
$$
T_{\rm nc}=T/H(q^2)T,\qquad T_{\rm CM}=T/qT.
\tag{5}
$$
确实两个显示的核是对应泛核的饱和交：$\mathcal A/(H(q^2))$ 和
$\mathcal A/(q)$ 都 $W$ 自由。故 (5) 是实际最优商的 Tate 正合列，不只是维数比较。
记
$$
\mathcal A_{\rm nc}=B[q]/(q^2-M),\qquad B=W[M]/H .
$$
则 $T_{\rm nc}$ 在 $\mathcal A_{\rm nc}$ 上自由秩二，
$T_{\rm nc}/p$ 在 $k[q]/q^6$ 上自由秩二。

标准好 Frobenius 的迹、行列式在全部泛特征上分别为原 $a_\ell,\ell$。
由 (2) 可在 $\mathcal A$ 上读它们，模 $(p,q)$ 得原 CM 剩余表示
$\bar\rho_\chi$。R1705、R1905 给其惯性两角
$\omega_2^{h_0},\omega_2^{ph_0}$，其中
$$
h_0=1+(p-1)(p-1)/2.
$$
在 $L_w=\mathbf Q_{p^2}$ 上两角仍非平凡。因此以上各模的全部有限长度
Jordan–Hölder 因子限制到 $G_L$ 后均无平凡因子。特别所有相应子商的 $H^0(L,-)$
为零，所选 MW 完成没有 $p$ 挠。

## 5. 同一个有理点关系同时控制两个 odd 槽

这里必须支付从原 $q_C$ 到 (5) 的实际映射，不能分别为两个 canonical odd 包
另选 MW 标量。令 $\epsilon_C$ 为 $J_1$ 中原一次 $C$ 等型的有理幂等。
R1011 §5 的实际伴随映射 $\operatorname {Res}(q_\pi\circ\iota)$ 的三几何分量
是 $q_\pi\circ\delta^j\circ\iota$；原 $q_C$ 在这个完整 paired block 上为同源，
其它等型在其核中。R1036 §§5–6 (16)–(21) 以 $\delta-\delta^2$ 配对
$\pi$ 与 $\pi\otimes\chi_{-3}$，在两者属同一或不同系数轨道时均给同一完整
paired 支撑。R1224 的一次重数与 R1905 的全部中心嵌入判据使所选
$T_{\rm nc}[1/p]$ 正好是这个完整支撑。

因此在真实 Hom 的有理系数范畴中，设
$D_{\rm nc}=\operatorname {pr}_{\rm nc}f\iota_*$，有
$$
D_{\rm nc}=D_{\rm nc}\epsilon_C=D_C q_C
\tag{6}
$$
对某个 $D_C$ 成立。证明只需在 $\epsilon_CJ_1$ 上用 $q_C$ 的同源逆，然后在
其余等型上用零；两 odd 槽同时在此等式中。其中心三次本位各有两延拓，
合计 Tate 秩十二，恰用尽 (5) 的全部非 CM 秩。

由 (6)，任何真实原像中的关系 $a\beta=p^j Z$ 都在运输后的
$B_{\rm nc}(L)\otimes\mathbf Q_p$ 成立。先清同源分母，再用 §4 所选完成没有
$p$ 挠，便在 MW 的 $p$ 完成中得到同一关系；不能把同源逆直接当整态射。
全部系数在原 $W$ 完成内运算，$Z$ 始终来自实际 $J_1(\mathbf Q)$ 的完成。

## 6. 最初的全局 Kummer 截断

令 $P_H=e_\chi e_{\rm new}e_\iota f(\iota_*P\otimes1)$，
$\kappa_H$ 为其真全局 Kummer 类。R1908 (6) 与 (6) 说明
$$
q^j\kappa_H|_{\rm nc}=0\quad\hbox{于 }H^1(L,T_{\rm nc}/p),
\quad
j=\begin{cases}2&s=1,\\4&s=2.\end{cases}
$$
置 $U=T_{\rm nc}/p$。乘 $q^j$ 给
$U/q^{6-j}U\simeq q^jU$，后者嵌入 $U$ 在 $H^1$ 上仍单，因为余商没有
$G_L$ 不变量。因此
$$
\boxed{\quad
\kappa_H\bmod(p,q^4)=0\ (s=1),\qquad
\kappa_H\bmod(p,q^2)=0\ (s=2).
\quad}
\tag{7}
$$
这些模本来就是 $T$ 的同一商，所以没有在两张不同 Tate 格之间暗换 Kummer 类。
投到 $q=0$ 即得原 CM 最优商点在所选全局完成中可被 $p$ 除。

## 7. 全部真实有理点格给出的更强 conductor 商

(7) 还没有使用全部原像的除法。沿 R1904–1905 记
$$
V=L(G_{\rm im}^0),\qquad B\subset V\subset\pi^{-2}\mathcal O .
$$
此处 $V$ 是未经整闭包的真实 MW 系数格。$p^2V\subset B$，令
$$
I=p^2V/p^2B\subset B/p^2B,\qquad
J=(B:V)=\{b\in B:bV\subset B\}.
\tag{8}
$$
对每个 $a\in p^2V$，有真实的 $a\beta=p^2Z$。§5 将它传到
$B_{\rm nc}$，故乘 $a$ 后 $\kappa_H$ 在 $T_{\rm nc}/p^2$ 中为零。

取 $I$ 的有限组生成元 $a_1,\ldots,a_r$。因
$\operatorname {Ann}_B(I)=J$，且 $\mathcal A_{\rm nc}$ 在 $B$ 上自由、
$T_{\rm nc}$ 在 $\mathcal A_{\rm nc}$ 上自由，有 Galois 等变单射
$$
T_{\rm nc}/JT_{\rm nc}\ \longrightarrow\
        (T_{\rm nc}/p^2)^r,\qquad x\longmapsto(a_i x)_i.
\tag{9}
$$
它的余核仍只有 §4 那些非平凡剩余因子，故在 $H^1(L,-)$ 上仍单。
由所有原除法关系，得到
$$
\boxed{\qquad
\kappa_H=0\quad\hbox{于 }H^1(L,T_{\rm nc}/JT_{\rm nc}).
\qquad}
\tag{10}
$$
$J$ 是这些原乘法除法所给共同 annihilator 的准确值。本文没有声称
Kummer 类在任何更大商上都必非零。

所有可能 $V$ 的完整表为
$$
\begin{array}{c|c|c|c}
V&J&B/J&\mathcal A_{\rm nc}/J\\ \hline
B&B&0&0\\
\mathcal O&\pi^2\mathcal O&k&k[q]/q^2\\
\pi^{-1}\mathcal O&\pi^3\mathcal O&
  k[M]/M^2&k[q]/q^4\\
\pi^{-2}\mathcal O&\pi^4\mathcal O&
  (W/p^2)[M]/(pM,M^2)&(W/p^2)[q]/(pq^2,q^4)\\
\lambda_XB,\ v_\pi\lambda_X=-2&bB&
  W/p^2&(W/p^2)[q]/(q^2-p\mathfrak a).
\end{array}
\tag{11}
$$
末行 $b=\lambda_X^{-1}\in B$，$\mathfrak a\in k$，$M$ 在 $B/bB$ 中为
$p\mathfrak a$。

核表的方法如下。$B$ 在 $\mathcal O$ 中的 conductor 是 $\pi^2\mathcal O$，
故前三个非零极大格的 conductor 依次乘 $\pi^0,\pi,\pi^2$。
$\pi^4\mathcal O$ 在 $B$ 中由 $M^2,pM,p^2$ 生成，给第四行。
末行 $(B:\lambda_XB)=bB$；$v_\pi b=2$，乘 $b$ 的行列式使 $B/bB$ 的
$W$ 长度为二。$p/b$ 的赋值为一而不属于 $B$，所以 $p\notin bB$，
自然的 $W\to B/bB$ 是 $W/p^2$ 同构。$M$ 非单位且模 $p$ 为零，
遂有 $M=p\mathfrak a$。并且
$$
\mathfrak a=0
\Longleftrightarrow bB=MB
\Longleftrightarrow M\lambda_X\in B.
\tag{12}
$$
这个最后条件也有 R1908 (15) 的真实负前驱读数，而非自由变量。

## 8. 与原最优 theta–Heegner 点的实际比较

在 canonical $J_4$ 上取同一 $\theta$ 的最优 CM 商 $A_\theta^{\rm opt}$，
即除以全部其它等型的连通核。其 Tate 映射本来满。另一方面，(4) 后接
(5) 的 CM 最优商也满。R575、R616、R1221 §4 给固定 $e_\iota$、new
槽的唯一 CM Hodge 线。对于原剩余 CM 极大理想的全部系数嵌入，
R1905 的 split Frobenius 与 Savitt 惯性判据同样适用；该判据并未以
non-CM 为前提。故两条满射保留的是同一个 CM 泛特征和同一指定本位，
没有另一个 CM 等型混入。

两条从 $T_pJ_4$ 出发的所选满射有相同泛核；两整核又都是饱和子格，
所以整核相等。由此得到与实际源映射相容的整 Tate 同构。
也可在有理同源范畴先分解到同一个一次 CM 简单商，再由这两条满射
核定比较同源在指定本位为单位。将同一 $J_4$ 点的 Kummer 施于这个整同构，
(10) 投到 $q=0$ 后正是原最优 $\theta$ 点的全局可除性。

令 $P_{\theta,\beta}$ 为原 $P$ 在这个最优商的像。在上述指定本位，
(11) 迫下列全局可除阶：
$$
\begin{array}{c|c}
\text{真实原格 }V&\text{已强制的可除性}\\ \hline
B&\text{本条不添}\\
\mathcal O&p\\
\pi^{-1}\mathcal O&p\\
\pi^{-2}\mathcal O&p^2\\
\lambda_XB,\ M\lambda_X\in B&p^2\\
\lambda_XB,\ M\lambda_X\notin B&p .
\end{array}
\tag{13}
$$
这是因为 $H(0)=p^2c$，而各 $J$ 的 CM 值理想分别容许 (11)
向 $T_{\rm CM}/p^e$ 的显示商。特别 $s=2$ 的最大格无条件给 $p^2$
可除；不能只依指定 $\lambda_X$ 是否对齐来决定该最大格。

R616 的 $3(p-1)$ 是 $p$ 单位，所以 (13) 同样适用于原最优商的
真正 $[c_1-c_0]$ Heegner 点。它只针对所选本位，不声称所有 $p$ 本位
同时可除，也不把非最优旧文献中任意缩放的点叫作本原点。若回到原
$X_1$ 的真正 $\mathbf Q$ 稳定 theta 扭与该本位，$[L:\mathbf Q]=6$
为 $p$ 单位，restriction–corestriction 使相应 Kummer 零从 $L$ 降至
$\mathbf Q$。不对非 $\mathbf Q$ 稳定的单个标签强行作此下降。

## 9. 原 X 的二位关系

当 $s=2$ 时，$b=\lambda_X^{-1}\in B$。取其任一实际完整 even 提升
$\widetilde b$，CM 值 $b_{\rm CM}\bmod p^2$ 与提升无关，因为差在
$H(0)W=p^2W$。真实等式 $\beta=bP_X$ 经 §5 保留于非 CM 商。
又因 $H(0)=0\bmod p^2$，存在同一源的
$T_{\rm nc}/p^2\to T_{\rm CM}/p^2$。所以还得到
$$
P_{\theta,\beta}\equiv
 b_{\rm CM}P_{\theta,X}\pmod {p^2}
\tag{14}
$$
于原最优 CM 商的指定全局完成。(14) 不自行断言任一边模 $p^2$ 非零；
若要从中产生一个非零严格 Selmer 类，还须支付原点的准确全局非可除阶
及原局部本原商的尺度。

## 范围

(10)–(14) 只使用同一原实际有理点格、实际阿贝尔像、完整非半单 Hecke 序和
最优 CM 商。它们使原 MW 指数约束成为指定全局 CM 点的可除条件。
目前没有证明这些原 theta–Heegner 点在所需全素数范围内不满足该条件，
因此未排除原全部浅三次点，更未得到所有非 CM 曲线的绝对异常素数界。

来源：R1011 §5、R1036 §§5–6、R1224 的原 paired 简单商与一次重数；
R1218–1221、R1274 的真实模型、极化和完整 CM 槽；
R1257 的 canonical 对应与原 $\iota$ 输运；
R1268–1269、R1850、R1857 的原整序；
R1897、R1904–1905、R1908 的真实 MW 系数格和除法。
上述新 Tate 自由性、饱和核、全局 Kummer 截断及全部 conductor 商均已在文中证明。
全文为纸面证明，没有运行数学程序或增加数值探针。
