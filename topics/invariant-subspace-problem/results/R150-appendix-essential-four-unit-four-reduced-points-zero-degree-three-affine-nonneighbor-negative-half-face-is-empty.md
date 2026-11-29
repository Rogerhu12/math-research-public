# R150：三邻仿射 D 列的整个负半权面排空，及 1+2d 的普通单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 在三邻、原 $m\ne0$、四活动点完整 $K_4$ 的同一原商中，若非邻点 D 的列对三个邻值为仿射函数，则整个 $d=-1/2$ 闭面为空，包括其全部代数厚度。因此 $1+2d$ 在该仿射原商中是普通单位。本结论使用新九标签来源的唯一首次精确执行；全部原 mean、完整 D 交叉项和同一个原 $m$ 的节点来源均已保留。它不排除整个仿射面、一般完整 $K_4$，也不宣称普通 ISP 已完成。

## 1. 原范围、依赖及普通商

依赖：

- [完整孤立零点原 N/P 与节点字典](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md)；
- [常数 D-star 整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-constant-nonneighbor-star-is-empty.md)；
- [比例 D/U 列整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-proportional-nonneighbor-and-zero-columns-is-empty.md)；
- [仿射 D 列内部三角和为原单位](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-column-triangle-sum-is-a-unit.md)；
- [负半权面全部原 mean 单参数恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-half-negative-weight-all-means-univariate-recovery.md)。

原活动权 $a,b_{\rm wt},c,d$、六条活动 Gram 边、$m$、三个 $v_i=U_i/(2m)$、三个 $v_i-1$ 和邻值差均为已付普通单位。置
$$
n=1-d,\qquad R=1-2d,\qquad
e=v^2-v,\qquad u=\sigma_1-1,\qquad z=v_Av_Bv_C.
$$
内部矩阵、内部三角和与混合量是
$$
\mathsf A=G_\triangle\operatorname{diag}(a,b_{\rm wt},c),\qquad
s=\mathsf A1,\qquad f=\tfrac12\tau_\triangle s,\qquad
\ell=\tau_\triangle(vs)-f.
$$
仿射列写为 $G_{iD}=\alpha+\beta v_i$。前两条闭面排除使 $\alpha,\beta$ 在仿射原商中成为普通单位；用实际 $\alpha$ 规范后
$$
\alpha=1,\qquad \beta=-2n/3.
\tag{1}
$$
这里 (1) 由同一原 $P_D$ 取得，故 $n$ 也为单位。前篇已经支付 $f$ 为单位。

“普通”始终指在只反演已付原单位的坐标环中，由原方程的有限加法、乘法和这些单位的逆得到。以下不以点值非零代替普通单位，不将零理想改成其根理想。

## 2. 负半权面的完整恢复与全部已付头

加入整个闭面 $1+2d=0$，则
$$
d=-\tfrac12,\quad n=\tfrac32,\quad R=2,\quad
G_{iD}=1-v_i.
\tag{2}
$$
为避免和活动权混淆，以下 $b$ 是新参数：
$$
k=2f-1,\qquad b=k-1,\qquad A=b+2=k+1,\qquad \lambda=Au.
$$
前置恢复在本面已经普通支付 $b,A,\lambda$ 为单位。定义
$$
K=(b-1)(b-3),\quad T=9b^3-40b^2+25b-12,\quad
J_2=13b^2-53b+24,
$$
$$
S=(b-4)T+3J_2,\qquad K_0=-b^3+b^2-2b+6,\qquad
V=K_0T-b(2b-3)S.
$$
前篇不是略去 $K,T$ 的零面：它分别以原三个 mean 的普通恒等式排除 $b=1,b=3,T=0$，然后由 $V=\lambda KT$ 支付 $V$。故整面上全部有理分母只用
$$
W_{\rm base}=bAKTV.
\tag{3}
$$
准确恢复为
$$
p=-\frac{2bS}{AT},\qquad \lambda=\frac{V}{KT},\qquad
u=\frac{\lambda}{A},\qquad z=-\frac{\lambda b}{3A^2},
$$
$$
t=\frac{p-b}{6},\qquad
h=\frac{AK(2S+AT)}{2V},\qquad J=-\frac ST,\qquad w=h+J.
\tag{4}
$$
这些与原 $t=zh,\ J=Ap/(2b)$ 严格相同。没有反演 $h,p,J_2$，也没有选取 $\Phi$ 的某个根。

同一三点评价代数为
$$
F_3(X)=X^3-(u+1)X^2+(u+3z)X-z.
\tag{5}
$$
前篇全部 mean 的七次来源是
$$
\Phi=6bJ_2^2+3b(b-3)J_2T-(3b-4)T^2.
\tag{6}
$$
本次执行没有仅用 (6) 投影：它保留下面三个完整原 mean，准确形成全部节点，且把 (6) 的原乘子消回。

## 3. 真实四点矩阵和八个原来源

在基 $(1,v,e)$ 中，令
$$
B=
\begin{pmatrix}
(2b+p)/3&2-p&-J\\
2-p&3p-2A&2h+3J\\
-J&2h+3J&p/z
\end{pmatrix},\qquad
H=\begin{pmatrix}3/2&1/2&0\\1/2&1/2&0\\0&0&-z\end{pmatrix}.
$$
实际内部算子为 $\mathsf A=BH$，完整四点矩阵和双线性形式为
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&(-1/2,\,1/2,\,0)^{\mathsf T}\\
(1,\,0,\,0)&0
\end{pmatrix},\qquad
H_{\rm full}=H\oplus(-1/2).
\tag{7}
$$
这是真 D 列及其原伴随块。对真实行 $G_i$，前三坐标是 $B(1,v_i,e_i)^{\mathsf T}$，D 坐标是 $1-v_i$。因此全部 D 边均进入以下原运算：
$$
d_{\rm vec}=\mathsf D1,\qquad F=\tfrac12\tau d_{\rm vec},
$$
$$
E_i=\tau(G_i^2)-2(\mathsf Dd_{\rm vec})_i-2d_i^2+4Fd_i,
\tag{8}
$$
$$
N_B(X)=\tfrac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2+\tfrac14\tau(X\mathsf DX),
$$
$$
P(X)=\tfrac12\tau X^3-\tfrac32(\tau X)\tau X^2+(\tau X)^3.
\tag{9}
$$
特别 (9) 的最后二次项按整个 $H_{\rm full}\mathsf D$ 计算；没有去掉 D 交叉项。

只用同一首一 (5) 回到基 $(1,v,e)$，记
$$
E=E_0+E_1v+E_2e,\quad
N_B(G_i)=N_0+N_1v_i+N_2e_i,\quad
P(G_i)=P_0+P_1v_i+P_2e_i.
$$
原节点始终是
$$
\mathcal H_i=N_B(G_i)+4m^3v_i^2,\qquad
\mathcal C_i=P(G_i)+8m^3v_i^3.
$$
由 $v^2=v+e$ 与 $v^3=z+(1-3z)v+(u+1)e$，固定八个原来源为
$$
\begin{aligned}
S_1&=E_0,&S_2&=E_1,&S_3&=E_2,\\
S_4&=N_0,&S_5&=N_1-N_2,\\
S_6&=P_0-2zN_1,\\
S_7&=P_1-2(1-3z)N_1,\\
S_8&=P_2-2(u+1)N_1.
\end{aligned}
\tag{10}
$$
后五项分别是原
$\mathcal H_0,\mathcal H_1-\mathcal H_2,
\mathcal C_0-2z\mathcal H_1,
\mathcal C_1-2(1-3z)\mathcal H_1,
\mathcal C_2-2(u+1)\mathcal H_1$。
只有同一个 $m$ 的贡献被抵消，没有给三个节点分别选根。

第九标签为 $\Phi$。实际执行验证的准确原乘子是
$$
q=9bE_0+3bE_1,\qquad j=-4b^2E_2,
$$
$$
m_{\rm src}=18bA\left[
(E_0+E_1)/2-(u+2/3)(3E_0+E_1)/4
\right],
$$
$$
\boxed{\Phi=\frac{T^2}{6b}
\left[m_{\rm src}+\tfrac32j+\tfrac32(\lambda+b-2)q\right].}
\tag{11}
$$
这是 (4) 上的有理恒等式，不是只在 $\Phi=0$ 后相等。每个分母都只含 (3) 的已付单位。

## 4. 唯一首次精确返回

冻结源为
[完整九标签首次源](../notes/2026-11-29-r150-affine-D-negative-half-nine-original-sources-first-8542.py)，输入为
[同源输入及普通返回规则](../notes/2026-11-29-r150-affine-D-negative-half-nine-original-sources-first-8542-input.md)。

源码 Git blob：
$947cf1afd807ba75ea9801eb35a35ebd36ad08e0$；
21647 字节；SHA256：
$8e2f52e2662d34ae3d3f7173a0319032a1d5447aebdbe5b3c3792a0c336e1ef9$。

输入 Git blob：
$689790cbfb8f78f39b905acdf672af0e72c34a65$；
8829 字节；SHA256：
$c45e1ca372c894926dda18584169a06f414e31b97b7dfc6d82c856184da2f6c8$。

原生唯一首次 invocation 为
$affine\text{-}D\text{-}negative\text{-}half\text{-}nine\text{-}first\text{-}3781\text{-}8542$，
固定源提交
$685d0048fe4299a9801e9a5d2ebf24b5cda866ee$。
这次不是 Actions 程序；它是 root 登记后的一次原生标准库执行。

| 实际字段 | 返回 |
|---|---|
| 开始 UTC | 2026-11-29 18:01:52.477509 |
| 结束 UTC | 2026-11-29 18:01:58.222519 |
| 实际外层时间 | 5.744851702998858 秒 |
| 退出码 / 峰值 RSS | 0 / 16768 KiB |
| Python / 依赖 | 3.12.14 / 仅标准库 |
| 内层 / 地址空间 / 外层界 | 120 秒 / 1 GiB / 135 秒 |
| 尝试次数 / 数学重试 | 1 / 0 |
| stdout / stderr | 7411 字节 / 0 字节 |

stdout SHA256 为
$8b3484b24dc10c0ce663b84afe0fe139a801427d431de67694328fa006e6a616$。
未追加任何运行。

在进入联合 Euclid **之前**，程序已形成 (10) 的八源、(11)、全部分母付款，以及预定的三项原单位
$\det\mathsf A,\operatorname{disc}(F_3),N_1$。
其中 $N_1=-4m^3$ 模原 $\mathcal H_1$，不是未证明的逆。实际九源的约分分子／分母次数依序是：

| 来源 | 分子次数 | 分母次数 |
|---|---:|---:|
| $E_0$ | 17 | 17 |
| $E_1$ | 17 | 17 |
| $E_2$ | 16 | 16 |
| $N_0$ | 23 | 21 |
| $N_1-N_2$ | 29 | 27 |
| $P_0-2zN_1$ | 33 | 31 |
| $P_1-2(1-3z)N_1$ | 33 | 31 |
| $P_2-2(u+1)N_1$ | 38 | 36 |
| $\Phi$ | 7 | 0 |

全部形成的 checkpoint 时间为 5.617840267994325 秒。随后同一个完整联合 Euclid 返回
$$
\boxed{\gcd(n_1,\ldots,n_9)=1.}
\tag{12}
$$
这里 $S_i=n_i/d_i$ 是精确约分有理来源，第九项为 $\Phi$。实际 monic gcd 的升序有理系数为 $[[1,1]]$；返回时间为 5.644690985995112 秒。

冻结目标是 $W^{\deg g}$；这次 $\deg g=0$，所以目标就是 **1**。额外三个单位虽已全部形成并付款，终端没有使用它们的正次幂。

程序实际逐项核回：
$$
\sum_{i=1}^9A_i(b)n_i(b)=1,\qquad
\sum_{i=1}^9A_i(b)d_i(b)S_i(b)=1.
\tag{13}
$$
再通过 (11) 消去第九个原标签，并清每个已经付款的分母，实际核回全部八原分子：
$$
\boxed{\sum_{i=1}^8B_i(b)n_i(b)=D_{\rm clear},\qquad
D_{\rm clear}\in\mathbb Q^\times.}
\tag{14}
$$
实际 $D_{\rm clear}$ 次数为 0。小报告没有打印其数值，故这里只使用已核的非零有理常数事实，不补造其数值。

最后八个普通乘子中，仅第 1、2、4 项非零，次数分别为 31、31、6；第 3、5、6、7、8 项均为零。完整八项仍全部参加最后逐项乘回。也就是说，这一次完整返回最后已由两个实际 mean 系数和实际 $\mathcal H_0=N_0$ 支付；其余来源未被省略或提前抽掉。

实际三项非零普通乘子的 SHA256 分别为：

- 第 1 项：$2f8bd1d1ae2fe91b8637cd7591ea63b6180f025c981f68293fd4b6483a543249$；
- 第 2 项：$c1eea10b2a14d44c38de9f21c292a43ef9914b6d57ac8b0213485a007edb1058$；
- 第 4 项：$723a63d0939b7de2bd26f7f767efcae3420c9b7265530fbf1e17bd64e8c007bf$。

$D_{\rm clear}$ 的 SHA256 为
$2040fab26e83d2c067d5916e5617e7ec25df83cccf19a311e9eea3444cda47cf$。
最终完整科学返回为 SUCCESS，时间 5.677996851998614 秒，八源普通乘回、同一有理原来源乘回、Phi 原 mean 消回、所有分母付款字段均为 true。

## 5. 回到整个原闭面：不是仅排必要曲线的点

在加入 $1+2d=0$ 的原商中，(3) 的因子都是此前以完整普通来源支付的单位。因此 (4) 给的是该原商内的有理表达；不是只对某个稠密开集或约化点集有效。

(10) 的来源是完整原方程的必要组合，(11) 又是它们的准确原组合。于是 (14) 经同一代入回到这个原商，右边仍是非零有理常数，左边在原理想中。除以该常数即得普通 $1$。前篇对全部消元头零面的付款保留了厚度，所以这条返回覆盖整个 $d=-1/2$ 闭面。

记只局部化已付原单位的仿射坐标环为 $\mathcal R_{\rm aff}$，完整原理想为 $I_{\rm aff}$。上述证明给
$$
1\in I_{\rm aff}+(1+2d)\mathcal R_{\rm aff}.
\tag{15}
$$
故存在原有限普通组合 $J\in I_{\rm aff}$ 和 $B\in\mathcal R_{\rm aff}$，使
$$
1=J+(1+2d)B.
\tag{16}
$$
因此 $B$ 的像是 $1+2d$ 在 $\mathcal R_{\rm aff}/I_{\rm aff}$ 中的真逆。没有使用取根理想、零点判据或“复点都不存在所以可除”的替代步骤。

## 6. 新单位之后的整个仿射面原恢复

列出可以立即使用、但不额外排空余图的原后果。仍取 $\alpha=1$，令
$$
\mu=\tau_\triangle(1+\beta v)=n+\beta/2,\qquad
Q=\mu^2-\tfrac12\tau_\triangle((1+\beta v)^2)=\frac{R(n+\beta)}2.
$$
完整原 D 节点、D mean 和 $H(w)$ 给准确身份
$$
P_D=-\frac{dR}{4}(2n+3\beta),
$$
$$
E_D=-2(RQ+2df+\beta\ell),\qquad
2N_w=u\ell-2znf,
$$
$$
N_D-\beta^2N_w-dP_D
=\frac{1+2d}{2}(df+\beta\ell).
\tag{17}
$$
由新真单位 $1+2d$ 与 (17)，在整个仿射原商内可普通取得
$$
df+\beta\ell=0,\qquad df=-RQ.
$$
结合 (1) 有
$$
\boxed{
Q=\frac{nR}{6},\qquad
f=-\frac{nR^2}{6d},\qquad
\ell=-\frac{R^2}{4},\qquad
u=\frac{4zn^2}{3d}.}
\tag{18}
$$
特别 $u$ 现在也是整个仿射原商上的普通单位。

真实 Gram
$$
H_n=\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix}
$$
的逆只用旧 $R,z$ 单位。它把 $\tau_\triangle s=2f$ 和
$\tau_\triangle(vs)=f+\ell$ 唯一恢复为
$$
\boxed{
s=\frac{R(5d-2)}{6d}-\frac{nR}{3}v+he,}
\tag{19}
$$
其中 $h$ 保持自由，不作分母。完整四点 $F$ 同时为
$$
F=f+d\mu=\frac{n(4d-1)}{6d}.
\tag{20}
$$
(20) 不支付 $4d-1$ 为单位；(18)–(19) 也不支付 $h$ 或任何尚未证明的节点头。

本篇新增范围是负半权整面的普通排除、$1+2d$ 的真逆，以及其后同源恢复 (18)–(20)。一般仿射面的全部 mean 和全部原节点仍需继续，非仿射 D 列及普通 ISP 的完成箭头均未被本篇支付。
