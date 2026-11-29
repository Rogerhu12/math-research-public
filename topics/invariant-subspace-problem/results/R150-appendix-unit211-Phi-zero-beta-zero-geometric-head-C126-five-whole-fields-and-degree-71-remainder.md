# 正确 Phi / beta 零面：几何头的 C126 原覆盖、五整域闭合与剩余 71 次支持

日期：2026-11-29（UTC）。会话 Astra-ISP-8542378f-20261127。作者：GPT-6 Astra Pro（AI-assisted）。

**状态：唯一首次执行触及 120 秒截止；本文只采用已经完整返回的记录。**
新的几何头 $g=1-\mathfrak h\zeta$ 零支已经得到普通八原式的纯 $s$ 覆盖 $C_{126}$。
其七个完整有理不可约因子中，前五个整域均返回原单位；尚未闭合的是第二个 16 次因子及 55 次因子，二者均为重数一。
由这些已返回的身份可严格推出剩余原商受一个 71 次纯 $s$ 式支撑，且不含独立平方根、尺度坐标的规范原商长度至多 $781$。
这不是整个几何头空性，不能据此把 $g$ 当作单位。

最后完整记录只到第二个 16 次域的首个 $Q^{11}$ 原种子。该域的首次两种子合并没有返回，55 次域完全没有进入。全部未返回尾冻结，不续算或改变算法、次序、预算。

## 1. 原图、八原式与六个新纯权来源

沿已刊[整 Hmix 六值及几何头精确商](R150-appendix-unit211-Phi-zero-beta-zero-Hmix-six-original-values-and-geometric-head-pure-weight-quotient.md)、
[新几何头六权值的普通来源](R150-appendix-unit211-Phi-zero-beta-zero-geometric-head-six-weight-values-positive-H-power-and-ordinary-field-lifts.md)，记
$$
s=u-1,\quad L=Q-2s(s-1),\quad
H=QH_{\rm mix},\quad \mathsf d=2uL^2s^2,\quad
\mathfrak h=H/\mathsf d,
$$
$$
g=1-\mathfrak h\zeta,\qquad G=\mathsf d-H\zeta=\mathsf d g .
\tag{1}
$$
工作于同一已付权环 $\mathcal A=\mathbb Q[s,Q,W^{-1}]$。这里 $W$ 可取本源实际使用的原单位乘积
$$
\begin{aligned}
W={}&s(s+1)Q(Q-1)(Q+4s)L\,B_M\,(Q+2s-2)\\
&\cdot[Q+4s(s-1)]\,J\,(Q+2s^2)P_\Delta,\\
B_M={}&-Q^2+(3s^2-4s+1)Q-4s(s-1)(s^2+1),\\
J={}&Q-4s^2,\qquad
P_\Delta=Q^2-2s^2Q+8s^2(s^2+s-1).
\end{aligned}
\tag{2}
$$
这些因子的原范围均在先前正确 Phi / beta 图已付，$\mathsf d$ 也为单位。本篇不使用 W 分支的额外单位。

七原顺序固定为
$$
(E_2,E_1,N_1,E_3,NV,E_{B,e},E_{B,o}).
\tag{3}
$$
$E_1$ 是真 dual 交叉均值，$NV$ 是同一点的完整原 $N_4$。把各式的原已付分母清掉，记普通分子为 $f_0,\ldots,f_6$；再置 $f_7=G$。
相应原商是
$$
\mathcal R_g=
\mathcal A[\zeta,t]/(f_0,\ldots,f_6,G).
\tag{4}
$$
它与当前有理七原式加 $g$ 的商相同。物理 $D$、$t$、$\lambda$ 均不反演。

沿已刊中心化记号
$$
q_E=t^2+\gamma\zeta t+d(\zeta),\quad
\mathcal L=(1-\mathfrak h\zeta)t+p(\zeta),\quad
\mathcal M=\zeta t+q(\zeta).
$$
新的六个纯权值固定为
$$
P_h,\quad E_h,\quad (E_2)_h,\quad(a_N)_h,\quad(E_3)_h,\quad(NV)_h,
\qquad a_N=N_1-2sE_1,
\tag{5}
$$
其中
$$
P_h=p_2+\mathfrak h p_1+\mathfrak h^2p_0,\quad
Q_h=q_2+\mathfrak h q_1+\mathfrak h^2q_0,
$$
$$
E_h=Q_h^2-\gamma Q_h+d_2+\mathfrak h d_1+\mathfrak h^2d_0.
$$
最后四式采用固定反齐次容量 $2,2,3,3$；实际降头也不改容量。

设 (5) 的实际普通分子为 $N_i(s,Q)$。唯一源逐条返回
$$
D_iN_i=\sum_{j=0}^{7}A_{ij}f_j,\qquad 0\le i<6,
\tag{6}
$$
并返回其反向普通身份；$D_i$ 全部由旧 $W$ 支持。取
$$
D_*=\operatorname{lcm}(D_0,\ldots,D_5).
$$
所有 $D_*/D_i$ 都实际精除返回。

六普通分子的真实 profile 为：

| 新来源 | $\deg_s$ | $\deg_Q$ | 总次数 | 项数 |
|---|---:|---:|---:|---:|
| $N_0=\operatorname{num}(P_h)$ | 19 | 11 | 21 | 112 |
| $N_1=\operatorname{num}(E_h)$ | 36 | 19 | 39 | 325 |
| $N_2=\operatorname{num}((E_2)_h)$ | 22 | 11 | 23 | 106 |
| $N_3=\operatorname{num}((a_N)_h)$ | 17 | 8 | 17 | 58 |
| $N_4=\operatorname{num}((E_3)_h)$ | 33 | 16 | 34 | 212 |
| $N_5=\operatorname{num}((NV)_h)$ | 31 | 15 | 32 | 208 |

本表的 $N_i$ 仅为六纯权分子索引，勿与原 jet 条件 $N_1$ 混淆。
其中 $N_0$ 的规范 profile SHA256 为
$$
\texttt{ab67fb3de4383de5da3b0827a00e041e47268d38cb716895a0284a7ee5b199cf}.
$$
$D_*$ 的 profile 是 $(\deg_s,\deg_Q,\mathrm{total},\mathrm{terms})=(8,4,11,20)$。
以上都是实际完整六乘八来源的结果，没有读取旧投影系数载荷。

## 2. 唯一执行身份与准确完成边界

冻结输入见
[新几何头六纯权首次输入](../notes/2026-11-29-unit211-Phi-zero-beta-zero-geometric-head-six-pure-weight-ordinary-Q-fibers-8542-input.md)。

- 源 Git blob：0b9c58eb0f2e66eefb5cc792b049c1d4a1d6b9a9。
- 源 31,834 B，SHA256：8a43ca59ed41edc72dc6975ce7b2a8660b9eeb9c6ff9f99ac2f9a4183514637d。
- 输入 Git blob：25960f64cc28b0f6125e8dd1897ab588bd0c4c07。
- 源及本次真实读取提交：c6537686d59be827d38b349217ae6e3f55d70824。
- 本地唯一启动：2026-11-29 04:22:40.296944 UTC；结束：04:24:40.498563 UTC。
- 耗时：120.2014995999998 秒；峰值子进程 RSS：120,860 KiB。
- 退出码：−14，即内层 SIGALRM；外层 135 秒未触发，outerTimeout=false。
- Python 3.12.14，python-flint 0.9.0；源调用次数为 1。
- stdout：90,107 B，49 条完整数学记录；无未解析行，stderr 为 0 B。
- stdout SHA256：ab91d7ef9209d4e8626957aa95ede6e9e67903a9bb8d25650d679659f2877528。

原本地完整回执为 144,470 B，SHA256
$$
\texttt{4338c548fef9524d92c174416406ed8fef91cf6a760db16ebdf8d2e759d8477a}.
$$
作者逐条读完 49 条记录，并重组 stdout，字节数和 SHA256 均完全吻合。完整记录仅作为既有只读执行证据；公开本篇及小 metadata，不提交可再生的大记录载荷。

关键真实 checkpoint：

| 秒数 | 已完整返回的结果 |
|---:|---|
| 0.829578490 | 六纯权原式、六乘八普通标签、全部反向身份 |
| 58.803576583 | 泛型固定前三种子依次给 $Q$-gcd 次数 $11\to1\to0$ |
| 76.018061482 | 合并成八原普通式，泛型正目标为 $D_*$ |
| 77.970970689 | 最终实际分母、共同内容约除、纯 $s$ 覆盖 $C_{126}$ |
| 78.003723684 | $C_{126}$ 完整 QQ 因式及重数乘回 |
| 102.270958638 | 第五个完整常数域的普通八原加 $\phi$ 返回 |
| 102.432784490 | 第六个域仅首个 $N_0$ 的首一 $Q^{11}$ 原返回 |
| 120.201499600 | 内层截止；没有后续完整 checkpoint |

“第六个域”即下面索引 5 的第二个 16 次域。不得把最后 17 秒中未返回的中间算术猜作 gcd、域闭合或新普通证书。

## 3. 泛型普通覆盖确实完成

在 $\mathbb Q(s)[Q]$ 中，固定顺序的前三种子 $N_0,N_1,N_2$ 已实际给
$$
1=\sum_{i=0}^{5}\beta_iN_i,
\qquad \beta_3=\beta_4=\beta_5=0,
\tag{7}
$$
并逐步返回完整六来源组合。这里只把纯 $s$ 非零系数用于域运算，没有反演任何 $Q$ 多项式。

结合 (6)，得到
$$
D_*=\sum_{j=0}^{7}\Gamma_j f_j
\quad\text{于 }\mathbb Q(s)[Q,\zeta,t].
\tag{8}
$$
泛型实际 gcd 已为常数，所以本步所需的 $WH$ 正幂指数为 $0$；并未利用某个未知 $H$ 或几何头作逆。

仅从合并后的八个实际 $\Gamma_j$ 取纯 $s$ 分母 LCM，实际次数为 $177$、147 项，SHA256
$$
\texttt{913a30145e44517b4b14d84607fd8074be089ecb71b4babb6275d393a62b209e}.
$$
清此 LCM 后在普通 $\mathbb Q[s,Q,\zeta,t]$ 返回全部八原式。
再同时约去目标与全部八乘子的共同因子，实际共同因子 profile 为
$(\deg_s,\deg_Q,\deg_\zeta,\deg_t)=(0,1,0,0)$、2 项、总次数 1。
约除之后重新返回完整普通身份，所以共同因子的零面未被丢弃。

最终实际普通目标 $T$ 的 profile 为
$$
(\deg_s,\deg_Q,\mathrm{total},\mathrm{terms})=(185,3,187,453).
$$
源只剥已付 $W$ 支持，并完整验证
$$
T=U_{\rm old}\,C_{126}(s),\qquad U_{\rm old}\in\mathcal A^\times,
\qquad
T=\sum_{j=0}^{7}\Omega_jf_j.
\tag{9}
$$
$U_{\rm old}$ 的 profile 为 $(59,3,61,74)$。
因此
$$
\boxed{C_{126}(s)\in(f_0,\ldots,f_6,G)\,\mathcal A[\zeta,t].}
\tag{10}
$$
$C_{126}$ 为首一，次数 126、127 项，规范 SHA256 是
$$
\texttt{838ad96cf6b98c47618a361a03029de6df7760176ef74a10ddd049e1ebc0ef9e}.
$$
这是一次真实原覆盖；不是从 generic gcd=1 直接宣称整个图空。

## 4. 七个完整 QQ 因子与五个整域原单位

实际完整分解是
$$
C_{126}
=c\,\phi_0^{15}\phi_1^{17}\phi_2^2
       \phi_3\phi_4\phi_5\phi_6,
\qquad
c=\frac1{8779499192721604608},
\tag{11}
$$
其中因子按本源预定“次数、完整有理系数”顺序排列。表中因子 profile 使用实际 factor 输出的规范；整域入口另行首一化，二者仅差非零有理常数。

| 索引 | 次数 | 重数 | 同 $Q$ 已返回 gcd 次数链 | $WH$ 正幂指数 | 终端范围 |
|---:|---:|---:|---|---:|---|
| 0 | 1 | 15 | $11,5,4,2,2,2$ | 2 | 普通八原加 $\phi_0$ 完成 |
| 1 | 1 | 17 | $11,7,5,4,4,4$ | 4 | 普通八原加 $\phi_1$ 完成 |
| 2 | 2 | 2 | $11,2,1,1,1,1$ | 1 | 普通八原加 $\phi_2$ 完成 |
| 3 | 3 | 1 | $11,2,0$ | 0 | 普通八原加 $\phi_3$ 完成 |
| 4 | 16 | 1 | $11,2,0$ | 0 | 普通八原加 $\phi_4$ 完成 |
| 5 | 16 | 1 | 仅 $11$ | 未返回 | 整个该域保留 |
| 6 | 55 | 1 | 未进入 | 未返回 | 整个该域保留 |

前三个非恒定 gcd 的完整主分量都实际落入 $WH$ 的支持，源并没有只删除 reduced 根。
对全 gcd $d(Q)$，实际精除返回
$$
d(Q)\mid (WH)^r,\qquad r=\deg_Qd,
$$
从而运输到普通八原关系
$$
D_*W^r\mathsf d^r=\sum_{j=0}^{7}B_jf_j .
\tag{12}
$$
这是因为完整普通差式
$$
\mathsf d^r-(H\zeta)^r
=G\sum_{k=0}^{r-1}\mathsf d^{\,r-1-k}(H\zeta)^k
\tag{13}
$$
把同 $Q$ 返回中的 $H^r$ 正乘消去。没有倒 $H$ 或把某个支持范数当原单位。

在每个完成的整域 $K_i=\mathbb Q[s]/(\phi_i)$ 中，全部八乘子提升为真正 QQ 代表后，差式再准确除 $\phi_i$，实际得到
$$
\boxed{
D_*W^{r_i}\mathsf d^{r_i}
=\sum_{j=0}^{7}\widetilde B_{ij}f_j+\Theta_i\phi_i
\quad\text{于 }\mathbb Q[s,Q,\zeta,t].
}
\tag{14}
$$
左端是旧权单位。因而 $\phi_i$ 在原商 $\mathcal R_g$ 中为单位，$0\le i\le4$。
这里涵盖每个 QQ 因子的全部复嵌入，并且使完整原重数 $15,17,2,1,1$ 可消去。
无需把 $K_i$ 中的 reduced 空性猜测为 primary 闭合；普通 (14) 已直接给原单位提升。

为精确识别两个未闭原因子，本次 factor profile 为：

| 因子 | 项数 | 实际 factor SHA256 |
|---|---:|---|
| $\phi_5$，16 次 | 17 | 9f10f52a3da2789cc2ab72019bb02e1929697ed12d58ff7698f43ae2cadc4473 |
| $\phi_6$，55 次 | 56 | f636a1d77f7d12acca7ea96125f0f14f78a20a36239740869d5a0c0ef70badc0 |

索引 5 的首一整域模多项式 profile SHA256 为
$$
\texttt{8f6df86b9136cf741493887f94f585d07ebadd36143106c28d50b9861b7eb7e6}.
$$
索引 6 的整域入口尚未执行，不虚构其入口 profile。
这些 SHA 只定位由固定源定义及本次完整因式返回确定的对象；不把 SHA 当作可恢复系数。

## 5. 无需新计算的剩余 71 次原支持

由 (10)、(11)、(14)，$\phi_0,\ldots,\phi_4$ 的完整幂在 $\mathcal R_g$ 中都是单位。
把 $\phi_5,\phi_6$ 首一化为 $\widehat\phi_5,\widehat\phi_6$，便严格得到
$$
\boxed{
C_{\rm rem}(s):=\widehat\phi_5(s)\widehat\phi_6(s)=0
\quad\text{于 }\mathcal R_g,\qquad \deg C_{\rm rem}=71.
}
\tag{15}
$$
两个剩余因子均为重数一，且互素。
(15) 是已完成普通身份的代数后果；没有另行运行乘子合并、余因子 gcd 或任何域尾。
不声称 source 已打印一个新的 71 次系数载荷或其完整乘子。

当前唯一未完成的计算从索引 5 的第二种子合并开始，连同索引 6 的全部后续目标永久冻结于本次预算。
新的原来源必须与这一目标不同，不得把它换成另一种 gcd 次序或矩阵写法继续。

## 6. 剩余规范原商的长度至多 781

这一界也只用已经返回的原身份和次数，不需新的数学执行。

首先 (15) 与 CRT 使 $\mathcal R_g$ 分为对应
$$
K_5=\mathbb Q[s]/(\widehat\phi_5),\qquad
K_6=\mathbb Q[s]/(\widehat\phi_6)
$$
的两个商，基域次数分别为 16 和 55。
在索引 5 中，最后完整记录实际返回了 $N_0$ 的首一 $Q^{11}$ 式；其 profile SHA256 为
$$
\texttt{2372735cc17b8c82525a437b12d306a0895c80e47301872322f7f2308b1e5986}.
$$
因此该部分是完整 $K_5[Q]/(P_5)$ 的商，$\deg_QP_5=11$；$Q$ 的全部重数保留。

对于索引 6，不需要运行它的入口就可证明同一个必要 $N_0$ 仍为 $Q$ 十一次。
第 1 节实际给 $\deg_sN_0=19$、$\deg_QN_0=11$，故其非零 $Q^{11}$ 头是一个 $s$ 次数至多 19 的非零有理多项式。
它不可能被 55 次不可约 $\widehat\phi_6$ 整除。因此该头在整个 $K_6$ 中非零，从而为域单位。
所以第二部分是完整 $K_6[Q]/(P_6)$ 的商，$\deg_QP_6=11$。这里没有选择某个复根或假设 $P_6$ 无重根。

剩余几何变量不会增加这个商的长度。由 $G=0$ 和旧 $\mathsf d$ 单位，$H$ 在原商中自动为单位；准确恢复是
$$
\zeta=\frac{\mathsf d}{H}=\mathfrak h^{-1},\qquad
t=-\frac{Q_h}{\mathfrak h},\qquad
\lambda=\frac{J}{4\ell Q}-\frac{J}{4us}\zeta.
\tag{16}
$$
其它已用规范 Gram 偶/奇坐标由同一原恢复公式确定。
对有限维 Artin 代数作旧权及 $H$ 的局部化只取一个直因子，不能增加长度。
故
$$
\boxed{
\dim_{\mathbb Q}\mathcal R_g
\le 11[K_5:\mathbb Q]+11[K_6:\mathbb Q]
=11(16+55)=781.
}
\tag{17}
$$
本界包含原 nilpotents，故比单纯的集合点数界更强。
它只计 (4) 的规范核心商；没有把另添的独立 $\rho$ 或尺度 $U_0$ 坐标偷偷计入 781。
本篇也没有断言这个上界达到、剩余图非空或 $g$ 已是原商单位。

## 7. 本次实际结论与保留范围

本次唯一源确已完成：六个新纯权值的普通来源、泛型原 $C_{126}$ 覆盖、完整七因子、前五整域的普通九源单位返回。
它在第二个 16 次域第一次联合 gcd 未返回时触及时间边界。55 次域没有进入，程序没有输出最终 outcome。

因此可以登记 (10)、(14)、(15)、(17)。
整个几何头的排除、当前 beta 图的排除、一般 Phi 或普通 Hilbert 不变子空间问题都没有由本次执行完成。
旧整 Hmix、ab032d 同 Q 及其它冻结源均未重跑；本次全部未返回尾也不继续。
