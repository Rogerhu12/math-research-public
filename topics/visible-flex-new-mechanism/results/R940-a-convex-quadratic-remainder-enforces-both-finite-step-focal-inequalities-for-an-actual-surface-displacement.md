# R940：一个凸二次余量使真实仿射六迹增量满足有限步双号焦条件

**状态：已证明。** 这是实际有限步的充分条件，不是把线性化焦条件当作非线性条件。它只支付所考察位置的双号焦不等式；全局嵌入、两点法球与未采点控制仍须分别完成。

## 1. 当前正交框架和实际变化

在一个正则 $C^2$ 曲面的材料点，作常数线性材料变换，使当前第一基本形式为 $I$。记两单位切向量组成的矩阵为 $T\in\mathbb R^{3\times2}$，单位法向量为 $n$。当前坐标的 Christoffel 系数记为 $\Gamma^k_{ij}$，第二基本形式取
$$
 F_{ij}-\Gamma^k_{ij}F_k=B_{ij}n.
$$
改变整个真实六迹为 $F+\Delta F$，而非只给一个形式上的参数导数。写
$$
 \Delta T=TA+nb^T,\qquad
 D_{ij}=\Delta F_{ij}-\Gamma^k_{ij}\Delta F_k,\qquad
 L_{ij}=n\cdot D_{ij}.                                  \tag{1}
$$
这里 $A$ 是 $2\times2$ 矩阵，$b\in\mathbb R^2$，$D$ 是取值于 $\mathbb R^3$ 的对称二张量。设
$$
 \|A\|_{\rm op}\le a_0<1,\quad
 d=\|D\|_F,\quad k=\|B\|_{\rm op}.
$$
张量的 Frobenius 范数包含两次混合槽：
$$
 d^2=|D_{11}|^2+2|D_{12}|^2+|D_{22}|^2.                 \tag{2}
$$

令 $v=(I+A)^{-T}b$。因为 $I+tA$ 在 $0\le t\le1$ 上可逆，定向不改变，新的单位法向量和度量恰为
$$
 n'=\frac{n-Tv}{\sqrt{1+|v|^2}},\qquad
 G'=I+A+A^T+A^TA+bb^T.                                 \tag{3}
$$
新的二形也有精确公式
$$
 B'=\frac{B}{\sqrt{1+|v|^2}}+n'\cdot D.                 \tag{4}
$$
证明(4)时可以继续减去旧的 $\Gamma^k_{ij}(F_k+\Delta F_k)$，因为它是新曲面的切向量，和 $n'$ 内积为零。因此不需要先求新连接，也没有漏掉旧 $F_{ij}$ 的切向部分。特别地，二形的一阶变化为 $L=n\cdot D$，不是未经连接修正的 $n\cdot\Delta F_{ij}$。

## 2. 双号焦条件的精确余量界

设旧半径 $r>0$，新半径 $r'=r+\Delta r>0$，且有已知上界 $r'\le r_{\max}$。定义真实焦矩阵
$$
 P'_\pm=G'\pm r'B'
$$
及其一阶式
$$
 P^{\rm lin}_\pm
 =I+A+A^T\pm\{rB+rL+\Delta r\,B\}.                     \tag{5}
$$
取
$$
 s=\frac{|b|}{1-a_0},\qquad
 \phi(s)=1-\frac1{\sqrt{1+s^2}}.
$$
由(3)，$|v|\le s$、$|n'-n|\le |v|\le s$。由(4)及张量 Cauchy–Schwarz 不等式，
$$
 \|B'-B-L\|_{\rm op}\le k\phi(s)+sd.                   \tag{6}
$$
又因为 $A^TA+bb^T$ 半正定，
$$
 P'_\pm\succeq P^{\rm lin}_\pm-
 \left\{|\Delta r|\,d+r_{\max}[k\phi(s)+sd]\right\}I.  \tag{7}
$$
这一步适用于两个符号；无须猜测当前哪一个主曲率或特征向量将活跃。

## 3. 可直接置入凸锥的二次上界

任取 $\gamma>0$、$\gamma_r>0$。用
$$
 \phi(s)\le\tfrac12s^2,\quad
 sd\le\tfrac12(\gamma s^2+\gamma^{-1}d^2),\quad
 |\Delta r|d\le\tfrac12(\gamma_r(\Delta r)^2+\gamma_r^{-1}d^2),
$$
得到凸二次式
$$
 \eta=
 \frac{r_{\max}(k+\gamma)}{2(1-a_0)^2}|b|^2
 +\left(\frac{r_{\max}}{2\gamma}+\frac1{2\gamma_r}\right)d^2
 +\frac{\gamma_r}{2}(\Delta r)^2.                       \tag{8}
$$
于是以下条件是真正有限步双号焦条件的充分条件：
$$
 \|A\|_{\rm op}\le a_0<1,\qquad
 0<r'\le r_{\max},\qquad
 P^{\rm lin}_+\succeq\eta I,\quad
 P^{\rm lin}_-\succeq\eta I.                           \tag{9}
$$
因为 $A,b,D,\Delta r$ 对实际仿射六迹系数都是线性的，(8)是正半定二次型；(9)属于凸约束。可以用更强的 $\|A\|_F\le a_0$ 作为普通二阶锥条件。

具体地，将(8)写为 $\eta=\|C\Delta z\|^2$。引入标量 $e\ge\eta$，任取数值尺度 $\sigma>0$，用标准二阶锥
$$
 (e+\sigma,\ e-\sigma,\ 2\sqrt{\sigma}\,C\Delta z)\in\mathcal Q
                                                               \tag{10}
$$
编码 $e\ge\|C\Delta z\|^2$，再要求 $P^{\rm lin}_\pm\succeq eI$。两个 $2\times2$ 半正定条件也各为一个三维二阶锥。可以逐站选择不同的正 $\gamma,\gamma_r$；这只影响保守程度，不影响证明。

若求解器采用未正交化的当前材料框架，(9)中的扣除项应是 $eG$，其中 $G$ 是当前第一基本形式；不能在任意原框架中直接扣 $eI$。这是由当前框架的合同变换立即得到的。

## 4. 缩步性质与非线性硬参数的界限

若旧 $P_\pm\succeq0$，并且某个实际仿射增量满足(9)，则同一增量的所有 $0\le\theta\le1$ 倍仍满足相应有限焦条件。因为(8)按 $\theta^2$ 缩放，而
$$
 P^{\rm lin}_\pm(\theta)
 =(1-\theta)P_\pm+\theta P^{\rm lin}_\pm(1)
 \succeq\theta eI\succeq\theta^2 eI.
$$
因此因度量目标或其他条件而缩步，不会重新破坏已经内约束的焦门。

本结论中的 $\Delta F$ 必须是实际新旧六迹之差。当前球程序的物形世界基系数在固定帽／腰参数时确为仿射，故可直接应用。四个非线性 Darboux 帽参数和两个闭腰参数的 JVP 一般不等于其有限变化；若同时移动它们，还必须补足它们的参数二阶余量，不能套用(8)后宣称已涵盖。

一种合法的使用方式是在已经计算出的真实帽／腰试态上固定这六个参数，求一个物形仿射校正，并按(9)约束其真实焦条件。若校正的基态原本焦不合格，只能先检查完整校正是否通过；上面的“所有缩步仍通过”还要求基态本身可行。

## 5. 当前计算中的用途与尚未支付的条件

[原513参四步记录](../notes/2026-12-07-four-further-complete-sphere-steps-release-the-two-closed-waist-angles.md)保留了多次“度量下降、线性完整场可行、实际几何仍越界”的较大试步。本文为下一步实际几何校正提供了可验证的内约束，不是修改原接受阈值。

这里没有声称原程序已经实现(8)–(10)。将它放入实际锥程序后，仍应保存原方向与全部实际非线性复核结果。整个连续曲面的焦条件需要逐点或覆盖证明；全局法管还需两点条件、内外滚球或现有完整胶囊充分条件。点态焦门不得替代完整 reach。

## 计算核

[实际六迹余量核](../scripts/r940_bound_the_true_finite_focal_change_by_a_convex_quadratic_in_physical_covariant_jets.py)已实现当前材料框架的正交化、连接扣除、两个真实新焦矩阵和(8)的二次坐标。提交 d34700f1f787fefda588029b038517fd4209bef2，blob 5f57bd001a7e48c93b8e8bdd01e01dc5e2a97bc1。内置审计使用非正交真实六迹，既检查完整新法向/二形恒等式，也直接检查真实矩阵减去内约束矩阵半正定；**原生执行及完整锥接入尚待完成**，不把写好源当作已通过科学运行。
