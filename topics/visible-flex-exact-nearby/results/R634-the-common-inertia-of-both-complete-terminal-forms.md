# 两个完整节点端点的共同惯性与间隙

**已证明（R634）。** 沿用[两根元端节点原比较](../GAPS.md)的全部实际两侧消元、四物理位置、两见证、原有理旋转与全部扣费。设 $A,B$ 是 [joint](../notes/r508_physical_material_integral/r634_common_nodal_turns.py) 中两次 conditional(ss,2) 所得的精确对称有理型。则存在**同一个**356 维子空间 $E$ 和**同一条**直线 $L$，对 $A,B$ 以及二者的任一凸组合 $C$ 有
$$
 C|_E>.00166876689 I,\qquad C|_L<-3.30503715 I .
$$
空间按原终端坐标的 Euclid 范数计算。$L$ 不必垂直于 $E$。由极小极大原理，恰一负、356 正、无零，$\|C^{-1}\|<599.245$；还有一个公共单位方向上两端都超过 14.56331773。这里的负方向是终端比较型的负方向，并不宣称被下估的真实算子上也有负方向。

## 计算及误差

[有号整数比较](../notes/r508_physical_material_integral/r634_joint_terminal_inertia.py) 用 $N=357,S=2^{55}$。取二进浮点中点 $M$ 和半差，后者的一正一负端的特征列按各自绝对特征值的平方根缩放作 $u,v$。这一步只产生候选。用程序的 t=0 两行，取 $T_\mp=M\mp(uu^t+vv^t)$ 为浮点试验型。下文波浪号表示各分量乘 $S$ 向零截断后除 $S$，不是再做矩阵运算。

原有理数转 binary64 的数组 $a,b$ 逐元绝对值 $<32$，转换误差小于 $2^{-48}$，再截断后总谱范误差至多 $129N/S$。程序以整数直接算
$$
 \widetilde a-\widetilde T_- -2\widetilde u\widetilde u^t,\quad
 \widetilde b-\widetilde T_- -2\widetilde v\widetilde v^t,
$$
上比较换成 $T_+$、加号并对换 $u,v$。以最大绝对行和与列和的较大者加上转换费作 $\rho_\mp$。于是 $\widetilde T_- -\rho_- I\le C\le\widetilde T_++\rho_+ I$。无需相信半差只有两个非零特征值，也不使用浮点求解器的精度承诺。

对 $X=\widetilde T_\pm$，试验列和值 $Q,D$ 亦先截断。每个乘数整数绝对值小于 $128S$，按 $2^{24}$ 拆三位，低两位非负、最高位有号。每对位的单点积绝对和小于 $357\cdot2^{48}<2^{57}$，可用 int64；再移位、以任意精度整数合并。每个矩阵乘积每元损失不超过 $9/S$，另减对角缩放积再付 $1/S$。故实得
$$
 \|I-QQ^t\|\le e<.01,\quad\|XQ-QD\|\le r .
$$
取正交极因子 $U$，则 $\|Q-U\|\le e$；用 $X-QDQ^t=X(I-QQ^t)+(XQ-QD)Q^t$ 得
$$
 \|X-UDU^t\|\le \|X\|e+r(1+e)+\|D\|e(2+e).
$$
计入 $\rho_\pm$，再多付 $N/S$ 和向上取整。以 $S$ 为分母，下比较的总误差分子 273660，上比较 276867。下比较第二小及最大对角元在扣费后分子分别为 60123663863122、524698818499403780；上比较最小元在加费后为 $-119076512816240941$。分别取下比较的后356列、末列和上比较的首列（均用相应的 $U$），即得断言。

复算从 [run 48569350294](https://github.com/Rogerhu12/math-research-public/actions/runs/48569350294) 的联合包 16416257609（ZIP SHA-256 5443fa5e4c56733f3ee5806ff5eae5e0b5811b3ca9495c66c636959538d67cdb，原两侧生成参数见 GAPS）开始。[运行 48578042001](https://github.com/Rogerhu12/math-research-public/actions/runs/48578042001) 的 [流程](../../.github/workflows/exact-nearby-e68-r634-joint-inertia.yml) 在脚本目录执行 `python r634_joint_terminal_inertia.py common.zip`，也可直接传重生的 common-nodal-spectrum.npz。只用上述两行。这里的凸组合在消见证**之后**，不等同于先插入内部参数再消见证。根元内部真迹与全角恢复尚待，余阵不减。
