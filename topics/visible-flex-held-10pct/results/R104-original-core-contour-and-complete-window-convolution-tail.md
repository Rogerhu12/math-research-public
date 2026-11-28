# R104：原 r4 真材料曲率尾：正常角消 Jacobian、复平移与完整窗卷积

**可信度：已证明的条件估计；已在真实完整 $\lambda=.256/M32$ 系数上执行精确有理计算。** 本条收紧 [R102](../results/R102-true-material-core-finite-Fourier-tail.md) 的实际有限尾常数。主窗仍是原 degree 9、$r=4$，同一支持函数的全部 32 系数、同一真实材料曲率定义均不变。新计算不作曲线采样、不调用核心有限积分、J、BVP 或 native；没有把原 metric 未过的来源晋级。

新增步骤是先在基础曲率的 Fourier 积分中准确消去弧长 Jacobian，以有限支持多项式的整函数表达支付指数系数界，再与原窗的全部频率卷积。它只给真曲率 $\kappa_\lambda$ 的尾；完整位置 $\Gamma$ 仍需对 $\Gamma'=i e^{i\int\kappa_\lambda}$ 的指数积分重建另付责任。

## 1. 正常角中的准确 Fourier 积分

沿用 R102 的有限支持输入，写

$$
c_j=(9j^2-1)a_j,\qquad
\rho(\phi)=1-\sum_{j=1}^m c_j\cos(3j\phi),
$$

$$
u(\phi)=\phi-\sum_{j=1}^m\frac{c_j}{3j}\sin(3j\phi),
\qquad u'=\rho>0,\qquad
\kappa_0(u(\phi))=1/\rho(\phi).
\tag{1}
$$

所有有限系数按实际 binary64 的准确有理数解释。充分条件 $A=\sum|c_j|\le8/9$ 已由该完整输入核对。$u(0)=0$、$u(2\pi)=2\pi$。因此对任意整数 $n$，

$$
\widehat{\kappa_0}_n
=\frac1{2\pi}\int_0^{2\pi}\kappa_0(u)e^{-inu}\,du
=\frac1{2\pi}\int_0^{2\pi}e^{-in u(\phi)}\,d\phi.
\tag{2}
$$

特别地 $\widehat{\kappa_0}_0=1$。式 (2) 是 $\kappa_0\,du=d\phi$ 的准确抵消，没有把逆函数的导数换成采样值。三重周期性使非零系数只可能位于 $n\in3\mathbb Z$。

## 2. 不要求复反函数分支的指数上界

固定任意 $\eta>0$，定义

$$
\delta(\eta)=\eta-\sum_{j=1}^m
 \frac{|c_j|}{3j}\sinh(3j\eta).
\tag{3}
$$

若已证 $\delta(\eta)\ge\delta_*>0$，则

$$
|\widehat{\kappa_0}_n|\le e^{-|n|\delta_*}\quad(n\ne0).
\tag{4}
$$

**证明。** (2) 的被积函数是正常角 $\phi$ 的整函数。又因 $n$ 为整数，$e^{-in u(\phi)}$ 以 $2\pi$ 为周期，故矩形围道两条竖边准确抵消。$n>0$ 时将路径平移至 $\phi-i\eta$。有限三角多项式直接给

$$
\operatorname{Im}u(\phi-i\eta)
\le-\eta+\sum_j\frac{|c_j|}{3j}\sinh(3j\eta)
\le-\delta_*.
$$

所以被积函数模不超过 $e^{-n\delta_*}$。$n<0$ 时向上平移，完全同理。路径长度为 $2\pi$，与 (2) 的归一因子抵消，即得 (4)。这里不需要在复条带内定义 $u^{-1}$，也不需要假定 $\rho$ 在整条复围道不为零；实轴的 $\rho>0$ 只用于 (2) 的变量替换。旧真核心 oracle 的复反函数和 GL 误差责任没有被本证明取代。

由于 $\delta'(0)=1-A>0$，数学上总存在足够小的正移距。本次可执行入口只在一个明确的有限有理候选集里选取已证正值，若该有限集不成功就真实拒绝；没有将存在性当成有限搜索成功。

令 $q$ 是 $e^{-3\delta_*}$ 的严格上界且 $0<q<1$。写

$$
\mu=\kappa_0-1,\qquad \widehat\mu_0=0,
\qquad |\widehat\mu_{3j}|\le q^{|j|}\quad(j\ne0).
\tag{5}
$$

这已避免 R102 在此基础曲率部分的高阶反函数导数常数，但仍是系数上界，不是实际 Fourier 系数求值。

## 3. 原 degree 9 窗的完整系数上界

记 $U=1-W_4$。与 R100/R102 相同，$U$ 在每周期 $T=2\pi/3$ 的保护窗为 1、外侧为 0，中间是同一个 degree 9 多项式。设 $J=2S+b$。它的均值准确为 $J/T$；采用 $\pi_-=333/106$ 后，

$$
|\widehat U_0|=J/T\le w_0:=3J/(2\pi_-).
\tag{6}
$$

因为 $U\ge0$，任一系数的模不超过这个均值。在完整 $2\pi$ 周期 $U$ 有三次上升和三次下降，总变差为 6，所以对 $l\ge1$，

$$
|\widehat U_{3l}|\le \frac1{\pi_-l}.
\tag{7}
$$

还可以准确使用所有高阶端点跳跃。单位窗的导数为
$w_4'(t)=630t^4(1-t)^4$。$U$ 为 $C^4$，每条过渡片的 degree 9 多项式在第 $j=5,\ldots,9$ 阶导数的两端跳跃绝对值为
$630\binom4{j-5}(j-1)!/b^j$。完整周期共十二个端点，因此令

$$
J_j=12\cdot630\binom4{j-5}(j-1)!/b^j,
\qquad 5\le j\le9.
\tag{8}
$$

对每条多项式片连续分部积分，等价地对其分布导数计入全部端点原子，得到

$$
|\widehat U_n|\le\frac1{2\pi_-}
 \sum_{j=5}^9\frac{J_j}{|n|^{j+1}}
\qquad(n\ne0).
\tag{9}
$$

没有只保第一个跳跃，也没有把分片多项式误作全局解析函数。于是对正频率索引 $l$ 选取偶对称的正上界

$$
w_l=\min\left\{w_0,\frac1{\pi_-l},
 \sum_{j=5}^9\frac{J_j}{2\pi_-3^{j+1}l^{j+1}}\right\},
\qquad w_{-l}=w_l.
\tag{10}
$$

可把各 $w_l$ 再向上舍入为 dyadic 数，包含关系保持。本次没有计算实际窗口 Fourier 系数的三角函数，而是使用 (10) 的全角解析上界。

## 4. 有限 head 与所有未计算窗口频率

为 $s=0,1,2$ 定义正频率尾的上界 $T_s(L)$，使

$$
\sum_{l>L}(3l)^s|\widehat U_{3l}|\le T_s(L),
\qquad L\ge0.
\tag{11}
$$

本次先精确计算有限 head $1\le l\le H$ 的 (10)，$H=512$。剩余无穷尾使用 (9) 和

$$
\sum_{l>H}l^{-p}
\le(H+1)^{-p}+\frac{(H+1)^{1-p}}{p-1},\qquad p>1.
\tag{12}
$$

因此当 $L\le H$ 时，$T_s(L)$ 是有限 head 的相应后缀和加 (12) 控制的全部无穷尾；当 $L>H$ 时直接用同一幂尾式。定义完整加权 Wiener 范数上界

$$
A_0^U=w_0+2T_0(0),\qquad
A_s^U=2T_s(0)\quad(s=1,2).
\tag{13}
$$

常数项只在 $s=0$ 出现，高度或其它模型均值没有进入本一维窗问题。$H$ 是有限计算的分界，不是把真实频率截成 $H$；(12) 明确保留所有剩余项。

## 5. 完整基础曲率与原窗的无限卷积

目标 $k=1/2$，真补偿常数 $\beta$ 沿用同一实际 r4 定义及 R102 的真积分上界 $0\le\beta\le B_\beta$。由原曲率公式，

$$
\kappa_\lambda=\kappa_0+\lambda\beta
 -\lambda U(\kappa_0-k+\beta).
$$

对 $n\ne0$，使用 (5)，准确得到

$$
\widehat{\kappa_\lambda}_n
=\widehat\mu_n
 -\lambda\{(1-k+\beta)\widehat U_n
                    +\widehat{U\mu}_n\}.
\tag{14}
$$

其中 $1-k+\beta>0$。$\kappa_0$ 的常数系数是准确的 1，不能删去，也不能将 $\beta$ 换成有限 GL 的近似值。

设绝对材料频率截止为 $K$，$L=\lfloor K/3\rfloor$。对 $p=0,1,2$ 定义完整几何尾

$$
G_p(L)=\sum_{j>L}(3j)^p q^j.
\tag{15}
$$

令 $a=L+1$、$r_q=(1-q)^{-1}$，它们的准确闭式为

$$
\begin{aligned}
G_0(L)&=q^a r_q,\\
G_1(L)&=3q^a(ar_q+qr_q^2),\\
G_2(L)&=9q^a(a^2r_q+2aqr_q^2+q(1+q)r_q^3).
\end{aligned}
\tag{16}
$$

对一个 $1\le j\le L$，正、负外侧输出分别要求窗口索引 $l>L-j$ 和 $|l|>L+j$。用 $(3|l+j|)^s\le\sum_{t=0}^s\binom st(3j)^{s-t}(3|l|)^t$，得

$$
D_s(L,j):=\sum_{t=0}^s\binom st(3j)^{s-t}
                  \{T_t(L-j)+T_t(L+j)\}.
\tag{17}
$$

两种符号的基础曲率系数合计不超过 $2q^j$。对于**所有** $j>L$，直接付完整窗范数 (13) 和准确几何尾 (16)，不用一个未证的有限截断。于是

$$
\begin{aligned}
C_s(L):={}&2\sum_{j=1}^Lq^jD_s(L,j)\\
 &+2\sum_{t=0}^s\binom st A_t^U G_{s-t}(L)
\end{aligned}
\tag{18}
$$

满足

$$
\sum_{|n|>K}|n|^s|\widehat{U\mu}_n|\le C_s(L).
$$

式 (18) 中窗口负频率、基础曲率负频率及其对外侧输出的两条路径都已计入。卷积和可交换次序，因为 (5) 指数可和、(9) 到二阶仍绝对可和。最后，

$$
\boxed{\displaystyle
\left\|\partial_u^s\sum_{|n|>K}
       \widehat{\kappa_\lambda}_n e^{inu}\right\|_\infty
\le 2G_s(L)+\lambda\{2(1-k+B_\beta)T_s(L)+C_s(L)\},
\quad s=0,1,2.}
\tag{19}
$$

这不是简单把“两个函数各自的小尾”相乘；(17)/(18) 明确保留一个因子的低频把另一个因子移入外侧输出的贡献。

## 6. 有理执行与真实收紧量

源码 `analytic/true_material_core_contour_convolution_tail.py` 的 SHA 为 `48c99bc5b64d7c5689baf51b299914242bbdc2c5eb06ad83403c7b16b737fd6c`。它通过 R102 的独立 metric-failing 完整返回 reader，重新绑定同一真实来源的完整系数、raw/physical、参数、原模型源码和已完成 R102 报告 SHA；没有放宽 `accepted_original`，也没有重做 R102 的导数多项式计算。

所有界采用 `Fraction`。$\sinh x$ 用正 Taylor 级数加严格几何比尾，上界再向上舍入至 $2^{-160}$ 网格；$e^{-3\delta_*}$ 用正指数级数下界的倒数得到上界。窗系数、正尾与有限正累加允许向上舍入至 $2^{-128}$ 网格；每次都是扩大包含区间。浮点值只用于最终显示和时间/RSS 记录，不参与上界的成立判定。

实际输入保持 R102 的完整 $\lambda=.256/M32$ 返回：run SHA `e0d745d22d9079014073a58ebdab8d6aef2b4a192efe20c5cd64e14076a08ea9`，raw SHA `cadad1a16ffc72a712994e62bc7151436f33a0631b015d3291c0f1d6d0a1cb93`，physical SHA `b1c79a3701d8352484b8fdb276adf760b7947894fe845ca7413a7969ac0fdcc2`。其原 metric 为 `1.285293759938772e-6`，仍未通过 $10^{-6}$ 门。

真实调用 `4a6c29` exit 0，实际用时 0.697584 s，峰 36556 KiB。从十个明确的 dyadic 候选中选出 $\eta=1/16$，得到严格 $\delta_*$ 的显示值约 `0.026100864165371208`。完整准确有理结果仅在 scratch：

`held10-analytic-work/actual-r4-contour-convolution-tail-20261128-a/report.json`

SHA `76fbeb8e539f86f4f35d3c3d59f24896bb1c277af5df08e3f9ec7075eecc690d`。

几个可比较的标量如下；它们都是**上界的显示值**，不是实际曲率误差或区间端点：

| 材料频率截止 $K$ | 新曲率值尾界 | 新界 / R102 同量旧界 | 新二阶曲率尾界 |
|---|---:|---:|---:|
| 97 | 3.7176343652 | 0.0166445074 | 76071.673204 |
| 193 | 0.3035043720 | 0.0430775784 | 17030.428284 |
| 577 | 0.00001369738321 | 0.0004709995584 | 5.287553531 |

全部已计算 $K=97,145,193,289,577$、$s=0,1,2$ 的新上界均严格小于同一实际系数的 R102 对应上界。这个判断直接比较有理数，不依赖表中显示小数。报告的完整系数、候选列表及可再生尾数组不进 Git；小记录只保源码、参数、执行、SHA 和标量摘要。

## 7. 已付范围与继续方向

式 (19) 已真实改善同一完整实际输入的曲率尾，但在当前 $K=97$ 仍不足以支付 $10^{-6}$ 级误差。不能把“比 R102 收紧约六十倍”误写成实际曲率误差缩小六十倍，更不能把它转换成已通过的前缀 metric。

当前证明没有把平坦后的 $\Gamma$ 宣称为全局解析函数。其窗口接头仍只有有限正则性；由 $\Phi'=\kappa_\lambda$ 再重建 $e^{i\Phi}$ 的完整卷积、位置积分和共同中心，都需独立常数。有限 GL 位置、独立 supplied jets、计算角 $\psi$ 的组合、完整纠正场及非线性 Frenet 速度也不在本条里被消去。尤其主线 scalar bin $3M=96$ 的含义仍按 R103 和真实单格诊断解释，不把材料曲率频率与该 Gram bin 混同。
