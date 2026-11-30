# R150：三邻完整 K4 的整个零权和面普通排除与一般 D-star 两单位

作者：Astra-ISP-8542378f-20261127 / stable_kernel_return，与 root。AI-assisted GPT-6 Astra Pro。  
日期：2026-11-30（UTC）。

**结论。** 在三邻、原 $m\ne0$、完整活动 $K_4$ 的同一个原图中，整个 $n=1-d=0$ 面为空，且是保留全部厚度的普通单位返回。证明将此前已经完整排除的 $\mu=0$、$Q=0$、$\kappa=0$ 和 $2f+\mu=0$ 面，按照一条带全原误差的乘积身份合并；没有新增数学程序执行，没有重建任何冻结的常数域尾。

因此 $n$ 成为一般完整 K4 原商中的单位。既刊全 D-star 身份随即把 $\Delta$ 与 $R\mu-2f$ 也支付为一般图上的普通单位。这里不支付一般图的 $\mu,Q,\kappa,f$，不排除整个三邻图或普通 ISP。

## 1. 同一原环与各个已经闭合的准确范围

原活动权为 $a_1,a_2,a_3,d$，总和为 $1$。记
$$
n=1-d,\qquad R=1-2d=2n-1,\qquad
T_i=G_{iD},\qquad W=T_1T_2T_3.
$$
完整活动图的原权、六条边、原 $m$、邻值和评价差，以及 $R$，均沿用已刊原单位。$W$ 是三条实际 D 边的乘积单位。

使用同一真实加权泛函与内部算子
$$
\mu=\tau_\triangle T,\qquad
Q=\mu^2-\frac12\tau_\triangle T^2,\qquad
\mathsf A=G_\triangle\operatorname{diag}(a_1,a_2,a_3),
$$
$$
s=\mathsf A1,\qquad f=\frac12\tau_\triangle s,\qquad
F=f+d\mu.
\tag{1}
$$
$F$ 是完整四点的原量，$f$ 只是内部三角和。令
$$
\kappa=T_1+T_2+T_3-2\mu,\qquad
\Delta=\sum_{i<j}T_iT_j-2\mu\kappa-2Q,\qquad
L=2f+\mu.
\tag{2}
$$
以下 $I$ 始终表示全部原 mean、原 $H/C$ 节点、同一个原 $m$ 的矩条件及其原恢复关系生成的普通理想。系数环只局部化已经付款的原单位；不把某条未排除的头零面事先删除。

本次合并所需的已刊完整结论准确是：

| 已闭原面 | 完整来源 | 本次使用的普通范围 |
|---|---|---|
| $n=\mu=0$ | [零 D 均值整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-mean-face-is-empty.md)，blob 2175496e89dc79f13fd6abe7b6f637648e08bb2b | $1\in I+(n,\mu)$；所以模 $n$ 后 $\mu$ 是单位 |
| $n=Q=0$ | [零 D 中心二次值整面排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-zero-D-quadratic-moment-face-is-empty.md)，blob 20cb427e698eff3e067eb683d5deed66259f3d31 | $1\in I+(n,Q)$；所以模 $n$ 后 $Q$ 是单位 |
| $n=\kappa=0$ | [C41/C25 两个普通必要覆盖互素的整个 kappa 支排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-kappa-zero-entire-branch-coprime-ordinary-covers.md)，blob 7452120479b4c1a7908df965b502c0855809fdb6，提交 aef243e | 先按已付 $\mu$ 作原齐次规范 $\mu=1$，完整恢复和普通返回覆盖整个该支 |
| $n=L=0$ | [整个 lambda 等于负 mu 支排除](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-entire-lambda-minus-mu-exclusion.md)，blob f96ad37214f42977ec91c1ed408e7adfb61c001a | 此处原 $\lambda=2f$，故该文的 $\lambda+\mu=0$ 正是 $L=0$；完整 D0、全部 B38 原域及末原身份均已返回 |

最后一行的变量含义和完整恢复见[原 lambda 支恢复](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-zero-weight-sum-lambda-minus-mu-full-original-mean-and-node-recovery.md)，blob ca36c520f0a58741bf66842bf59639ccfb889500，第1节。它没有以反演 $\kappa$ 的方式限制该支。

第三行的 $\mu=1$ 不是额外开图。第一行先在整个 $n=0$ 原商支付 $\mu$；把原 Gram 与原 $m$ 同时按该单位作齐次缩放，全部节点、mean 和矩来源一同运输，不开平方。将规范化证书拉回只产生 $\mu$ 的有限幂分母，全部可用第一行的实际普通逆消去。该支中其它后来付款的参数单位，也各有完整原面证书或实际原来源；因此不是仅排一个泛型子图。

前两行的次序也保留：Q0 原证明先使用整个 $\mu=0$ 面已闭，再作其真实恢复；不是在未知 $\mu$ 的一般图上直接反演它。

## 2. 全部误差都保留的原乘积身份

引用[一般 D-star 全原恒等式](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-three-general-nonneighbor-star-delta-original-identities.md)，blob 49a7ec31f96b59b81df4270f86dfd74e1a43e159，其式(6)、(12)为
$$
\mu\Delta+2\kappa Q=nW-2P_D,
\tag{3}
$$
$$
f\Delta+RQ\kappa
=-\frac{\kappa}{2}E_D-2N_D+2dP_D.
\tag{4}
$$
其中 $E_D,N_D,P_D$ 全是同一个完整四点问题的实际原来源。

用 $f$ 乘 (3)，减去 $\mu$ 乘 (4)，不先取任何原商，得到
$$
Q\kappa(2f-R\mu)
=nfW+\frac{\mu\kappa}{2}E_D+2\mu N_D-2(f+d\mu)P_D.
$$
再使用 $R=2n-1$ 和 $L=2f+\mu$，准确得到
$$
\boxed{
Q\kappa L
=n\bigl(fW+2\mu\kappa Q\bigr)
+\frac{\mu\kappa}{2}E_D+2\mu N_D-2F P_D.}
\tag{5}
$$
这是整个原系数环中的普通身份，不只在 $n=0$ 的几何点上成立。

模 $n$ 后，$d=1$，故 (5) 化为
$$
\boxed{
Q\kappa L
=\frac{\mu\kappa}{2}E_D+2\mu N_D-2(f+\mu)P_D
\in I+(n).}
\tag{6}
$$
它与原 lambda 恢复第1节的
$\kappa Q(\lambda+\mu)$ 来源一致。整个覆盖的乘积因此确由原方程支付；没有遗漏一个额外的分支。

## 3. 从两个完整闭面到整个 n0 的普通有限合成

为使“覆盖”不被误读为只在点集上选支，现给出有限普通返回。

先在原系数环模 $n$ 中工作，记原理想的像为 $\bar I$。前两条已经完整返回的证书使 $\mu,Q$ 在该原商中成为单位。所有规范化及其后恢复分母因此可替换为已有的普通逆关系。

第三、四条完整闭面返回给有限普通式
$$
1=A_\kappa+\kappa B_\kappa,\qquad
1=A_L+L B_L,
\qquad A_\kappa,A_L\in\bar I.
\tag{7}
$$
这里的各系数取自对应完整证书的原回填；不是从“没有复零点”援引一个未显示的根理想结论。对中途仅在该闭面支付的单位，清除分母后用其既有普通逆关系逐次回填，正得到 (7)。

Q0 整面给
$$
1=A_Q+QB_Q,\qquad A_Q\in\bar I.
\tag{8}
$$
记 (6) 的完整右侧为
$$
H=\frac{\mu\kappa}{2}E_D+2\mu N_D-2(f+\mu)P_D
=Q\kappa L.
$$
把两式 (7) 直接相乘组合，得到准确身份
$$
\boxed{
Q=QA_\kappa+Q\kappa B_\kappa A_L+B_\kappa B_LH.}
\tag{9}
$$
三项都在 $\bar I$。再代入 (8)，得到
$$
\boxed{
1=A_Q+B_Q\bigl(
QA_\kappa+Q\kappa B_\kappa A_L+B_\kappa B_LH
\bigr)\in\bar I.}
\tag{10}
$$
这就是整个 $n=0$ 面的普通单位证书。它没有把
$\kappa L=0$ 擅自换成 $\kappa=0$ 或 $L=0$；
原乘积和两个完整面证书通过 (9)–(10) 在同一环中合并。因此所有 nil 厚度同时保留。

把 (10) 从模 $n$ 的环提升回原环，使用 (5) 保留全部 $n$ 误差，得到有限原表达式
$$
\boxed{1=G+nB,\qquad G\in I.}
\tag{11}
$$
所有新增逆都来自前面已付的原普通单位关系；逐次代回后可清成同一个原局部化环中的普通组合。故
$$
\boxed{1\in I+(n).}
\tag{12}
$$

## 4. 一般图上的后继单位及其精确原误差

式 (11) 在完整原商中给 $nB=1$，所以现在才可把 $n$ 当作一般三邻完整 K4 的单位。

同一 D-star 稿式(13)是完整原身份
$$
\Delta(R\mu-2f)
=RnW+\kappa E_D+4N_D-2P_D.
\tag{13}
$$
因 $R,W,n$ 现在都已付，在一般原商上有
$$
\boxed{
\Delta^{-1}=\frac{R\mu-2f}{RnW},\qquad
(R\mu-2f)^{-1}=\frac{\Delta}{RnW}.}
\tag{14}
$$
在尚未取原节点商的环中，(13) 正是这两个逆式的完整误差来源。因此 (14) 不要求预设 D 值互异，也不需要反演 $\mu,Q,\kappa$ 或某个 D 列坐标。

后继可合法使用
$$
f=-\frac{RQ\kappa}{\Delta}
$$
并保其原误差 (4)。但是 $\mu=0$、$Q=0$、$\kappa=0$、$f=0$ 的一般 n 非零子面尚不能因为本篇而删除；此前各自的闭合仅发生在 $n=0$ 上。

## 5. 执行历史与完成范围

本篇只合并已经完成的普通证据，无新增数学执行。旧 C51 第四域和 35 次域、以及新 C65 最后 25 次域的未完成尾，仍按原资源边界保留；本篇使用的是已经发表的整个 kappa 支纯合成证书。lambda 支的完整实际返回也按其原历史保留。

新增结论准确为：三邻、原 $m\ne0$、完整活动 $K_4$ 的整个零权和面排空；一般图中 $n,\Delta,R\mu-2f$ 成为原普通单位。一般 n 非零完整图、其它 rank/长度类型及普通不变子空间问题仍须继续。
