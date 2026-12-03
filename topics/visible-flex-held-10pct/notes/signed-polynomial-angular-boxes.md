# 完整径向多项式上的严格全角闭盒

该入口服务于原 R250/R286 有号多项式证书的局部角向收费。
它直接复用已登记的 Laurent 系数和径向 Bernstein 凸包理论，
不更换原场、原角图、原度量或任何径向数据，也不将有限点采样
当作完整角盒的证明。

## 接口与覆盖

模块为
[`certified_signed_angular_boxes.cjs`](../scripts/resume_980f70e5/certified_signed_angular_boxes.cjs)。

~~~js
const A = require("./certified_signed_angular_boxes.cjs");
const result = A.enclose(poly, { boxes: 128, frequency: 2 });
const [lo, hi] = result.ranges[j]; // exact integers divided by result.scale
const whole = A.globalRange(result);
const jsonReady = A.serializable(result);
~~~

`poly` 是冻结 `certified_signed_polynomial.cjs` 的
`P.Poly`。`frequency:2` 表示原 Laurent 词
$\exp(2ik\xi)$；`frequency:1` 表示 $\exp(ik\xi)$。
每种情形都覆盖完整 $\xi\in[0,2\pi]$，没有默默把空间向量的奇模
放进一个仅覆盖半圈的表。

对 $B=$ `boxes`，第 $j$ 个闭盒准确为

$$
 [\,2\pi j/B,\ 2\pi(j+1)/B\,],\qquad j=0,\ldots,B-1.
$$

相邻盒共同包含端点；首末端按原周期相同。每个盒同时覆盖完整
径向局部变量 $0\le t\le1$。默认 $B=64$，可用 128；
入口接受 4 至 4096 的二次幂。输出 `ranges` 是 BigInt
上下界，公共分母准确为 $2^{240}$。
序列化接口另写出每盒端点占一整圈的准确有理数。

原多项式核 SHA
`4461444a24cdcf6a2287c87144de30785e86302a47167714c3eec92dee38bb88`
保持原样，新模块只导入它。

## 每一径向 Bernstein 行的有号角包围

设中心多项式为
$P_c(t,\xi)=\sum_{j,k}a_{jk}t^j\exp(i f k\xi)$，其中 $f=1$ 或 2，
并保留原对象共同的实/虚相位。原完整余量满足
$|P-P_c|\le\epsilon$。

先按原次数 $n$ 作准确的径向 Bernstein 变换。每个系数是

$$
 b_{ik}=\sum_{j=0}^{i}
 \frac{\binom ij}{\binom nj}a_{jk}.
$$

实现对每行使用各 $\binom nj$ 的准确最小公倍数作共同分母，
先合完整有号整数，再在需要上下界时向外取整。
它没有先对各径向项或各角项取绝对值。

固定一行，记其真实角多项式为 $b_i(\xi)$。
对第 $j$ 个角盒，中心为 $\xi_j=(2j+1)\pi/B$，
半宽为 $\pi/B$。代码计算有向区间

$$
 b_i(\xi_j)\in[c_-,c_+],\qquad
 b_i'(\xi_j)\in[d_-,d_+].
$$

若该行的实余弦或正弦幅度为 $\alpha_k$，则准确的全角导数界为

$$
 D_1=\sum_{k\ne0}f|k|\,|\alpha_k|,\qquad
 D_2=\sum_{k\ne0}(fk)^2|\alpha_k|.
$$

取 $q_B=355/(113B)>\pi/B$。
均值定理与完整二阶 Taylor 余项分别给该盒上的两个有效半径

$$
 R_{\rm Lip}=q_BD_1,\qquad
 R_{\rm Tay}=q_B\max(|d_-|,|d_+|)+\frac{q_B^2}{2}D_2.
$$

所以可以使用
$R=\min(R_{\rm Lip},R_{\rm Tay})$，得到
$[c_--R,c_++R]$。实现还与该行原全角常数项加系数绝对和的
有效区间相交；相交不可能排掉真实函数值。

最后对全部径向 Bernstein 行取上下界的并包，
再加原完整函数球 $[-\epsilon,\epsilon]$。
Bernstein 权非负且和为一，故结果覆盖该闭角盒和整个径向闭格。
原 `p.error` 只在最后加作函数余量，完全没有被求角导或径向导；
因此该入口不要求这个余量本身有已知可微性或解析频带。

## 有向三角中心与全部舍入

三角表直接使用原 $2^{-240}$ 有向四则运算和平方根，
从 $\cos(\pi/2)=0$ 反复作半角式

$$
 \cos(\alpha/2)=\sqrt{(1+\cos\alpha)/2}
$$

得到准确包含 $\cos(2\pi/(2B))$ 的区间，再由正平方根得到
对应正正弦。以有向旋转递推生成全部 $2B$ 次单位根。
每个角盒中心的频率 $fk$ 都准确使用表下标
$fk(2j+1)\bmod 2B$。这里没有调用普通浮点 `sin/cos`，
也没有把小数近似的盒中心冒作准确角度。

所有三角递推误差都在区间端点中累计。
中心值、中心导数与 Bernstein 有理权的乘法先作准确整数和，
再按真实共同分母一次向外取整。
Taylor 半宽用准确有理上界 $355/(113B)$，不作二进制宽度猜测。
已有固定 $\pi$ 上界及原有向平方根核继续使用，不重复推导已登记的
一般 Laurent–Bernstein 理论。

## 用于原分母与后验传播

可以在同一第 $j$ 个角盒分别取原 $J$、原 $N$ 的范围，
并对同一个完整残差分子取该盒范围，以得到
$Jr^2N^2$ 的正下界和残差商上界。
只有实际盒中 $J>0$、$N$ 与零分离时才能相除；入口本身不替调用者
假定这些符号。真实 r 的所有 Taylor 或 knot-band 余量仍须已包含
在输入多项式球中。

将这些盒上的商界再取全角最大，就可继续使用 R286 的完整角圆
后验传播。若试图分盒沿变图特征线传播，仍必须另证特征段留在
已支付的盒内；本入口没有取消那项条件。
空间 radius、support 等多项式表达式也可用相同闭盒界，
`frequency` 必须与该表达式的实际 Laurent 词相同。

## 独立准确核对及身份

新入口源码 SHA-256 为

`ffdbde1acbd6c9bcb13e23e1b3e711eaf1d582bd16940d0dbb7e53ae0eb2687d`，

已在提交 `2a5571c6c86fe4fe03ca6154c0ad56b3b4d5fad1` 保存。
核对源码
[`verify_signed_angular_boxes.cjs`](../scripts/resume_980f70e5/verify_signed_angular_boxes.cjs)
的 SHA 为

`7ba1e2012bf7a3e0bda5e93eefc80b7d9f585349413c7e979d57c501cfe5a301`。

核对直接在原幂基上作独立有理运算，并用准确
$1,0,-1,\pm\sqrt{1/2}$ 的三角值计算原函数。
对两种实/虚相位、两种频率步长、64/128 两种分区、
$t=0,1/3,1$、八个准确角端点及函数余量的两端，
同时检查两个相邻闭盒，共 768 个准确包含检查全部通过。
另有 768 个常值函数球的逐盒保持断言全部通过。
这些是真实可用 JavaScript 环境中的执行结果，未声称终端或云已运行。

最后使用准确恒等式

$$
 2+2\cos x+\cos2x=2(\cos x+1/2)^2+1/2
$$

检验分母相关性的实际作用。原全角系数绝对和给下界 $-1$；
新完整盒得到：

| 频率步长 | 闭盒数 | 全域严格下界大于 |
|---|---:|---:|
| 1 | 64 | $.49040899$ |
| 1 | 128 | $.49768705$ |
| 2 | 64 | $.46281527$ |
| 2 | 128 | $.49040899$ |

四项上界均准确为 5。取负号的同一例子也得到完整严格负上界，
而旧全角范围不能证明其与零分离。
这说明入口确实保留了相位相关性；它不是实际肩的数值证书。
实际原场的任何改进必须另由调用者的完整盒回执支付。
