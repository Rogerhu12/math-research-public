# R150：整个 A1 零图的首一均值二次与六原同参数环境

日期：2026-11-29（Asia/Taipei）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：完整纸面证明。** 当前正确 W/b0 的1009剩余图附加原 $A_1=0$ 后，先前已经完整支付 $r_0$ 与均值头 $\mathcal D_m$。本篇给出一个显式原组合，其同点参数 $\eta=f-u$ 的二次系数恒为一。组合保留 $Z=0,H=0,\theta=0$ 和原 N/P 线性首项为零的全部点。随后得到整个原必要子系统的自由二元环境；并不把原商本身称为自由，也不宣称全 A1 图排空。

## 1. 原范围和两个已成单位

沿[原 A1 中心图](R150-appendix-unit211-W-b0-A1-zero-centered-original-means-and-six-polynomial-affine-chart.md)、[整个 r0 零面排除](R150-appendix-unit211-W-b0-A1-zero-r0-unit-and-integer-bezout-exclusion.md)及[均值二次头零面排除](R150-appendix-unit211-W-b0-A1-zero-mean-quadratic-head-unit.md)，记
$$
e=u-1,\quad Q=ek,\quad \delta=1-Q,\quad
\ell=\frac{u((k+2)^2-2ek)}{k(uk+2)},\quad a=1-\ell,\quad m=u-\ell,
$$
$$
M=\delta\ell^2-m^2,\quad bc=M/(4\delta),\quad
\theta=u-\ell Q,\quad r_0=e+aQ=m-a\delta=\theta-\delta,
$$
$$
\mathcal D_m=1-2\ell+4bc=a^2-m^2/\delta,\quad
Z=um-a\theta,\quad H=a\delta u-m\theta,\quad
a_c=u(1/2-\ell)+2bc.
$$
记 $\mathcal A$ 为旧纯权系数环再局部化已证明的 $r_0,\mathcal D_m$ 所得环。所有操作只除该环的已付单位。$\mathcal D_m$ 与原物理 Gram 量 $D$ 是两个不同对象。

原参数为
$$
\eta=f-u,\qquad v=t-2,\qquad \xi=y-\tfrac12,\qquad x=f+t/4.
$$
完整原 A1 与 E0 方程分别为
$$
a_c+a\eta+(bc-\ell/4)v-m\xi=0,\qquad
4\theta\xi+uv-4u\eta=0.                                   \tag{1}
$$
前篇给出
$$
Z=4bc\,r_0-\theta\mathcal D_m.
$$
所以 (1) 在整个命名图上准确恢复为
$$
\boxed{
\xi(\eta)=\frac{u(a_c+\mathcal D_m\eta)}{4bc\,r_0},\qquad
v(\eta)=\frac{Z\eta-\theta a_c}{bc\,r_0}.
}                                                        \tag{2}
$$
代回 (1) 的两个方向都成立，不要求 $Z,H,\theta$ 非零。$r_0$ 已由整零面证明支付；(2) 不只是泛型恢复。

## 2. 真均值的二次头具有显示单位组合

保留整个 E0 上的两条完整原均值
$$
E_{B,e}=r_0-Q/2+2e\eta-\frac Zu v\xi-\frac{2QM}{u^2}\xi^2,
$$
$$
\delta E_{B,o}=r_0(1+2\eta)-\frac Hu v\xi.                  \tag{3}
$$
将 (2) 代入，两个都是 $\mathcal A[\eta]$ 中次数至多二的普通多项式。

其真正二次头为
$$
[\eta^2]E_{B,e}
=-\frac{\mathcal D_m}{8b^2c^2r_0^2}
 \{2Z^2+QM\mathcal D_m\},
$$
$$
[\eta^2]E_{B,o}
=-\frac{\mathcal D_m}{8b^2c^2r_0^2\delta}(2ZH).              \tag{4}
$$
例如 $[\eta]v=Z/(bc\,r_0)$、
$[\eta]\xi=u\mathcal D_m/(4bc\,r_0)$，直接代入 (3) 即给 (4)；这里 $b^2c^2=(bc)^2$。

完整权恒等式
$$
\theta^2-\delta u^2=-QM
$$
进一步给
$$
\begin{aligned}
Z^2-\frac{H^2}{\delta}
&=(m^2-a^2\delta)\left(u^2-\frac{\theta^2}{\delta}\right)\\
&=-QM\mathcal D_m.
\end{aligned}                                             \tag{5}
$$
于是定义
$$
A_h=Z^2+\frac{H^2}{\delta}
     =2Z^2+QM\mathcal D_m,\qquad B_h=2ZH,
$$
便有
$$
\boxed{A_h^2-\frac{B_h^2}{\delta}=(QM\mathcal D_m)^2.}        \tag{6}
$$
右端是已经付清的纯权单位。因而 (4) 的两个头在全环生成单位理想；没有除 $A_h,B_h,Z,H$ 中的任意一个。

## 3. 显式首一原二次关系

置
$$
K=-\frac{r_0^2}{2\delta^2Q^2\mathcal D_m^3}.
$$
由 $M=4\delta bc$，(4)、(6) 直接给
$$
\boxed{
q_\eta=K\{A_h E_{B,e}-B_h E_{B,o}\}
=\eta^2+q_1\eta+q_0,\qquad q_0,q_1\in\mathcal A.
}                                                        \tag{7}
$$
确切地，二次系数是
$$
K\left(-\frac{\mathcal D_m}{8b^2c^2r_0^2}\right)
\left(A_h^2-\frac{B_h^2}{\delta}\right)=1.
$$
两个均值至多二次，故没有更高次项。式 (7) 是完整原式的线性组合，不是仅有头的一个形式模型。

尤其 $A_h=0$、$B_h=0$、$Z=0$、$H=0$ 都允许；它们按 (6) 受到原单位关系约束，而非被额外删去。首一性也不借助任何未付的 $\eta$ 或 N/P 线性系数。

## 4. 原 N0 与 Pjet 的同参数恢复，b0 保作方程

将
$$
f=u+\eta,\quad t=2+v(\eta),\quad
x=f+t/4,\quad y=1/2+\xi(\eta)
$$
代回同一点完整 Gram。定义旧纯权量
$$
T_0=2u-\ell Q-2u^2,\quad J=2u(1-u)+\ell Q,\quad
A_*=4uQ-J,\quad \Phi=T_0+4u-4+Q,
$$
$$
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3,\qquad
\kappa=uQ\ell/A_*.
$$
原 N0 与第一 jet 的完整单位恢复是
$$
\boxed{
\lambda(\eta)=\frac{(J-Q)f+(1-u)T_0}{P_{02}},\qquad
T(\eta)=-\ell-\frac{bc\,\Phi\,t}{P_{02}},\qquad
w=\lambda-1-T.
}                                                        \tag{8}
$$
这里采用原 Pjet 定义 $T$。原 $b_0$ 条件仍保留为
$$
L(\eta)=T-\kappa(2\lambda-3)=0,\qquad b_0=2mA_*L.            \tag{9}
$$
$L$ 至多一次，整个 $L$ 首项为零以及连同常数为零的情况均保留。没有从一条未付的线性头解出 $\eta$。

四行完整 germ 仍为
$$
g_0=(0,0,p,q),\quad g_1=(0,0,r_B,r_C),\quad
g_B=(p,r_B,0,t),\quad g_C=(q,r_C,t,0),
$$
$$
\rho^2=\delta,\quad p=1+\rho,\ q=1-\rho,\quad
b=\ell/2+m\rho/(2\delta),\ c=\bar b,
$$
$$
X=x+\rho y,\quad Y=\bar X,\quad
r_B=X-ap-ct,\quad r_C=Y-aq-bt .
$$
$g_1$ 的第二坐标是原 $A_1=0$。真正 dual germ 乘法和原 N4/P2 定义保持不变；$N_1$ 使用完整极化，$NS,PS$ 使用同点两 singleton 的原加权式。

因此六个完整必要原式可取
$$
\boxed{
F=(E_{B,e},E_{B,o},L,N_1,NS,PS),\qquad
\deg_\eta F\le(2,2,1,2,3,3).
}                                                        \tag{10}
$$
$N_1$ 的纯 $g_1^2$ 项由极化相消，故至多二次；两个 weighted 原式保持全部三次项。由 (7)，$q_\eta$ 属于它们的原理想。

每个当前原 A1 点必落入 (2)、(8)、(10)。反向在实际 $t\ne0$ 图上，(1) 恢复 A1/E0，(8) 恢复 N0/Pjet，(9) 恢复 b0；真身份
$$
E_1-(bE_B+cE_C)+aE_0
=4(f-u)A_1+2bct(4x-4f-t)
$$
再恢复 E1。原其它完整条件仍须单独施加；此双向性只针对明确列出的子系统。

## 5. 自由二元环境和后继原列

由 (7)，
$$
\mathcal S=\mathcal A[\eta]/(q_\eta)
$$
是真正自由秩二环境，基为 $(1,\eta)$。原六式商只是它的商。

沿已经证明的[首一二元原列呈示](R150-appendix-unit211-W-b0-f-zero-monic-two-twelve-original-columns-twenty-scalars-and-frozen-boundary.md)的一般代数步骤，令
$$
\Gamma=(KA_h,-KB_h,0,0,0,0),\qquad q_\eta=\Gamma F.
$$
对 $F_i,\eta F_i$ 作首一短除，余列的完整原标签恰为
$$
\eta^\epsilon e_i-Q_{i,\epsilon}\Gamma,\qquad\epsilon=0,1.
$$
这给新的整个 A1 子系统的精确 $2\times12$ 原呈示。所有原基倍都在同一个 $\eta$ 上，固定权的这个必要商长度至多二；权空间本身的有限性或空性并未由此获得。

后续若加入原 $q_2,R_6$ 或其它完整同点条件，只需把其余列及原标签加入这个真实环境。任何纯权投影或整域单位仍须从新原列完整返回。本篇没有执行新的投影、因式分解、常数域计算或原单位门，也没有续算此前冻结的 f0 目标。
