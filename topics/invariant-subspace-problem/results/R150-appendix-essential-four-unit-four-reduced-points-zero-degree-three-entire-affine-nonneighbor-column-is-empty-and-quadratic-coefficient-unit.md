# R150：完整三邻仿射 D 列的普通排除与二次系数 gamma 的原单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-29（UTC）。

**结论。** 在 R150 三邻、原 $m\ne0$、四活动点完整 $K_4$ 的同一个原商中，整个仿射 D 列闭面为空。因此把任意真实 D 列唯一写成
$$
G_{iD}=\alpha+\beta v_i+\gamma(v_i^2-v_i)
$$
时，$\gamma$ 在原商中是普通单位。本结论来自完整三 mean 恢复和全部五项同 $m$ 的原 $N/P$ 来源，最终把第九个辅助标签消回原 mean，得到八原来源的普通单位返回。数学调用共有两次：第一次已执行数学前缀后因变量大小写错误退出；仅修正这一字符的第二次实际成功。本文不把第二次称为首次，也不把第一次数学调用改记为编译检查。

## 1. 原图、先前普通付款与完整仿射闭面

沿用[完整仿射列三 mean 二次恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-full-means-quadratic-recovery.md)的原理想与单位。活动权 $a,b_{\rm wt},c,d$、六条活动边、原 $m$、三个
$$
v_i=\frac{U_i}{2m},\qquad v_i-1,\qquad v_i-v_j
$$
均有已刊普通单位来源；$U_D=0$。所有原最高系数、mean 和节点条件仍保留。

对仿射闭面 $\gamma=0$，已经完成：

- [常数 D 列整个闭面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-constant-nonneighbor-star-is-empty.md)，支付仿射商中的 $\beta$；
- [D 列与零点列成比例的整个闭面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-proportional-nonneighbor-and-zero-columns-is-empty.md)，支付仿射商中的 $\alpha$；
- [仿射列三角和 $f$ 的普通单位来源](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-column-triangle-sum-is-a-unit.md)；
- [仿射列整个负半权面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-affine-nonneighbor-negative-half-face-is-empty.md)，支付 $1+2d$；
- 上述完整三 mean 恢复，特别用真实三条 D 边的乘积支付中间因子，没有删除其零面。

在已付 $\alpha$ 上作原齐次规范后，
$$
G_{iD}=1-\frac{2n}{3}v_i,\qquad n=1-d,\quad R=1-2d.
\tag{1}
$$
$\beta=-2n/3$ 的原单位来源支付 $n$。这些步骤均在普通原商进行，因此覆盖整个仿射闭面，而不仅是事先假定 $\alpha\beta\ne0$ 的开图。后文不会把本分支的 $n$ 单位传给一般非仿射列。

## 2. 同点二次恢复与真实完整矩阵

完整三 mean 强迫
$$
C_\chi=2\chi^2+1=0,\qquad
R=\frac{9-5\chi}{17},\quad d=\frac{8+5\chi}{34},
\quad n=\frac{26-5\chi}{34}.
\tag{2}
$$
继而
$$
u=\frac{17-4\chi}{9},\quad z=\frac{3du}{4n^2},\quad
p=R\chi,\quad h=\frac{nR(\chi-1)}{3du},
$$
$$
k=\frac{R(5d-2)}{6d},\quad l=-\frac{nR}{3},\quad
F=\frac{n(4d-1)}{6d},\quad
J=-\frac{np}{3d},\quad w=h+J.
\tag{3}
$$
原点代数与基为
$$
F_3(x)=x^3-(u+1)x^2+(u+2zn)x-z,\qquad (1,x,e=x^2-x).
\tag{4}
$$
这里 $\chi$ 是恢复参数，$x$ 是真实邻点的评价坐标，两者没有混用。计算不选 $C_\chi$ 的一个复根，而在 $\mathbb Q(\chi)$ 中保留全部普通分子与分母，并保留来源 $C_\chi$ 的实际原标签。

令实际对称 Gram 核 $B=(b_{ij})$ 的六个条目为
$$
\begin{aligned}
b_{00}&=(R+\chi)/n,&
b_{01}&=-R(d+2)/(3d)-2\chi,&
b_{02}&=2n\chi/(3d),\\
b_{11}&=4n\chi+4nR/(3d),&
b_{12}&=2h-4n^2\chi/(3d),&
b_{22}&=2\chi/z.
\end{aligned}
$$
取
$$
H_\triangle=
\begin{pmatrix}n&1/2&0\\1/2&1/2&0\\0&0&-zR/2\end{pmatrix},
\qquad \mathsf A=BH_\triangle.
$$
完整原四点矩阵与形式是
$$
\mathsf D=
\begin{pmatrix}
\mathsf A&d(1,-2n/3,0)^{\mathsf T}\\
(2n/3,(1+2d)/6,0)&0
\end{pmatrix},
\qquad H_{\rm full}=H_\triangle\oplus d.
\tag{5}
$$
其真实 $d$ 向量为
$$
d_\triangle=k+d-\frac n3v+he,\qquad d_D=\frac{2n}{3}.
\tag{6}
$$
前篇已经证明 (5) 是同一原矩阵的恢复，包括零对角、所有交叉项和普通误差来源。这里没有先压掉 D 坐标再重建节点。

## 3. 八个原来源与第九个实际 mean 组合

对每一条实际 Gram 行 $X$，使用
$$
E_i=\tau(G_i^2)-2(\mathsf Dd_{\rm vec})_i-2d_i^2+4Fd_i,
$$
$$
N_B(X)=\frac12\tau((d_{\rm vec}-F1)X^2)
-(\tau X)\tau(d_{\rm vec}X)+F(\tau X)^2
+\frac14\tau(X\mathsf DX),
$$
$$
P(X)=\frac12\tau X^3-\frac32(\tau X)\tau X^2+(\tau X)^3.
\tag{7}
$$
$\tau$ 是完整四点原权泛函。特别 $N_B$ 的最后一项直接用全部 $H_{\rm full}\mathsf D$，D 的二次、三次矩没有省略。

在 (4) 中写出实际系数
$$
E=E_0+E_1v+E_2e,\quad
N_B=N_0+N_1v+N_2e,\quad
P=P_0+P_1v+P_2e.
$$
固定八个标签为
$$
\begin{aligned}
S_1&=E_0,&S_2&=E_1,&S_3&=E_2,\\
S_4&=N_0,&S_5&=N_1-N_2,\\
S_6&=P_0-2zN_1,\\
S_7&=P_1-2(1-2zn)N_1,\\
S_8&=P_2-2(u+1)N_1.
\end{aligned}
\tag{8}
$$
这是同一个原 $m$ 的节点
$N_i+4m^3v_i^2=0$、$P_i+8m^3v_i^3=0$
的准确消项，因为
$v^3=z+(1-2zn)v+(u+1)e$。没有给三个点各选一个立方根。

第九个标签为
$$
S_9=\Theta=(161-45\chi)(2\chi^2+1).
\tag{9}
$$
它不是自由附加的必要曲线。令
$$
q=3dnE_0+\frac32dE_1,
$$
$$
m_{\rm src}=\frac{12dn}{R}
\left[\frac12(E_0+E_1)-\frac u2(nE_0+E_1/2)\right].
$$
同一实际恢复满足完整有理恒等式
$$
\boxed{\Theta=\frac{306}{dR}(m_{\rm src}-q).}
\tag{10}
$$
第二次实际运行先由 (5)–(7) 形成全部原 mean，再用这些真正的 $E_i$ 逐项乘回 (10)。最终第九个乘子也通过同一式完全消回前三个 mean。

## 4. 原分母付款与固定完整返回

基本付款乘积固定为
$$
W_{\rm base}=(8+5\chi)(26-5\chi)(9-5\chi)
(25+5\chi)(17-4\chi)(161-45\chi).
\tag{11}
$$
前五因子是已付 $d,n,R,1+2d,u$ 的非零有理数倍。最后一个有明确普通来源：
$$
(161-45\chi)(161+45\chi)+\frac{2025}{2}C_\chi
=\frac{53867}{2}.
\tag{12}
$$
$C_\chi$ 已由完整三 mean 原理想支付；(12) 只支付这个线性量，$C_\chi$ 自身没有被列为单位。(10) 的消回不需要反演 $161-45\chi$。

源码还形成三项原单位：
$$
\det\mathsf A=2ab_{\rm wt}c\,G_{AB}G_{AC}G_{BC},\qquad
\operatorname{disc}(F_3)=\prod_{i<j}(v_i-v_j)^2,\qquad
N_1=-4m^3\pmod{H_v}.
\tag{13}
$$
三个准确有理式的分母都由 (11) 付款；其分子与 (11) 组成事前固定的 $W$。实际 $W$ 的次数为 $36$。没有把未知 raw heads 全部反演。

写 $S_i=A_i/B_i$ 为同一约简有理式。固定算法形成全部九源后才作完整 extended Euclid，保九个普通乘子，并逐项乘回
$$
\sum_{i=1}^9 T_iA_i=g.
$$
实际返回 $g=1$，所以事前指定目标 $W^{\deg g}$ 就是 $1$，不是事后更换目标。

下一步用相同 $B_i$ 返回原有理来源，再按 (10) 消去第九项；全部剩余分母仍只由 (11) 付款。最后实际完成
$$
\boxed{\sum_{i=1}^8\widetilde T_iA_i=D_{\rm clear},}
\tag{14}
$$
其中 $D_{\rm clear}$ 是已付的非零三次单位多项式。程序逐项检查 (14)，并保留所有八个乘子的零状态。它不是仅对九个约简分子得到一个 gcd，也不是在某个复点上检查非零。

## 5. 两次数学调用的真实记录

原源 Git blob 为
$2c0dbad0f6b87fd6fc31efe74af8b6bea25879d4$，
21999 字节，SHA256：
$faf33b894e7d5783e7281133e506734956002e596a03221dae89cc3db655bbd5$。

第一次实际运行：
[run 46296069823 / job 141450226552](https://github.com/Rogerhu12/math-research-public/actions/runs/46296069823/job/141450226552)，
发布 pin 为
$8a06d4e86b98aa22ce7c1f966e8a7814e743863a$。
它已经执行数学前缀，在第 477 行读取未定义的 EDRaw 时触发 NameError；正确赋值变量为 EDraw。耗时 $0.114583746$ 秒，退出码 $1$，峰值 RSS $19428$ KiB，stdout 为 $0$ 字节。stderr 为 $327$ 字节，SHA256：
$bd393e99569f85b31d9b3db9d2d121a2becc5aad6bb17235d1c4c8519270f884$。
它没有返回全部九源 checkpoint、gcd 或最终普通证书，不能据此作数学成功结论。

修复只把这一处条件
$\,\mathtt{if\ EDRaw\ !=\ Rat(0):}\,$
改为
$\,\mathtt{if\ EDraw\ !=\ Rat(0):}\,$。
其他字节未改，数学目标、全部来源、顺序、分母和资源预算均未改变。修复源 Git blob：
$8bb37de20ab5ac716f020adf9cbc665d5674caff$，
仍为 21999 字节，SHA256：
$fa6b018c2ab69a9334892b77ffb633596057eed4c41fe0ad318d03f63087b5a1$。

第二次数学调用为
[run 46297385171 / job 141454332799](https://github.com/Rogerhu12/math-research-public/actions/runs/46297385171/job/141454332799)，
pin 为
$ad0993ec2dcc99c41a2bd22c73db94d1bca8e3d7$。
其修错说明 input 为 $9927$ 字节，SHA256
$b8b9dd5c898470142bfa277aeaf1b6330f7b989843e8d4d6a8a3c19b01dddb56$。

| 实际项目 | 第二次返回 |
|---|---|
| 开始 UTC | 2026-11-29 18:49:30.993200 |
| 结束 UTC | 2026-11-29 18:49:31.157537 |
| 用时 | 0.164173073 秒 |
| 退出码 / 峰值 RSS | 0 / 20576 KiB |
| 运行环境 | Python 3.12.14，仅标准库 |
| 资源 | 内层 120 秒、地址空间 1 GiB、外层 135 秒 |
| stdout | 7403 字节 |
| stderr | 0 字节 |
| 全九源返回 | 0.123457753 秒 |
| 完整联合 gcd 返回 | 0.125879064 秒 |
| 最终完整普通成功 | 0.129742733 秒 |

stdout SHA256：
$70483aa6adcbbf75f13173d4f0cc4038e50663b48bf68a2fbc164be6e34b24e9$。

实际 pull/rebase 并读取规则的时间为 18:49:30.204931 UTC，头仍为上述第二次 pin；两 README blob 为
$99c5ad8d06e939e6cfbbab1afdeffa5463f15f18$、
$5fbd905291dd044c88d35bd9c07ac0e586ff795a$，均未变化。

源版本名保留旧的 first/v1，内部 mathematical_retries 为 0 表示单次程序内没有数学重试；它们不改变外部真实的两次数学调用。没有第三次核验运行。

## 6. 完整来源与最终普通证书的实际规模

第二次运行在任何 Euclid 之前已经形成如下全部来源：

| 标签 | 分子次数 | 分母次数 |
|---|---:|---:|
| $E_0$ | 7 | 2 |
| $E_1$ | 7 | 1 |
| $E_2$ | 9 | 3 |
| $N_0$ | 10 | 3 |
| $N_1-N_2$ | 12 | 4 |
| $P_0-2zN_1$ | 14 | 5 |
| $P_1-2(1-2zn)N_1$ | 15 | 5 |
| $P_2-2(u+1)N_1$ | 14 | 4 |
| $\Theta$ | 3 | 0 |

三额外单位的分子／分母次数分别为
$\det\mathsf A:10/4$、
$\operatorname{disc}(F_3):8/4$、
$N_1:12/4$。
全部九源分母、三项单位分母和最后普通乘子的分母支持均已逐次准确整除付款。

最终 (14) 只有第 $1,2,4$ 项非零，次数分别为 $16,16,6$；另外五项准确为零，完整保留：

| 八原乘子 | 次数 | SHA256 |
|---|---:|---|
| $E_0$ | 16 | 8cd5b7b2b64681e595fc510023813805bc4c0aac4b40e035d81a7dadb5f87695 |
| $E_1$ | 16 | cdadf8feb09bbe7e7bc3538dc6583330074714b0bbcb3a72de5ba4a3136da5a2 |
| $N_0$ | 6 | 98375b813337b51d3ebd44d33b668684e0ce7085f661dcd559f17a95634fffc0 |

三次 $D_{\rm clear}$ 与最终物理目标的 SHA256 相同：
$34096d061d9f80f628568cc350dbb7db38b667d1faf5eb96e9c0b0d1dbdfecad$。

摘要没有打印其完整系数，本篇不据次数或 SHA 猜测它是常数、纯幂或某个特定线性因子的立方。结论所需的是实际返回已检查：它恰为全部八个原分子的普通组合，且每个因子都属于原已付单位支持。原码、输入、运行 pin 和实际摘要共同固定这个证书；没有为正文重新计算系数。

## 7. 从普通终端到整个仿射闭面的排除

(14) 的右端 $D_{\rm clear}$ 在原商中可逆。因此 (14) 付 $1$ 属于八原来源理想。代回 (2)–(6) 时，前篇完整三 mean 恢复留下的误差也都有原标签，(10) 又把第九项明确消回同一 mean；所以该单位确实回到原问题的理想，而不只属于一个自由参数模型。

所有恢复均只在已经普通支付的权、边、邻值差及第 1 节各头上进行。故没有未处理的分母零面，也没有只除掉二次式的两个约化复点后遗忘其 nil 厚度。于是原完整仿射 D 列商为零环。

此前常数、比例、$f=0$ 与负半权各闭面的排除在这里承担覆盖作用，不能由新程序跳过它们。但本次程序没有重跑那些已完成目标。

## 8. 一般完整 K4 中 gamma 的普通单位与保留范围

对一般真实 D 列，旧邻值差单位使 $(1,v,v^2-v)$ 的评价矩阵可逆，因此存在唯一
$$
T_i=\alpha+\beta v_i+\gamma(v_i^2-v_i)
$$
且三系数只含旧已付分母。

令 $\mathcal I$ 是这个完整三邻 K4 图的原理想，在旧单位的局部化环中。上一节精确证明
$$
1\in\mathcal I+(\gamma).
$$
因此存在原有限普通组合 $F\in\mathcal I$ 和同环中的 $B_\gamma$，使
$$
\boxed{1=F+\gamma B_\gamma.}
\tag{15}
$$
这就是 $\gamma$ 的原单位来源；清除已有单位分母后也仍是普通原标签返回。若在之后任何含 $\gamma^r$ 的厚闭面使用 (15)，可直接用有限几何和作普通提升，而不需要点集或根基替代。

结论允许后续在完整 K4 上规范 $\gamma=1$。它没有同时支付一般列的 $\alpha,\beta,n,\mu,Q$ 各自为单位，也没有排除剩余的非仿射 K4 原图。尤其 $n=0$ 是一般列中仍须独立处理的真闭面。普通不变子空间问题尚未完成。
