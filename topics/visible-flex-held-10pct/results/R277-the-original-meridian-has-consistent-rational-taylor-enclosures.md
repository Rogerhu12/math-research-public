# R277 — 原固定子午线的同源有理 Taylor 包围及真实分段点的完整覆盖

**状态：已证明。** 本文补齐 [R250](R250-complete-signed-body-residuals-in-the-original-angular-chart.md) 中真实径向函数的接口，不改变原度量，也不把普通求积产生的半径样本当作精确函数。结果是原 $r,r_\ell,r_{\ell\ell}$ 的同源多项式及严格余量；它本身不宣称整肩残差、整个闭曲面或时间族已经合口。

源码为 [certified_meridian_taylor.py](../scripts/resume_980f70e5/certified_meridian_taylor.py)。只用 Python 整数和 `Fraction`；没有浮点求积、拟合、外部区间库或新增形状自由度。

## 1. 命题及实际整区间数值

令 $s_m$ 为原肩入口的 binary64 字 $1.5949426040405668$，在本节把它作为物理弧长坐标中的准确有理截面。对每个有理 $0\le a<b\le s_m$，接口给出闭区间 $[a,b]$ 的无缝有理分割。普通小区间上有一个半径多项式 $P$，跨真实分段点的有理小带上有两侧解析延拓的两个多项式，逐侧给出

$$
 |r-P|\le\epsilon_0,\qquad
 |r_\ell-P'|\le\epsilon_1,\qquad
 |r_{\ell\ell}-P''|\le\epsilon_2.
$$

各不等式只在对应的真实分支上使用；由于两侧均覆盖到整个小带，取二者上界即可覆盖未知的准确切换点。小带不被宣称为单一解析多项式。$P,P',P''$ 是同一条 Taylor 链，次数分别为 $14,13,12$。输出用 $t=(\ell-a)/(b-a)\in[0,1]$ 的幂系数，但后两组仍表示物理 $\ell$ 导数。

实际调用 `enclose(0,BOUND_CUT,max_width=Fraction(1,512))` 产生 **827** 格：821 个普通格和 6 个真实分段点小带。每格宽不超过 $1/512$；6 带宽均准确为 $2^{-220}$。把各有理系数区间的中心作为多项式，并把所有系数半宽之和加入余量，得到全部格、全部分支共同适用的上界：

| 函数 | 系数半宽之和的最大上界 | Taylor 余量加系数半宽的总上界 |
|---|---:|---:|
| $r$ | $3.545\,10^{-94}$ | $6.067\,10^{-36}$ |
| $r_\ell$ | $6.605\,10^{-95}$ | $4.874\,10^{-32}$ |
| $r_{\ell\ell}$ | $1.055\,10^{-94}$ | $3.654\,10^{-28}$ |

表内均向外取整。精确值以整数分子、整数分母输出，代码直接以 `Fraction` 检查这三个严格不等式，而非比较十进制显示值。该次完整分割还逐系数检查 $dP/d\ell=h^{-1}\partial_tP$ 及相应二阶关系；更明确地，若 $A_j$ 是 $P$ 的 $t^j$ 系数，下一组第 $j$ 项的区间端点准确等于 $(j+1)A_{j+1}/h$，$h=b-a$。

## 2. 始终使用原物理定义

原始参数来自 `parameters/keep-shoulder/fixed-target.json`，SHA-256 为

`8653df55c241b30f7bab14d0441816e6e0b60a20d4eb296ec9ea8e80c5a1b77b`。

其中 $R=.295$、$W=.06395095586840946$、峰值角 $.5571009564979819$、两个转弯上限 $1.95,1.8$，以及 `beat=.1`，都指原 binary64 字对应的准确有理数。特别是

$$
 R=\frac{5314247560297185}{18014398509481984},\qquad
 W=\frac{2304076008151647}{36028797018963968}.
$$

本定义沿用 `scripts/resume_605683e0/regular_prefix/true_profile.py` 中 `TrueTurns` 的物理曲线，不导入其数值求积，也不依赖旧场数组。记 $\beta$ 为准确的 `beat` 字，末角为

$$
 \vartheta_f=-\frac\pi2+\arctan W.
$$

每个从 $\vartheta_0$ 到 $\vartheta_1$、上限为 $c$ 的转弯，令

$$
 \sigma=\operatorname{sign}(\vartheta_1-\vartheta_0),\qquad
 d=\frac{\sigma(\vartheta_1-\vartheta_0)}{c(1-\beta)}.
$$

三个连续片的长度、起始角速度、角加速度分别是

$$
 (\beta d,0,\sigma c/(\beta d)),\quad
 ((1-2\beta)d,\sigma c,0),\quad
 (\beta d,\sigma c,-\sigma c/(\beta d)).
$$

两次转弯是 $0\to\vartheta_{\rm peak}$ 和 $\vartheta_{\rm peak}\to\vartheta_f$。在任一片的起点 $\ell_i$，写 $x=\ell-\ell_i$，则准确地

$$
 \vartheta(\ell)=\vartheta_i+p_i x+\frac12q_i x^2,\quad
 r(\ell)=r_i+\int_0^x\sin(\vartheta_i+p_i u+q_i u^2/2)\,du,
$$
$$
 r_\ell=\sin\vartheta,\qquad
 r_{\ell\ell}=(p_i+q_i x)\cos\vartheta.
$$

起始 $r_0=1$，各片的积分端值定义下一片的 $r_i$。最后接斜率 $v=-1/\sqrt{1+W^2}$ 的直锥，长度为 $(R-r_6)/v>0$。这是单一确定的真实函数。片间 $\vartheta,\vartheta_\ell$ 连续，所以 $r,r_\ell,r_{\ell\ell}$ 连续；第三阶可以跳变，本文未作全局解析或全局高阶光滑假设。

在上述准确定义中，$1-\beta$ 和 $1-2\beta$ **不是**源码中单独写出的 binary64 `0.9`、`0.8`。普通 `makeProfile` 的有限浮点求积可用于试场生成；本文的真值包围只使用这里的准确分段。

## 3. 320 位整数区间与起点积分

所有区间为 $[L,U]2^{-320}$。有理数转入、乘法和除法分别向下、向上取整；除法先验证分母不含零。平方根用整数 `isqrt`，必要时把上端加一。对真输入的每次运算都包含其真结果。

角常数的构造使用

$$
 \pi=16\arctan(1/5)-4\arctan(1/239),\qquad
 \arctan x=\sum_{k=0}^{n-1}\frac{(-1)^kx^{2k+1}}{2k+1}+\rho_n.
$$

对 $0\le x<1$，$\rho_n$ 的符号为 $(-1)^n$，绝对值不超过 $x^{2n+1}/(2n+1)$。代码先用准确有理数计算该交错和及余量，直到余量小于 $2^{-344}$，再转入整数区间。Machin 等式由正切加法及所在象限得到；因此这里没有借用机器 `Math.PI`、`atan`、`sin` 或 `cos`。

`sincos` 保留正弦到 143 次、余弦到 142 次。相邻的偶/奇系数为零，把实 Taylor 定理分别用到 144/143 次，给出余量

$$
 \frac{|x|^{145}}{145!},\qquad \frac{|x|^{144}}{144!}.
$$

这是实函数所有阶导数绝对值不超过一所得的界，不使用形式级数收敛的数值猜测。最后与准确范围 $[-1,1]$ 取交。

若

$$
 S(x)=\sin(\vartheta_0+p x+q x^2/2)=\sum s_nx^n,\quad
 C(x)=\cos(\vartheta_0+p x+q x^2/2)=\sum c_nx^n,
$$

则由 $S'=(p+qx)C,\ C'=-(p+qx)S$ 有

$$
 (n+1)s_{n+1}=pc_n+qc_{n-1},\qquad
 (n+1)c_{n+1}=-ps_n-qs_{n-1},
$$

其中 $s_{-1}=c_{-1}=0$。代码用同一组起始正余弦区间递推，逐个包含真实系数。各片起点半径使用 **128 次半径多项式**积分，并加入下一节 $D=128$ 的严格余量；再向下一片传播。区间不确定性及所有整数舍入始终保留，未把某次高精返回的中心点设成新 $r_i$。

末锥直接用 $r_6+v(\ell-\ell_6)$，所以物理 $r_{\ell\ell}$ 准确为零。高精积分还收紧了 [R264](R264-the-common-988d-frenet-rim-covers-the-entire-outer-shoulder-cone.md) 的真半径锚点：

$$
 \begin{aligned}
 .6156127417091890580908936094540867589707723020277744768133284449736
 &<r(s_m)\\
 &<.6156127417091890580908936094540867589707723020277744768133284449738.
 \end{aligned}
$$

实际有理区间宽小于 $7.089\,10^{-94}$；上面仅给较短的向外十进制包围。它包含于 R264 已付区间内。原 16 点 Gauss 显示值 $.6156127417091892$ 不被代入任何严格系数。

## 4. 同一多项式的三组余量

以下给出源码全部有限积分和局部包围共同使用的余量证明。假设在连接展开中心到所需点的整个实区间上，$|\vartheta'|\le P$，$|\vartheta''|\le Q$，且 $\vartheta$ 为二次式。定义非负数

$$
 B_n(P,Q)=\sum_{j=0}^{\lfloor n/2\rfloor}
 \frac{P^{n-2j}(Q/2)^j}{(n-2j)!j!}.
$$

这正是 $\exp(Pz+Qz^2/2)$ 的第 $n$ 个幂系数。因此

$$
 B_0=1,\quad B_1=P,\quad
 nB_n=PB_{n-1}+QB_{n-2}.
$$

在任一实点 $x$ 展开 $e^{i\vartheta(x+z)}=e^{i\vartheta(x)}e^{i\vartheta'(x)z}e^{iqz^2/2}$，逐项取绝对值，得到

$$
 |S^{(n)}(x)|\le n!B_n(P,Q).
$$

**这里的 $B_n$ 是导数除以 $n!$ 后的上界。** 代码按上式正项递推并取有向上端。对以准确有理点 $a$ 为中心、次数 $D$ 的半径 Taylor 多项式 $P_D$，设所有所需点满足 $|\ell-a|\le H$。由于 $r'=S$，Taylor 定理分别用于 $r,S,S'$ 给出

$$
 |r-P_D|\le\frac{B_DH^{D+1}}{D+1},\qquad
 |r'-P_D'|\le B_DH^D,\qquad
 |r''-P_D''|\le DB_DH^{D-1}.
$$

三式中的多项式来自同一真实系数元组；余量不要求三次中间值点相同。局部 $D=14$。源码取

$$
 P=|p_i+q_i(a-\ell_i)|+|q_i|H,\qquad Q=|q_i|,
$$

其中每个绝对值由其整个整数区间上界代替，所以也覆盖舍入不确定性及起点位于片界另一侧的解析延拓。有限积分从片起点到区间变量 $u$ 时用 $P=|p_i|+|q_i|\sup|u|$、$H=\sup|u|$、$D=128$，同时覆盖 $u$ 的正负情形。

先计算物理偏移 $x=\ell-a$ 的系数区间，再用准确的有理数 $h^j$ 转成 $t^j$。输出每个系数为字符串整数 `lo,hi,den`，含义为 $[\mathrm{lo},\mathrm{hi}]/\mathrm{den}$。$r'$、$r''$ 在乘 $h^j$ 前先做准确整数阶数乘法；因此极窄格的高次项不会先被舍入成 $2^{-320}$，再被 $h^{-1}$ 或 $h^{-2}$ 放大。输出的全部分母明确给出，没有普通浮点端点。

如果下游把这些系数转成 $2^{-240}$ 中心和绝对球，只需把每项的端点到该中心的最大距离相加，再加入这里的准确有理余量。对 $0\le t\le1$ 这是完整一致界；下游的转换舍入也因此可显式收费。

## 5. 真 knot 小带怎样覆盖原浮点格

每个真实内部片界 $\ell_i$ 已由 320 位区间包围。接口把该区间外包为 $2^{-220}$ 格上的有理区间 $[a_i,b_i]$，再把任意请求区间在所有 $a_i,b_i$ 处分开。实际 6 个带均只有一个这样的网格单位宽；彼此不相交。

带外的每个开小区间只对应一个真实解析片。带内同时使用两侧完整二次角的解析延拓；在小带任一点，真实函数必等于其中一侧，交界处它们的 $r,r',r''$ 相同。每侧多项式和上一节余量在**整个**有理带有效，故对两侧结果取最大值给出真函数的点态包围。整个分割首尾准确等于请求端点，相邻端点逐个相等；代码用准确有理数检查，无遗漏区间。

这也覆盖原浮点格点与真片界的错位。不得根据普通浮点 midpoint 强选一个分支，也不得对分支选择函数求导并引入不存在的跳跃项；R250 需要的是原 $r,r',r''$ 的逐点值，正由两侧包围供给。实际审计包含两次转弯的四个加减速交界、两转弯间的类型变化和末直锥的起点。

## 6. 原 material 坐标也保留，不能与物理弧长混同

`physical.json` 的 SHA-256 是

`83686ff61f197e6f0eb7e41e383d18197f0573e98b4227aed56036d105951870`。

这里只读其原 `stored_domain_end`、准确末端 binary64 $r_s$ 和 $r_{ss}=0$ 三个图册字，不把旧场的拟合半径当成目标。记准确物理总长为 $L_*$，存储域末字为 $L_0$，末锥物理斜率为 $v$。原固定坐标是

$$
 \lambda=L_*/L_0,\quad \delta=r_s^{\rm saved}/v-\lambda,\quad
 h(s)=\lambda s+L_0\delta(-4t^3+7t^4-3t^5),\quad t=s/L_0.
$$

由 $B'(t)=-12t^2+28t^3-15t^4\in[-64/125,1]$ 得到严格正的 $h'$ 包围。代码验证 $.999999999<h'<1.000000001$。$h(0)=0,h(L_0)=L_*$，且末端链式斜率是原保存字，二阶链式导数为零。该坐标下同一个度量写成

$$
 g=h'(s)^2ds^2+r(h(s))^2du^2;
$$

只有物理 $\ell$ 接口的径向系数才准确是一。

`coordinate='material'` 以 $h$ 的准确五次式复合上述物理 Taylor 多项式，输出最高 70 次半径及其真正 $s$ 导数。若原物理三余量为 $e_0,e_1,e_2$，复合余量取

$$
 e_0,\qquad e_1\sup|h'|,\qquad
 e_2\sup|h'|^2+e_1\sup|h''|.
$$

分段点的 material 原像用单调二分及正 $h'$ 下界包围，再同样外包成有理小带。实际调用在 $[1.59,s_m]$ 产生 7 格，包含第二转弯减速片、末锥和二者的真交界带。其大整数分母完整保留；Python 的十进制输出长度上限只对这些本地产生的整数解除，没有截断系数或分母。R250 主接口仍使用 `coordinate='arc'`。

## 7. 复现、证据范围与输出身份

源码 SHA-256：

`79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0`。

完整 827 格按键排序的紧凑 JSON、每格加换行后连接的 SHA-256：

`c202072f3b85dca0ed1363958e8371a6113433eded478131b4bb729e0d474cee`。

包含准确端点、余量和所有覆盖核对的本次 `meridian-audit.json` SHA-256 为 `2de9a2417297e79f716b4501ce657f8faaae60ffa65f2b36c37c8553dcd117b1`。

局部运行还用独立的 150 位实数积分检查 13 个实际格中的 156 个函数值，全部落在包围中；该检查只核对实现，证明依据是上面的真实分段定义、整数有向运算、有限递推和实 Taylor 余量。末锥物理二阶导数为零、原 R264 半径包含和所有同源系数导数关系另用准确等式检查。

重现整区间审计及完整系数包：

```sh
python topics/visible-flex-held-10pct/scripts/resume_980f70e5/certified_meridian_taylor.py --audit --out /tmp/meridian-audit.json
python topics/visible-flex-held-10pct/scripts/resume_980f70e5/certified_meridian_taylor.py --left 0 --max-width 1/512 --out /tmp/meridian-complete.json
python topics/visible-flex-held-10pct/scripts/resume_980f70e5/certified_meridian_taylor.py --coordinate material --left 159/100 --max-width 1/1024 --out /tmp/meridian-material.json
```

material 最后一次实际 JSON 的 SHA-256 为 `cec4a7ba2d65fe7b59833a95a43cd8b479e9d36b550679ac69219b08853ce0b3`。`.github/workflows/held10-fixed-meridian-taylor.yml` 按上述原命令运行，留存源码身份、审计和压缩完整系数包；生成数组不进入 git 或 Release。下游也可直接导入 `Meridian`，传入任意有理子格；`--batch` 接受 `intervals` 列表。

本结果为原固定 $g$ 供应真实径向系数。整肩六分量残差、传播、完整空间位置端口、帽桥及全闭族仍须在各自的同一原始场上分别付清；本文没有把这些任务替换成半径包围。


## 公开 Actions 的同源重放回执

2026-12-03 03:32–03:33 UTC，公开工作流 [47021233103](https://github.com/Rogerhu12/math-research-public/actions/runs/47021233103) 的 job 143963157250 已全部成功。触发提交为 `9c8c158024dac4d209b68eaa432dba5e8c5f6434`；工作流实际获取并检查的主分支源码头为 `b2934d5fa58fffd2752aeb6d63a84f0b1502f208`，根及本题 README blob 仍分别为 `7995ed481ede27c17bd5bc67b80604612403a328`、`97184886944bc839ebc52d95162523125f9608c8`。

审计、整个原弧长区间的系数包，以及穿越最后真实分段点的 material 调用均成功。两次系数调用在日志中报告同一源码 SHA `79caf94fe8eba2a67d6298e702904b3a5fc9241f39d6ce3722d238a50dbd56b0`。material 输出 SHA 再次为 `cec4a7ba2d65fe7b59833a95a43cd8b479e9d36b550679ac69219b08853ce0b3`；整个弧长区间作为一个完整 JSON 文件输出的 SHA 为 `f061a5c1f096bcdbadc9e1d804670ff840f776df510f5d112746ab0daf73fc0f`。后一项的封装与上面逐格 JSON 换行流不同，故二者使用各自明确的身份。

完整工件为 [15681354154](https://github.com/Rogerhu12/math-research-public/actions/runs/47021233103/artifacts/15681354154)，名称 `held10-fixed-meridian-47021233103-1`，ZIP 大小 27558590 字节，SHA-256 为 `a7fb37f0735cc6577a69140f6748e6d1bc6dea962d566d28d77312dea15029ba`。它保存审计、实际源码身份、完整弧长系数和 material 末段系数；上述成功与文件身份来自实际 job 日志及 artifact 元数据，不把尚未逐字下载的内部审计 JSON 另声称为一次新的 hash 比对。此回执只是本条既有定理的同源恢复，不另算一个数学精化层。
