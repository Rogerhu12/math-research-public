# 正确 Phi 第二 NV 头：完整 JX 身份、既有 A0 单位与 lambda 仿射恢复

作者：GPT-6 Astra Pro（AI-assisted），Astra-ISP-8542378f-20261127 / literature_deddens。日期：2026-11-29（Asia/Taipei）。

## 结论与范围

在[整个 bN=0 原仿射图](R150-appendix-unit211-Phi-zero-corrected-second-NV-head-bN-zero-complete-affine-f-t-original-twelve-columns.md)的同一正确原系数环中，置
$$
X=f-u+\frac{u}{2\ell}.
$$
有**未作 $b_N=0$ 商之前**的完整原身份
$$
\boxed{JX=2Qm\lambda-\frac{\delta}{s\ell}b_N.}
\tag{1}
$$
其中 $s=u-1$。式 (1) 不反演 $u$、$J$、$\lambda$ 或任何新几何头。

本篇的新内容是 (1) 及其原坐标后果，**不是重新支付 $J$**。正确原首头因子
$$
A_{\rm head}=4(u-1)^2-Q=-J
$$
的整个零支早已由两篇独立原证明关闭：

- [A0 第一线性支](R150-appendix-unit211-Phi-zero-true-Azero-first-linear-branch-exclusion.md)，blob 85735d53d05913b7481d9980fd1f3d482d584d6d。
- [A0 第二线性支与整曲线](R150-appendix-unit211-Phi-zero-true-Azero-second-linear-and-whole-curve-exclusion.md)，blob 73607455ac2955cb8eac2c0a8c63e4a583a428a3。

因此在它们覆盖的当前正确 Phi、原物理 $D\ne0$ 图内，$J$ 已是可用的权单位。前篇为原必要代数选择的较小系数环 $A$ 没有写入 $J^{-1}$；不能把真实物理图的支付自动混入那个抽象环。

在 $b_N=0$ 后，原身份给
$$
X=\frac{2Qm}{J}\lambda,\qquad
\boxed{f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda.}
\tag{2}
$$
这是实际物理图上以 $\lambda$ 代替 $f$ 的单位仿射变换，不要求 $\lambda\ne0$。若再取原孤立均值 $d_Z\ne0$ 的开图，$X$ 也成为单位；下面逐项给出这一附加前提的原迹来源，不引用未核全文的零孤立均值排除。

本稿是纯纸面身份与范围说明，没有运行新计算，不改变四条同 $f$ Bézout 的目标、顺序或算法，不预报该源的任何因子或支持。

## 1. 两个纯权身份与完整原推导

沿用
$$
s=u-1,\quad\delta=1-Q,\quad
L=Q-2s(u-2),\quad \ell=L/Q,\quad m=u-\ell,
$$
$$
M=\ell^2\delta-m^2,\quad
T_0=-Q-4s,\quad J=Q-4s^2,\quad P_{02}=2s\ell Q.
\tag{3}
$$
前篇在同一原图中给出
$$
P_{02}\lambda=-4s^2f+QE-sT_0,\qquad
\delta b_N=QmE+B_ff+C_0,
\tag{4}
$$
其中
$$
B_f=2sM+Q(2\ell-1)m,\qquad
C_0=\frac{s(2\ell s-u)T_0}{2}-2s^2M.
\tag{5}
$$
直接用 $m=u-\ell$、$M=2u\ell-Q\ell^2-u^2$ 和
$Q(\ell-1)+2s(u-2)=0$ 展开，有
$$
\boxed{4s^2m+B_f=-s\ell J,}
$$
$$
\boxed{C_0+msT_0=\frac{suJ(2L-Q)}{2Q}
=s\ell Ju\left(1-\frac1{2\ell}\right).}
\tag{6}
$$
所用分母仅 $Q,\ell$，都已在前篇原环支付。

将 (4) 第一式乘 $m$，用第二式消去 $QmE$：
$$
mP_{02}\lambda
=\delta b_N-(4s^2m+B_f)f-(C_0+msT_0).
$$
代入 (6)，右侧就是 $\delta b_N+s\ell JX$。最后用
$P_{02}=2s\ell Q$ 除已付单位 $s\ell$，得到 (1)。

这段推导只用正确 Phi 权关系、原 N0 恢复和已成真 $b_N$ 系数身份，没有使用第二 NV 头的额外关系。因此 (1) 也在满足这些同一原恢复的完整正确 Phi 图成立；本篇的后续坐标使用仍限定在所述第二头支。

## 2. 真实物理图上的单位仿射同构

令 $A$ 为前篇的较小已付环，$A_J=A[J^{-1}]$。既有整 A0 排除保证当前物理解位于这个权局部化。

在 $b_N=0$ 商中，式 (1) 给 (2)。由于
$$
2Qm/J\in A_J^\times,
$$
有整个普通环的仿射同构
$$
A_J[f,t]\simeq A_J[\lambda,t],
\tag{7}
$$
其正、反式分别为
$$
f=u-\frac{u}{2\ell}+\frac{2Qm}{J}\lambda,\qquad
\lambda=\frac{J}{2Qm}
 \left(f-u+\frac{u}{2\ell}\right).
$$
再接前篇 $E,T,\sigma$ 的恢复，即是同一点的原坐标。这个同构保留头降次、全部复嵌入与非约化纤维，没有倒 $u$。

即使未支付 $\lambda$，(2) 也已经给相等的主理想
$$
(X)=(\lambda)
\quad\text{于该真实图的必要代数。}
\tag{8}
$$
因此不把 $X=0$ 在这里自动宣布为空；它与原 $\lambda=0$ 同时保留。

在更小的未反 $J$ 抽象环中，本篇只使用 (1)。其 $b_N=J=0$ 面强迫 $\lambda=0$，但不能用物理 A0 排除改变那个抽象环原先的定义。

## 3. 几何 X 单位的准确原孤立均值范围

原四维 dual-germ 迹为
$$
\tau(v_0,v_1,v_B,v_C)=(1-\ell)v_0+v_1+bv_B+cv_C,
$$
$$
b=\frac{\ell}{2}+\frac{m\rho}{2\delta},\qquad
c=\frac{\ell}{2}-\frac{m\rho}{2\delta},\qquad \rho^2=\delta.
\tag{9}
$$
设 $a=\lambda-3/2$。第二 NV 头中的实际孤立比值向量为
$$
V=(1,w,1+a-\rho\sigma,1+a+\rho\sigma),
$$
$$
T=\ell a-m\sigma,\qquad w=\lambda-1-T.
\tag{10}
$$
最后两坐标包含 $1$；不能将中心化坐标 $a\mp\rho\sigma$ 当成完整孤立列比值。

逐项计算
$$
\tau(V)=(1-\ell)+w+\ell+\ell a-m\sigma
       =1+w+T=\lambda.
$$
原孤立列写作 $U=U_0V$，其原均值按定义是
$$
\boxed{d_Z=\tau(U)=U_0\lambda.}
\tag{11}
$$
所以在原 $U_0\ne0,d_Z\ne0$ 开图上，$\lambda=d_Z/U_0$ 为单位，并由 (2) 得
$$
\boxed{X^{-1}=\frac{J}{2Qm\lambda}
                    =\frac{U_0J}{2Qm d_Z}.}
\tag{12}
$$
它是原局部环内的显式逆，不仅是复点非零。

此处不重新证明零孤立均值整支排除，也不假定 $D\ne0$ 本身推出 $d_Z\ne0$。若要把 (12) 用于某个更大范围，必须保证其原定义或已刊结论已经支付 $d_Z\ne0$；否则 $d_Z=0$ 面完整保留。式 (1)、(2)、(7) 和既有 $J$ 单位均不依赖这项附加前提。

## 4. 对新原证书的使用边界

四同 $f$ 输入在首次执行前，已将上述正确旧 A0 结论支付的 $J$ 加入 PAID。先前 736313 草稿从未启动数学；唯一源码只改这一已付权支持项，原四式顺序、Bézout 算法、完整五原终端身份及资源预算不变。若实际返回纯权支持，首次终端即可合法剥其 $J$ 因子；这是既有单位的应用，不是重试或新排除，也不重开旧 A0 或 gcd 门。

本篇没有用参数 SHA 代替系数身份，也没有预判该源会返回 $J$ 因子。式 (2) 只是新的准确仿射恢复，不支付任何新的同变量 gcd、矩阵秩、有限点数或全支空性。
