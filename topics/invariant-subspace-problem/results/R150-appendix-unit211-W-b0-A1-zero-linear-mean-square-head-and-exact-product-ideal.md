# R150：A1 全图线性均值的平方头与完整乘积理想

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：完整纯证明，无新数学执行。** 在已成 A1 全图的幺模两均值中，线性补式的一次头不是任意大有理函数：它精确等于一个明确纯权式的平方乘旧单位。更强地，整条线性补式具有一个明确纯权因子。本篇给出完整恒等式、开图与整闭图的准确模型，并保留平方头零面上的幂零结构。没有宣称这个新头为物理单位，也不续已经触界的 A1 首次计算。

## 1. 已有原范围和基本身份

沿[全图首一 eta 二次](R150-appendix-unit211-W-b0-A1-zero-global-monic-eta-quadratic-and-six-original-environment.md)及[幺模线性补式](R150-appendix-unit211-W-b0-A1-zero-unimodular-linear-mean-and-general-T-value-tags.md)，记当前本图已付系数环为 A。特别 $2,u,e,Q,\delta,M,bc,r_0,\mathcal D_m$ 均为单位。仍令
$$
e=u-1,\quad a=1-\ell,\quad m=u-\ell,\quad
\delta=1-Q,\quad M=\delta\ell^2-m^2,\quad bc=M/(4\delta),
$$
$$
\theta=u-\ell Q,\quad r_0=e+aQ,\quad
\mathcal D_m=1-2\ell+4bc,
$$
$$
Z=um-a\theta,\quad H=a\delta u-m\theta,\quad
a_c=u(1/2-\ell)+2bc .
$$
这里只用现有 A1 全图单位，不能把它们迁回一般 W 或 f=0 图。

以下逐项代数恒等式将用于证明：
$$
\begin{gathered}
e=m-a,\qquad r_0=m-a\delta=\theta-\delta,\\
\mathcal D_m=a^2-m^2/\delta,\qquad
r_0^2-\delta e^2=-Q\delta\mathcal D_m,\\
Z=\ell r_0+me,\qquad H=-\delta\ell e-mr_0,\qquad
2\delta a_c=H.                                             \tag{1}
\end{gathered}
$$
例如第三行由 $\theta=r_0+\delta$、$a+\ell=1$ 直接展开；最后一式亦可由
$$
2\delta a_c=\delta u(1-2\ell)+M
$$
与 $m=u-\ell$ 展开相消。另有
$$
Z^2-H^2/\delta=-QM\mathcal D_m,\qquad
H/\delta=\mathcal D_m+e(2a-1).                             \tag{2}
$$
(1)、(2) 都是普通有理恒等式，不使用某个新方程为零。

## 2. 新纯权头及其互补单位对

定义
$$
\boxed{\Gamma_m=r_0Z-eH,}\qquad
\Gamma'_m=eZ-r_0H/\delta.                                 \tag{3}
$$
两者的分母仅是旧纯权单位。由二次范数乘法和 (1)、(2)，
$$
\begin{aligned}
\Gamma_m^2-\delta(\Gamma'_m)^2
&=(r_0^2-\delta e^2)(Z^2-H^2/\delta)\\
&=Q^2\delta M\mathcal D_m^2\in A^\times .
\end{aligned}                                             \tag{4}
$$
所以 $(\Gamma_m,\Gamma'_m)=A$，有明确的单位原组合；但单独的 $\Gamma_m$ 并未因此成为单位。复数范围内不能把这个范数差当作正定平方和。

新头的另一直接表达是
$$
\Gamma_m=\ell(r_0^2+\delta e^2)+2mer_0.                     \tag{5}
$$
本篇不执行它的展开因式分解，也不预报其新的零曲线是否遇到原物理系统。

## 3. 两个真均值在 A1 参数图的准确形式

仍用
$$
\eta=f-u,\qquad
\xi=\frac{u(a_c+\mathcal D_m\eta)}{4bc\,r_0},\qquad
v=\frac{Z\eta-\theta a_c}{bc\,r_0}.
$$
原 $E_0=A_1=0$ 的完整恢复给 $t=v+2$、$x=f+t/4$、$y=1/2+\xi$。在这个同点图中，真均值的直接展开为
$$
\begin{aligned}
E_{B,e}
 &=r_0-Q/2+2e\eta
   -\frac{Z}{u}v\xi-\frac{2QM}{u^2}\xi^2,\\
\delta E_{B,o}
 &=r_0(1+2\eta)-\frac H u v\xi .
\end{aligned}                                             \tag{6}
$$
它们来自完整 dual Gram；第二坐标仍用 $v_0w_1+v_1w_0$。式 (6) 是这些原多项式的恒等表示，没有先令两均值为零。

定义
$$
A_h=Z^2+H^2/\delta,\qquad B_h=2ZH,\qquad
r_m=B_hE_{B,e}-\delta A_hE_{B,o}.                           \tag{7}
$$
已有幺模原定理给
$$
(E_{B,e},E_{B,o})=(q_\eta,r_m),\qquad
q_\eta=\eta^2+q_1\eta+q_0.                                 \tag{8}
$$

## 4. 完整线性补式的精确因子

从 (6)、(7) 直接展开，并用
$A_hH-B_hZ=HQM\mathcal D_m$，得到
$$
r_m=2ZH(r_0-Q/2+2e\eta)-r_0A_h(1+2\eta)
     +\frac{HQM\xi}{u}
       \left(\mathcal D_m v-\frac{4Z\xi}{u}\right).
$$
原 A1/E0 恢复还满足
$$
\frac{Z\xi}{u}=a_c+\frac{\mathcal D_m v}{4}.
$$
故
$$
r_m=2ZH(r_0-Q/2+2e\eta)-r_0A_h(1+2\eta)
     -\frac{4\delta Q a_cH}{r_0}(a_c+\mathcal D_m\eta).
                                                                    \tag{9}
$$
现在代入 $a_c=H/(2\delta)$。

先看一次头 $s_1=[\eta]r_m$。由 (1)，
$$
\begin{aligned}
s_1
 &=4eZH-2r_0(Z^2+H^2/\delta)-2Q\mathcal D_mH^2/r_0\\
 &=4eZH-2r_0Z^2-2e^2H^2/r_0\\
 &=-\frac{2}{r_0}(r_0Z-eH)^2
 =-\frac{2\Gamma_m^2}{r_0}.                               \tag{10}
\end{aligned}
$$
这既证明平方结构，也给精确单位系数。

再看常数项。在 (9) 中用 $Z=(\Gamma_m+eH)/r_0$，得
$$
\begin{aligned}
r_0s_0={}&-\Gamma_m^2
 +2\Gamma_mH(r_0-e-Q/2)\\
&+H^2\{\,2e(r_0-Q/2)-e^2-r_0^2/\delta-QH/\delta\,\}.
\end{aligned}
$$
大括号由 $r_0-e=aQ$ 及 (1)、(2) 精确为零；同时
$2(r_0-e-Q/2)=Q(2a-1)=Q(1-2\ell)$。所以
$$
s_0=\frac{\Gamma_m}{r_0}
       \{\,Q(1-2\ell)H-\Gamma_m\,\}.
$$
与 (10) 合并，即得完整原恒等式
$$
\boxed{
r_m=\frac{\Gamma_m}{r_0}
\left[Q(1-2\ell)H-\Gamma_m(1+2\eta)\right].
}                                                        \tag{11}
$$
令
$$
L_m=Q(1-2\ell)H-\Gamma_m(1+2\eta).
$$
(11) 的左边有 (7) 的两条真均值来源，所以整个乘积 $\Gamma_mL_m$ 有完整原标签。没有除掉 $\Gamma_m$。

## 5. 精确乘积理想、开图与闭图

由 (8)、(11) 和 $r_0$ 单位，整个原多项式环内有
$$
\boxed{(E_{B,e},E_{B,o})=(q_\eta,\Gamma_mL_m).}              \tag{12}
$$
这保留所有幂零结构。特别它不等于未经证明的 $(q_\eta,L_m)$。

在明示 $\Gamma_m$ 可逆的开图，(12) 可以改为 $(q_\eta,L_m)$，且 $L_m$ 的一次头 $-2\Gamma_m$ 为单位。因此有完整恢复
$$
\eta=\frac{Q(1-2\ell)H}{2\Gamma_m}-\frac12.                 \tag{13}
$$
这是该开图中同一点的恢复；其他原条件仍须逐式保留，不从某个标量范数分别取根。

在明示闭图 $\Gamma_m=0$，(11) 给 $r_m=0$ 为整个多项式身份，所以
$$
(E_{B,e},E_{B,o})=(q_\eta)
\quad\text{于 }(A/(\Gamma_m))[\eta].                       \tag{14}
$$
此处原两均值只剩一个首一二次；不能假装还有独立的线性均值。由 (3) 有 $Z=eH/r_0$，再代 (2) 和 (1)，利用旧 $Q,\mathcal D_m,r_0$ 单位得到
$$
H^2=-Mr_0^2.                                              \tag{15}
$$
所以 $H$ 在该闭图上确为单位；(4) 也支付 $\Gamma'_m$。这些都是此整闭图内的原代数结论，不是泛型或数值点推理。

还须区分两种方案：一次头为零的闭子方案由 (10) 定义为
$$
(s_1)=(\Gamma_m^2),
$$
而非 $(\Gamma_m)$。在 $\Gamma_m^2=0$ 但 $\Gamma_m$ 可能非零幂零时，不能丢弃 (11) 的一次 $\Gamma_m$ 因子。因此整图工作应保留 (12)，不可把开/闭两个约化面误当完整直积分解。

## 6. 与当前实际输入的关系

这份纯结构没有运行或修改 0d5718 的 A1 首次源，不重做其任何 scalar、35 阶投影或剩余域返回。已有 $f=0$ 两次失败投影的未返回尾也保持冻结。

(12) 给下一不同原输入一个明确的几何接口：若加入新的完整 jet 或 NV 等原条件，可以分别在有准确分母支付的 (13) 与保全部原式的 (14) 中构造新身份；最终仍须保留乘积理想的幂零费用。不能仅因已有 $r_m$ 原标签就约掉未知 $\Gamma_m$，也不能把本篇当作原 $A_1$、$\Gamma_m$ 或 $\mu$ 的单位证明。普通 ISP 尚未完成。
