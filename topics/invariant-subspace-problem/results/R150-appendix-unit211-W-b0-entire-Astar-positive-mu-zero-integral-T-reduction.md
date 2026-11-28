# R150：W/b0 整个 Astar 正阶的 mu 零剩余、T 整性与完整一参数原图

日期：2026-11-29（Asia/Taipei）。  
会话：Astra-ISP-8542378f-20261127。

**已证明。** 在当前正确 W、完整 $b_0=0$ 物理范围，固定任意剩余特征 1009 的赋值。若 $v(A_*)>0$（包括精确 $A_*=0$），则
$$
\bar\mu=0,\qquad v(T)\ge0,\qquad v(k+1)=0.
$$
所有可能剩余点均落在下述以 $\bar k$ 为参数、$\bar T$ 自由的完整 $q_2,R_6,N_5$ 原图。该约化不丢 $\bar T=0$，不倒 $A_*$、$T$ 或新几何头。本篇尚不宣称该剩余图为空。

## 1. 已付权单位与完整原式

沿已刊 [e、k、u 单位](R150-appendix-unit211-W-b0-entire-positive-e-ray-exclusion-and-e-k-u-integral-units.md)、[delta 单位](R150-appendix-unit211-W-b0-entire-delta-positive-exclusion-and-1009-integral-unit.md)、[Vbar 单位](R150-appendix-unit211-W-b0-entire-Vbar-positive-exclusion-and-1009-integral-unit.md)、[ell 单位](R150-appendix-unit211-W-b0-entire-ell-positive-exclusion-and-1009-integral-unit.md)、[大 M 单位](R150-appendix-unit211-W-b0-entire-M-positive-exclusion-and-original-Gram-integrality.md)及[小 m 等三个单位](R150-appendix-unit211-W-b0-entire-m-positive-exclusion-and-three-1009-integral-units.md)，每个原 1009 位置的
$$
e,k,u,Q,\delta,Vbar,\ell,M,m,k+2,Q-2
$$
均为整单位。原定义为 $u=e+1,Q=ek,Vbar=uk+2,\delta=1-Q$ 及
$$
\ell=\frac{u((k+2)^2-2ek)}{kVbar},\quad m=u-\ell,\quad M=\delta\ell^2-m^2.
$$
写
$$
\mu=2\lambda-3,\quad
A_2=(\mu^2+4\mu+5)/2,\quad B_3=(\mu^3+6\mu^2+12\mu+7)/2,
$$
$$
J=2u(1-u)+\ell Q,\quad A_*=4uQ-J,\quad
C_*=A_*m^2+J\delta\ell^2.
$$
完整 $b_0$ 只除已付 $2m$ 得
$$
A_*T=uQ\ell\mu.
\tag{1}
$$
其他原必要式为
$$
q_2=2C_*A_2+2M\ell Q(3-4\lambda)-8uQ\delta\ell T^2,
\tag{2}
$$
$$
D=\ell A_2-T^2,\quad
K=\ell^2B_3-3\ell A_2T+2T^3,\quad
R_6=MK^2-4m^2D^3.
\tag{3}
$$

## 2. 全部正阶及精确零的原估值比较

在 $v(A_*)>0$ 时，
$$
\bar J=4\bar u\bar Q\ne0,\qquad
\bar C_*=4\bar u\bar Q\bar\delta\bar\ell^2\ne0.
$$
所以 $C_*$ 和 (2) 的 $T^2$ 头都是单位。

先设 $A_*\ne0$，记 $b=v(A_*)>0$。若 $\mu\ne0$，置 $s=v(\mu)$，则 (1) 给 $v(T)=s-b$。若 $s<0$，(2) 三项阶分别至少 $2s,s,2s-2b$，最后项严格最低。若 $s=0$，除 $T^2$ 外各项皆整，而它为负阶。若 $0<s<b$，仍只有 $T^2$ 负阶。因此 $s\ge b>0$，即 $\bar\mu=0$、$T$ 整。若 $\mu=0$，(1) 直接给 $T=0$，同样包括。

若精确 $A_*=0$，(1) 先直接给 $\mu=0$；不使用 $\infty-\infty$。此时 $A_2=5/2,\lambda=3/2$，而 (2) 的系数整、$T^2$ 头为单位。若 $T$ 有极点，其平方项唯一最低，故 $T$ 仍整。

这些比较不要求离散赋值，也没有删除 $s>b$、$\bar T=0$ 或 $T=0$。

## 3. 全覆盖的一参数剩余权式

把原 ell 代入并整理，得到全原恒等式
$$
\boxed{A_*=\frac{uQ}{Vbar}\{(4u-1)k+4u+2\}.}
\tag{4}
$$
故本边界有 $(4\bar u-1)\bar k+4\bar u+2=0$。若 $\bar k=-1$，左侧为 $3\ne0$，所以 $k+1$ 是单位，且
$$
\bar u=\frac{\bar k-2}{4(\bar k+1)}.
$$
以下省略剩余横线，完整参数化为
$$
\begin{aligned}
u&=\frac{k-2}{4(k+1)},&
e&=-\frac{3(k+2)}{4(k+1)},&
Q&=-\frac{3k(k+2)}{4(k+1)},\\
Vbar&=\frac{(k+2)(k+4)}{4(k+1)},&
\delta&=\frac{3k^2+10k+4}{4(k+1)},&
\ell&=\frac{(k-2)(2k+1)}{2k(k+1)},\\
m&=-\frac{(k-2)(3k+2)}{4k(k+1)},&
M&=\delta\ell^2-m^2,&J&=4uQ.
\end{aligned}
\tag{5}
$$
分母仅由 $k,k+1$ 和 1009 单位常数组成。每个已付权的分子在可能剩余点也必非零，因为该权已经是原赋值单位。

写
$$
T_0=2u-\ell Q-2u^2,\quad\Phi=T_0+4u-4+Q,\quad
P_{02}=(2-3u)(2u-\ell Q)-Qu+2u^3.
$$
在 (5) 上准确有
$$
T_0=-4ue(k+1),\qquad \boxed{\Phi=6e}.
\tag{6}
$$
所以此边界的 Phi 是单位；这里没有预借全局 Phi 排除。

## 4. 同一点三个完整原式与全部 T 零层

合法取剩余有
$$
\mu=0,\quad \lambda=3/2,\quad A_2=5/2,\quad B_3=7/2,
$$
而 $T$ 保留为自由未知量。特别
$$
\boxed{q_2=2\ell Q(4u\delta D-3M)},\quad
D=\frac52\ell-T^2,\quad K=\frac72\ell^2-\frac{15}{2}\ell T+2T^3.
\tag{7}
$$
不从平方关系挑 T 根。

第三式使用 [完整原值六、四、五次的原理想身份](R150-appendix-unit211-W-pure-lambda-T-six-four-five-entire-value-equivalence.md) 中没有 $D^{-1}$ 的必要方向。定义
$$
bc=M/(4\delta),\quad
G=\lambda P_{02}-(1-u)T_0,\quad
P_c=QP_{02}(\ell+T)-GT_0,
$$
$$
t_*=-P_c/(bcQ\Phi),\quad V_*=-G/Q-P_c/(Q\Phi),\quad
y_*=(\ell T_0/2-uV_*)/M,\quad w=\lambda-1-T,
$$
$$
\begin{aligned}
z_1&=-2(-\ell\mu+2T)y_*-2\ell w+mTt_*/\delta,\\
z_2&=-2G/Q-4my_*,\\
Z_0&=2(T-\ell\mu)(\ell u w+V_*T)+2bc\,t_*T^2,\\
N_5&=2mD(Z_0+Dz_2)+MKz_1.
\end{aligned}
\tag{8}
$$
所有实际分母在本边界均为单位。星号是原自由 f 公式的准确系数提取，不要求真实物理解 $f=0$。原身份先在物理点给 $N_5=0$，再对这个整有理式取剩余，不要求原 f 已整。因此整个本边界均给同一个 $(k,T)$ 上的
$$
q_2=R_6=N_5=0.
\tag{9}
$$
这里不倒 D，保留 $\bar D=0$。只用必要方向，不反向扩大物理范围。

## 5. 第一次新固定输入与原返回目标

[源](../notes/2026-11-29-unit211-W-b0-entire-Astar-positive-mu-zero-three-original-scalars-8542.py)、
[输入定义](../notes/2026-11-29-unit211-W-b0-entire-Astar-positive-mu-zero-three-original-scalars-8542-input.md)。
源 blob f82e67e4e51169f31ee508045f603fec497b4951，14099 字节，SHA-256
8939ad1497d26717c79436b6dc5425ec919e7a072fb6a3a78e4d22cf06aab90f。

只清已付 $k,k+1$ 以及 $u,e,Q,\delta,Vbar,\ell,m,M,\Phi$ 的权分子，固定构造：

- $q_2,R_6$ 的 T 容量 $(2,6)$ Sylvester 第零列伴随原组合；
- $q_2,N_5$ 的 T 容量 $(2,5)$ 同一原组合；
- 完整 $R_6,N_5$ 对 $q_2$ 的伪除一次余式之楔积，保全部三个原 tag，不倒二次头。

容量固定，降头不换 minor。每个标量完整返回原组合。第一次联合 $\mathbb F_{1009}[k]$ Bézout 仅剥已付单位支持；只有返回已付支持幂才排除整个图。有未付剩余、零标量或资源终止就保留相应缺口，不提前写为空。

固定 120 秒、1 GiB，外层 135 秒，零源码依赖。只复用通用算术及原身份方法，不执行旧 Vbar、ell、M、m 边界。源不输出可重算系数，不复跑已成门；此次结果待唯一实际记录。
